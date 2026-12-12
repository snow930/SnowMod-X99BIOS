#!/usr/bin/env python3
"""
SnowMod-X99BIOS v5.1 full-repo upgrade & convergence tool (all 45 boards).

Applies:
  1. Recompile & inject A134C001 v5.1 (205W/230W fallback, EncodeTau7, ApplySvidConfig)
     for all v5 primary/DEF and *_V5 images (Classic primary/DEF/NATIVE untouched).
  2. Recompile & inject X99MpAll v5.1 (with Socket-1 PCU CSR 0x0A0040E8 Tau mirroring)
     for all v5/v5_opt images containing MpAll (Classic Dd31MpAll untouched).
  3. Compile (x86 IA32) + XIP-rebase + inject A134S3Pei (A134C001-0002-...) into FV[2]
     by splitting the large PAD right before VTF (preserving 17088572, FIT, and VTF
     at their exact original offsets) for all v5 primary/DEF and *_V5 images.
  4. On v5/v5_opt sweetspot (non-_DEF) images whose Setup IFR exposes S3 (Suspend to RAM,
     val=2), enable ACPI Sleep State = S3 (2) across all 4 default stores:
     FV_NVRAM StdDefaults (+ active tails), 9221315B, FE612B72 ($SPF), and Setup IFR
     (plus update [ACPI Sleep State] HII help text when applicable).
  5. Update Platform HII help strings referencing 220W/250W -> 205W/230W in-place
     (identical UTF-16LE length, recomputing PE CheckSum) on v5/v5_opt images.
  6. Rebrand SnowModBrandDxe (5A90D301) to -v5.1 (date 12/12/2026) across ALL 45 boards.
  7. Run PpmInitialize 3-site check (except ORIG_PPM_BOARDS), $SPF integrity, NVRAM tail
     sync, FV PAD/alignment normalization, and full in-memory verification before writing.
  8. Sync 16 MB *.ROM files (preserving bak IFD/ME) and board src/*.efi files.

Usage:
    python tools/upgrade_v51.py --dry-run
    python tools/upgrade_v51.py --apply
"""

from __future__ import annotations

import argparse
import pathlib
import re
import struct
import subprocess
import tempfile
import uuid

import audit_convergence as ac
import audit_dxe_driver as ad
import board_pipeline as bp
import converge_roms as cr
import x99_bios_localize as xbl
import x99_rom_inspect as xri

ROOT = pathlib.Path(__file__).resolve().parent.parent
COMMON_SRC = ROOT / "common" / "src"

GUID_A134S3 = "A134C001-0002-4C34-9A00-000000000001"
G_A134S3_LE = uuid.UUID(GUID_A134S3).bytes_le
G_MPALL_LE = uuid.UUID(ac.GUID_MPALL).bytes_le
G_BRAND_LE = uuid.UUID(ac.GUID_BRAND).bytes_le
G_SETUP_LE = uuid.UUID(xri.GUID_SETUP).bytes_le
G_PLAT_LE = uuid.UUID(ac.GUID_PLAT).bytes_le
G_922_LE = uuid.UUID(xri.GUID_STD_DEFAULTS_FFS).bytes_le
G_VTF_LE = uuid.UUID("1BA0062E-C779-4582-8566-336AE8F78F09").bytes_le

BRAND_DEPEX = (
    b"\x02" + uuid.UUID("03583ff6-cb36-4940-947e-b9b39f4afaf7").bytes_le + b"\x08"
)

# PEI_DEPEX: ReadOnlyVariable2Ppi AND MasterBootModePpi AND EndOfPeiSignalPpi (or MemoryDiscovered)
A134S3_DEPEX = (
    b"\x02" + uuid.UUID("2AB86EF5-ECB5-4134-B556-3854CA1FE1B4").bytes_le
    + b"\x02" + uuid.UUID("F894643D-C449-42D1-8EA8-85BDD8C65BDE").bytes_le
    + b"\x02" + uuid.UUID("7408D748-FC8C-4EE6-9288-C4BEC092A410").bytes_le
    + b"\x03\x03\x08"
)

V51_BIOS_DATE = "12/12/2026"


def find_msvc_x86_tool(name: str) -> str:
    for vs_root in (
        pathlib.Path(r"C:\Program Files (x86)\Microsoft Visual Studio"),
        pathlib.Path(r"C:\Program Files\Microsoft Visual Studio"),
    ):
        if vs_root.is_dir():
            cands = sorted(
                vs_root.glob(f"*/*/VC/Tools/MSVC/*/bin/Hostx64/x86/{name}"),
                reverse=True,
            )
            if cands:
                return str(cands[0])
    raise FileNotFoundError(f"Cannot locate x86 MSVC tool {name}")


def pe_logical_equal(pe_a: bytes | None, pe_b: bytes | None) -> bool:
    """Compare two PE images ignoring TimeDateStamp and OptionalHeader.CheckSum."""
    if not pe_a or not pe_b or len(pe_a) != len(pe_b):
        return False
    a = bytearray(pe_a)
    b = bytearray(pe_b)
    lfa_a = struct.unpack_from("<I", a, 0x3C)[0]
    lfa_b = struct.unpack_from("<I", b, 0x3C)[0]
    if lfa_a != lfa_b or lfa_a + 0x60 > len(a):
        return False
    a[lfa_a + 8 : lfa_a + 12] = b"\x00" * 4
    b[lfa_b + 8 : lfa_b + 12] = b"\x00" * 4
    a[lfa_a + 0x58 : lfa_a + 0x5C] = b"\x00" * 4
    b[lfa_b + 0x58 : lfa_b + 0x5C] = b"\x00" * 4
    return a == b


def rebase_pe32_xip(pe: bytes, new_base: int) -> bytes:
    """Rebase a 32-bit IA32 XIP PE32 image (SectionAlignment == FileAlignment) to new_base."""
    buf = bytearray(pe)
    lfa = struct.unpack_from("<I", buf, 0x3C)[0]
    opt = lfa + 24
    magic = struct.unpack_from("<H", buf, opt)[0]
    if magic != 0x10B:
        raise ValueError(f"Expected PE32 magic 0x10B, got 0x{magic:X}")
    sec_align, file_align = struct.unpack_from("<II", buf, opt + 32)
    if sec_align != file_align:
        raise ValueError(f"Non-XIP PE32 alignment: sec=0x{sec_align:X} file=0x{file_align:X}")
    old_base = struct.unpack_from("<I", buf, opt + 28)[0]
    delta = (new_base - old_base) & 0xFFFFFFFF
    reloc_rva, reloc_sz = struct.unpack_from("<II", buf, opt + 96 + 5 * 8)
    if reloc_rva == 0 or reloc_sz == 0:
        raise ValueError("Empty .reloc in PE32 XIP image")
    pos = reloc_rva
    end = reloc_rva + reloc_sz
    while pos + 8 <= end:
        page_rva, blk_sz = struct.unpack_from("<II", buf, pos)
        if blk_sz < 8:
            break
        n_ent = (blk_sz - 8) // 2
        for k in range(n_ent):
            ent = struct.unpack_from("<H", buf, pos + 8 + k * 2)[0]
            rtype = ent >> 12
            roff = ent & 0xFFF
            if rtype == 0:
                continue
            elif rtype == 3:  # IMAGE_REL_BASED_HIGHLOW
                foff = page_rva + roff
                val = struct.unpack_from("<I", buf, foff)[0]
                struct.pack_into("<I", buf, foff, (val + delta) & 0xFFFFFFFF)
            else:
                raise ValueError(f"Unsupported PE32 reloc type {rtype}")
        pos += blk_sz
    struct.pack_into("<I", buf, opt + 28, new_base & 0xFFFFFFFF)
    return cr.recompute_pe_checksum(bytes(buf))


def compile_a134s3_base(
    intel_size: int,
    cache: dict[int, bytes],
    workdir: pathlib.Path,
) -> bytes:
    if intel_size in cache:
        return cache[intel_size]
    cl32 = find_msvc_x86_tool("cl.exe")
    link32 = find_msvc_x86_tool("link.exe")
    prof = cr.INTEL_SETUP_PROFILES[intel_size]
    defs = [f"/D{k}=0x{v:04X}U" for k, v in prof.items()]
    sub = workdir / f"s3pei_{intel_size:04X}"
    sub.mkdir(parents=True, exist_ok=True)
    obj = sub / "A134S3Pei.obj"
    efi = sub / "A134S3Pei.efi"
    p1 = subprocess.run(
        [cl32, "/nologo", "/c", "/O1", "/Gs999999", "/kernel", "/Zl", "/GS-", *defs,
         f"/Fo{obj}", str(COMMON_SRC / "A134S3Pei.c")],
        cwd=sub, capture_output=True, text=True,
    )
    if p1.returncode != 0:
        raise RuntimeError(f"cl32 failed for A134S3Pei {intel_size:#x}:\n{p1.stdout}\n{p1.stderr}")
    p2 = subprocess.run(
        [link32, "/nologo", "/MACHINE:X86", "/SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0",
         "/ENTRY:PeiEntry", "/NODEFAULTLIB", "/OPT:REF", "/OPT:ICF", "/DRIVER",
         "/ALIGN:32", "/FILEALIGN:32", "/BASE:0x10000", "/FIXED:NO", "/RELEASE",
         str(obj), f"/OUT:{efi}"],
        cwd=sub, capture_output=True, text=True,
    )
    if p2.returncode != 0:
        raise RuntimeError(f"link32 failed for A134S3Pei {intel_size:#x}:\n{p2.stdout}\n{p2.stderr}")
    pe = efi.read_bytes()
    cache[intel_size] = pe
    return pe


def inject_a134s3pei(buf: bytearray, base_pe32: bytes) -> str | None:
    """Inject or update A134S3Pei in FV[2] (VTF FV) by splitting the PAD before VTF."""
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(bytes(buf)):
        fv_sub = bytes(buf[fv_s : fv_s + fv_l])
        if G_VTF_LE not in fv_sub:
            continue
        pos = fv_hl
        entries = []
        while pos + 24 <= fv_l:
            pos = (pos + 7) & ~7
            if pos + 24 > fv_l or fv_sub[pos : pos + 24] == b"\xff" * 24:
                break
            fg = fv_sub[pos : pos + 16]
            ft = fv_sub[pos + 0x12]
            fsz = struct.unpack("<I", fv_sub[pos + 0x14 : pos + 0x17] + b"\x00")[0]
            entries.append((pos, fg, ft, fsz))
            pos += fsz

        if len(entries) < 2 or entries[-1][1] != G_VTF_LE:
            raise RuntimeError(f"Unexpected FV@0x{fv_s:X} tail (no VTF at end)")

        vtf_rel = entries[-1][0]
        pad_entry = entries[-2]
        if pad_entry[2] != 0xF0:
            raise RuntimeError(f"Expected PAD before VTF in FV@0x{fv_s:X}")

        existing_s3 = None
        if len(entries) >= 3 and entries[-3][1] == G_A134S3_LE:
            existing_s3 = entries[-3]
            slot_rel = existing_s3[0]
        else:
            slot_rel = pad_entry[0]

        slot_end_rel = vtf_rel  # We own [slot_rel .. vtf_rel) completely!
        ffs_abs = fv_s + slot_rel
        depex_sec_aligned = (4 + len(A134S3_DEPEX) + 3) & ~3  # 0x3C
        xip_base = 0xFF800000 + ffs_abs + 24 + depex_sec_aligned + 4
        rebased_pe = rebase_pe32_xip(base_pe32, xip_base)

        # Check if already identical
        if existing_s3 is not None:
            ex_body = fv_sub[existing_s3[0] + 24 : existing_s3[0] + existing_s3[3]]
            ex_secs = ac.parse_sections(ex_body)
            ex_pe = next((sd for st, sd in ex_secs if isinstance(st, int) and st == 0x10), None)
            if pe_logical_equal(ex_pe, rebased_pe):
                return None

        ui = "A134S3Pei\x00".encode("utf-16le")
        body = cr.build_sections([(0x1B, A134S3_DEPEX), (0x10, rebased_pe), (0x15, ui)])
        new_ffs = cr.build_ffs(G_A134S3_LE, 0x06, 0x00, body, state=0xF8)
        aligned_len = (len(new_ffs) + 7) & ~7
        rem_pad = (slot_end_rel - slot_rel) - aligned_len
        if rem_pad < 24:
            raise RuntimeError(f"Insufficient PAD space before VTF in FV@0x{fv_s:X}: rem={rem_pad}")

        abs_start = fv_s + slot_rel
        buf[abs_start : abs_start + len(new_ffs)] = new_ffs
        if aligned_len > len(new_ffs):
            buf[abs_start + len(new_ffs) : abs_start + aligned_len] = b"\xff" * (aligned_len - len(new_ffs))
        buf[abs_start + aligned_len : fv_s + slot_end_rel] = cr.build_ffs_pad(rem_pad)
        cr.update_fv_checksum(buf, fv_s, fv_hl)
        return f"A134S3Pei(@0x{ffs_abs:X},base=0x{xip_base:08X})"
    raise RuntimeError("VTF FV not found in image")


def compile_mpall(
    intel_size: int,
    var_prefix: str,
    cache: dict[tuple[int, str], bytes],
    workdir: pathlib.Path,
) -> bytes:
    key = (intel_size, var_prefix)
    if key in cache:
        return cache[key]
    ml64 = cr.find_msvc_tool("ml64.exe")
    cl = cr.find_msvc_tool("cl.exe")
    link = cr.find_msvc_tool("link.exe")
    prof = cr.INTEL_SETUP_PROFILES[intel_size]
    defs = [
        f"/D{k}=0x{v:04X}U"
        for k, v in prof.items()
        if k in (
            "INTEL_SETUP_SIZE", "OFF_OC_FEATURE", "OFF_CORE_VOLT_MV", "OFF_CORE_VOLT_NEG",
            "OFF_CLR_VOLT_MV", "OFF_CLR_VOLT_NEG", "OFF_SA_VOLT_MV", "OFF_SA_VOLT_NEG",
        )
    ]
    defs.append(f'/DMP_VAR_PREFIX="{var_prefix}"')
    defs.append("/DMP_ENABLE_SA_CSR=1")

    sub = workdir / f"mpall_{intel_size:04X}_{var_prefix}"
    sub.mkdir(parents=True, exist_ok=True)
    obj_chk = sub / "chkstk.obj"
    obj_c = sub / "X99MpAll.obj"
    efi = sub / f"{var_prefix}MpAll.efi"
    for cmd in [
        [ml64, "/nologo", "/c", f"/Fo{obj_chk}", str(COMMON_SRC / "chkstk.asm")],
        [cl, "/nologo", "/c", "/O1", "/Gs999999", "/kernel", "/Zl", "/GS-", "/D_AMD64_", *defs,
         f"/Fo{obj_c}", str(COMMON_SRC / "X99MpAll.c")],
        [link, "/nologo", "/SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0", "/ENTRY:EfiDriverEntry",
         "/NODEFAULTLIB", "/OPT:REF", "/OPT:ICF", "/BASE:0x10000", "/FIXED:NO", "/RELEASE",
         str(obj_c), str(obj_chk), f"/OUT:{efi}"],
    ]:
        p = subprocess.run(cmd, cwd=sub, capture_output=True, text=True)
        if p.returncode != 0:
            raise RuntimeError(f"MpAll build failed {key}:\n{p.stdout}\n{p.stderr}")
    pe = cr.recompute_pe_checksum(efi.read_bytes())
    aud = ad.audit_pe_bytes(pe)
    if not aud["passed"]:
        raise AssertionError(f"MpAll PE audit failed {key}: {aud['issues']}")
    cache[key] = pe
    return pe


def make_v51_brand(cur_brand: dict, board_name: str) -> dict:
    tag = cur_brand.get("brand_tag") or f"SnowMod-{board_name}"
    if not tag.endswith("-v5.1"):
        if board_name == "Koenao-X99-EV3-V2.0":
            tag = "SnowMod-EV3-V2-v5.1"
        else:
            base = re.sub(r"-(?:v5\.1|v5|V2\.1|V2|V10|V11|10|12|005|135)$", "", tag)
            tag = f"{base}-v5.1"
    bb = cur_brand.get("brand_bb_version") or ""
    if " / " in bb:
        left, right = bb.split(" / ", 1)
        if not right.endswith("-v5.1"):
            if board_name == "Koenao-X99-EV3-V2.0":
                right = "SnowMod-EV3-V2-v5.1"
            else:
                rbase = re.sub(r"-(?:v5\.1|v5|V2\.1|V2|V10|V11|10|12|005|135)$", "", right)
                right = f"{rbase}-v5.1"
        bb = f"{left} / {right}"
    else:
        bb = tag
    vendor = cur_brand.get("brand_vendor") or "SnowMod-X99BIOS (AMI)"
    sys_prod = cur_brand.get("brand_sys_product") or f"{board_name} (SnowMod-X99BIOS)"
    oem = f"SnowMod-X99BIOS | Build: {tag} | https://github.com/snow930/SnowMod-X99BIOS"
    return {
        "brand_vendor": vendor,
        "brand_tag": tag,
        "brand_bios_date": V51_BIOS_DATE,
        "brand_sys_product": sys_prod,
        "brand_bb_version": bb,
        "brand_oem_string": oem,
    }


def compile_brand(
    brand: dict,
    cache: dict[tuple, bytes],
    workdir: pathlib.Path,
) -> bytes:
    key = (
        brand["brand_vendor"],
        brand["brand_tag"],
        brand["brand_bios_date"],
        brand["brand_sys_product"],
        brand["brand_bb_version"],
        brand["brand_oem_string"],
    )
    if key in cache:
        return cache[key]
    ml64 = cr.find_msvc_tool("ml64.exe")
    cl = cr.find_msvc_tool("cl.exe")
    link = cr.find_msvc_tool("link.exe")
    safe = re.sub(r"[^A-Za-z0-9_]", "_", brand["brand_tag"])
    sub = workdir / f"brand_{safe}"
    sub.mkdir(parents=True, exist_ok=True)
    obj_chk = sub / "chkstk.obj"
    obj_c = sub / "SnowModBrandDxe.obj"
    efi = sub / "SnowModBrandDxe.efi"
    bdefs = [
        f'/DBRAND_VENDOR="{brand["brand_vendor"]}"',
        f'/DBRAND_TAG="{brand["brand_tag"]}"',
        f'/DBRAND_BIOS_DATE="{brand["brand_bios_date"]}"',
        f'/DBRAND_SYS_PRODUCT="{brand["brand_sys_product"]}"',
        f'/DBRAND_BB_VERSION="{brand["brand_bb_version"]}"',
        f'/DBRAND_OEM_STRING="{brand["brand_oem_string"]}"',
    ]
    for cmd in [
        [ml64, "/nologo", "/c", f"/Fo{obj_chk}", str(COMMON_SRC / "chkstk.asm")],
        [cl, "/nologo", "/c", "/O1", "/Gs999999", "/kernel", "/Zl", "/GS-", "/D_AMD64_", *bdefs,
         f"/Fo{obj_c}", str(COMMON_SRC / "SnowModBrandDxe.c")],
        [link, "/nologo", "/SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0", "/ENTRY:EfiDriverEntry",
         "/NODEFAULTLIB", "/OPT:REF", "/OPT:ICF", "/BASE:0x10000", "/FIXED:NO", "/RELEASE",
         str(obj_c), str(obj_chk), f"/OUT:{efi}"],
    ]:
        p = subprocess.run(cmd, cwd=sub, capture_output=True, text=True)
        if p.returncode != 0:
            raise RuntimeError(f"Brand build failed {brand['brand_tag']}:\n{p.stdout}\n{p.stderr}")
    pe = cr.recompute_pe_checksum(efi.read_bytes())
    aud = ad.audit_pe_bytes(pe)
    if not aud["passed"]:
        raise AssertionError(f"Brand PE audit failed {brand['brand_tag']}: {aud['issues']}")
    cache[key] = pe
    return pe


def rebuild_pe_ffs_body(orig_body: bytes, new_pe: bytes) -> bytes:
    """Rebuild an FFS body (LZMA-compressed or uncompressed) replacing its PE32 section while preserving ALL outer sections (e.g. 0x13 DXE_DEPEX)."""
    return cr.rebuild_ppm_body_with_pe(orig_body, new_pe)


def restore_missing_outer_depex(buf: bytearray, bak8: bytes) -> list[str]:
    """Restore any outer 0x13 (DXE_DEPEX) section present in bak8 that was dropped from cur8."""
    bak_depex: dict[bytes, bytes] = {}
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(bak8):
        fv_sub = bak8[fv_s : fv_s + fv_l]
        for fpos, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
            if ft == 0xF0:
                continue
            osecs = cr.parse_outer_sections(fb)
            for st, sd in osecs:
                if st == 0x13:
                    bak_depex[fg] = sd
                    break

    restored: list[str] = []
    # Collect targets first so replace_or_relocate_ffs doesn't mutate while iterating
    to_fix: list[tuple[bytes, int, int, bytes, bytes]] = []
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(bytes(buf)):
        fv_sub = bytes(buf[fv_s : fv_s + fv_l])
        for fpos, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
            if ft == 0xF0 or fg not in bak_depex:
                continue
            osecs = cr.parse_outer_sections(fb)
            if not any(st == 0x13 for st, _ in osecs):
                to_fix.append((fg, ft, fv_sub[fpos + 0x13], fb, bak_depex[fg]))

    for fg, ft, attr, fb, depex_data in to_fix:
        osecs = cr.parse_outer_sections(fb)
        new_body = cr.build_sections([(0x13, depex_data)] + osecs)
        new_ffs = cr.build_ffs(fg, ft, attr, new_body, state=0xF8)
        cr.replace_or_relocate_ffs(buf, fg, new_ffs)
        gshort = str(uuid.UUID(bytes_le=fg)).upper()[:8]
        restored.append(f"RestoreDEPEX({gshort})")
    return restored


def check_outer_depex_preserved(bak8: bytes, post8: bytes) -> list[str]:
    """Verify every FFS with outer 0x13 DXE_DEPEX in bak8 still has exact outer 0x13 in post8."""
    bak_depex: dict[bytes, bytes] = {}
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(bak8):
        fv_sub = bak8[fv_s : fv_s + fv_l]
        for fpos, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
            if ft == 0xF0:
                continue
            for st, sd in cr.parse_outer_sections(fb):
                if st == 0x13:
                    bak_depex[fg] = sd
                    break

    issues: list[str] = []
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(post8):
        fv_sub = post8[fv_s : fv_s + fv_l]
        for fpos, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
            if ft == 0xF0 or fg not in bak_depex:
                continue
            cur_depex = next((sd for st, sd in cr.parse_outer_sections(fb) if st == 0x13), None)
            if cur_depex != bak_depex[fg]:
                gstr = str(uuid.UUID(bytes_le=fg)).upper()
                issues.append(f"Missing/mismatched outer DXE_DEPEX on {gstr}")
    return issues


def find_ffs_raw(buf: bytes, guid_le: bytes) -> tuple[int, int, int, bytes] | None:
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(buf):
        fv_sub = buf[fv_s : fv_s + fv_l]
        for fpos, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
            if fg == guid_le:
                return fv_s + fpos, ft, fv_sub[fpos + 0x13], fb
    return None


def patch_platform_auto_tdp_hii(buf: bytearray) -> str | None:
    """In-place same-length UTF-16LE replacement of 205W/220W/230W/250W fallback text -> Auto TDP in Platform PE."""
    hit = find_ffs_raw(bytes(buf), G_PLAT_LE)
    if not hit:
        return None
    _, orig_ft, orig_attr, orig_body = hit
    mods, _ = ac.extract_modules(bytes(buf))
    pe = mods[ac.GUID_PLAT]["pe"]
    new_pe = bytearray(pe)
    str_repls = [
        ("0 = 自动（A134C001 兜底 205W）", "0 = 自动（使用 CPU 出厂熔丝 TDP值）"),
        ("0 = 自动（A134C001 兜底 220W）", "0 = 自动（使用 CPU 出厂熔丝 TDP值）"),
        ("0 = 自动（兜底 230W）", "0 = 自动（出厂熔丝TDP）"),
        ("0 = 自动（兜底 250W）", "0 = 自动（出厂熔丝TDP）"),
        ("[本固件] 未锁定时默认自动放宽至 205 W（若手动设更高值则自动保留）。", "[本固件] 设为 0(Auto)时按 CPU 熔丝 TDP 运行（可手设）。"),
        ("[本固件] 未锁定时默认自动放宽至 220 W（若手动设更高值则自动保留）。", "[本固件] 设为 0(Auto)时按 CPU 熔丝 TDP 运行（可手设）。"),
        ("[本固件] 未锁定时默认自动放宽至 230 W（若手动设更高值则自动保留）。", "[本固件] 设为 0(Auto)时按 CPU 熔丝 TDP 运行（可手设）。"),
        ("[本固件] 未锁定时默认自动放宽至 250 W（若手动设更高值则自动保留）。", "[本固件] 设为 0(Auto)时按 CPU 熔丝 TDP 运行（可手设）。"),
        ("[本固件] 默认自动放宽至 205 W（若手动设更高值则自动保留）。", "[本固件] 设为 0 即 Auto 使用 CPU 出厂熔丝 TDP。"),
        ("[本固件] 默认自动放宽至 220 W（若手动设更高值则自动保留）。", "[本固件] 设为 0 即 Auto 使用 CPU 出厂熔丝 TDP。"),
        ("[本固件] 默认自动放宽至 230 W（若手动设更高值则自动保留）。", "[本固件] 设为 0 即 Auto 使用 CPU 出厂熔丝 TDP。"),
        ("[本固件] 默认自动放宽至 250 W（若手动设更高值则自动保留）。", "[本固件] 设为 0 即 Auto 使用 CPU 出厂熔丝 TDP。"),
        ("为 0 时回退 205 W", "为 0 时按出厂熔丝TDP"),
        ("为 0 时回退 230 W", "为 0 时按出厂熔丝TDP"),
        ("0(Auto) 时 A134C001 以 205 W 兜底", "0(Auto) 时 A134 使用 CPU 出厂熔丝TDP"),
        ("0(Auto) 时以 230 W 兜底", "0(Auto) 时按出厂熔丝 TDP。"),
        ("0 = Auto 时回退 205 W", "0 = Auto 时按出厂熔丝TDP"),
        ("0 = Auto 时回退 230 W", "0 = Auto 时按出厂熔丝TDP"),
        ("设为 0 或未启用时自动放宽至 205 W", "设为 0 或未启用时按 CPU 出厂TDP"),
        ("设为 0 或未启用时自动放宽至 230 W", "设为 0 或未启用时按 CPU 出厂TDP"),
        ("否则回退 230 W。", "否则使用出厂 TDP。"),
        ("0 = Auto 时 A134C001 按 205 W 兜底", "0 = Auto 时 A134C001 按出厂 TDP 运行"),
        ("0 = Auto 时 A134C001 按 230 W 兜底", "0 = Auto 时 A134C001 按出厂 TDP 运行"),
        ("值 0=Auto 回退 230W。", "0=Auto 使用出厂熔丝 TDP"),
    ]
    count = 0
    for old_s, new_s in str_repls:
        old_b = old_s.encode("utf-16le")
        new_b = new_s.encode("utf-16le")
        assert len(old_b) == len(new_b), f"Length mismatch: {old_s!r} ({len(old_s)}) vs {new_s!r} ({len(new_s)})"
        pos = 0
        while True:
            idx = new_pe.find(old_b, pos)
            if idx == -1:
                break
            new_pe[idx : idx + len(old_b)] = new_b
            count += 1
            pos = idx + len(new_b)
    if count == 0:
        return None
    fixed_pe = cr.recompute_pe_checksum(bytes(new_pe))
    new_body = rebuild_pe_ffs_body(orig_body, fixed_pe)
    new_ffs = cr.build_ffs(G_PLAT_LE, orig_ft, orig_attr, new_body, state=0xF8)
    cr.replace_or_relocate_ffs(buf, G_PLAT_LE, new_ffs)
    return f"PlatHII(AutoTDP x{count})"


def iter_ifr_ops(pe: bytes):
    i = 0
    while i < len(pe) - 8:
        if pe[i + 3] == 0x02 and pe[i + 4] == 0x0E:
            plen = struct.unpack_from("<I", pe, i)[0] & 0xFFFFFF
            if 64 <= plen <= len(pe) - i:
                p = i + 4
                end = i + plen
                ops = []
                ok = True
                while p + 2 <= end:
                    op = pe[p]
                    raw_ln = pe[p + 1]
                    ln = raw_ln & 0x7F
                    sc = bool(raw_ln & 0x80)
                    if ln < 2 or p + ln > end:
                        ok = False
                        break
                    ops.append((p, op, sc, ln, pe[p : p + ln]))
                    p += ln
                if ok and p == end:
                    yield i, ops
                    i = end
                    continue
        i += 1


def find_setup_s3_controls(setup_pe: bytes) -> list[dict]:
    """Return list of ACPI Sleep State controls in Setup IFR that expose S3 (val=2)."""
    smap = {}
    # Parse en-US HII strings with 1-based token IDs
    i = 0
    while i < len(setup_pe) - 48:
        if setup_pe[i + 3] == 0x04:
            plen = struct.unpack_from("<I", setup_pe, i)[0] & 0xFFFFFF
            hdr_sz, str_off = struct.unpack_from("<II", setup_pe, i + 4)
            if 48 <= hdr_sz <= 96 and hdr_sz == str_off and 64 < plen <= len(setup_pe) - i:
                lang_raw = setup_pe[i + 46 : i + hdr_sz]
                if b"\x00" in lang_raw and lang_raw.split(b"\x00", 1)[0] == b"en-US":
                    p = i + str_off
                    end = i + plen
                    sid = 1
                    while p < end:
                        bt = setup_pe[p]; p += 1
                        if bt == 0x00: break
                        elif bt == 0x01:
                            z = setup_pe.find(b"\x00", p, end); p = z + 1 if z != -1 else end
                        elif bt == 0x02:
                            p += 1; z = setup_pe.find(b"\x00", p, end); p = z + 1 if z != -1 else end
                        elif bt in (0x10, 0x11, 0x12): break
                        elif bt == 0x14:
                            z = p
                            while z + 1 < end and (setup_pe[z] != 0 or setup_pe[z + 1] != 0): z += 2
                            smap[sid] = setup_pe[p:z].decode("utf-16le", "ignore"); sid += 1; p = z + 2
                        elif bt == 0x15:
                            p += 1; z = p
                            while z + 1 < end and (setup_pe[z] != 0 or setup_pe[z + 1] != 0): z += 2
                            smap[sid] = setup_pe[p:z].decode("utf-16le", "ignore"); sid += 1; p = z + 2
                        elif bt == 0x16:
                            cnt = setup_pe[p]; p += 1
                            for _ in range(cnt):
                                z = p
                                while z + 1 < end and (setup_pe[z] != 0 or setup_pe[z + 1] != 0): z += 2
                                smap[sid] = setup_pe[p:z].decode("utf-16le", "ignore"); sid += 1; p = z + 2
                        elif bt in (0x20, 0x21):
                            sid += struct.unpack_from("<H", setup_pe, p)[0]; p += 2
                        elif bt == 0x22:
                            sid += setup_pe[p]; p += 1
                        elif bt == 0x30:
                            p += 1 + (setup_pe[p] if p < end else 0)
                        elif bt == 0x31:
                            p += 2 + (struct.unpack_from("<H", setup_pe, p)[0] if p + 1 < end else 0)
                        elif bt == 0x32:
                            p += 4 + (struct.unpack_from("<I", setup_pe, p)[0] if p + 3 < end else 0)
                        else:
                            break
                    i += plen
                    continue
        i += 1

    ctrls = []
    for pkg_off, ops in iter_ifr_ops(setup_pe):
        vstores = {}
        for idx, (off, op, sc, ln, raw) in enumerate(ops):
            if op == 0x24 and ln >= 23:
                vsid, vsz = struct.unpack_from("<HH", raw, 18)
                vstores[vsid] = raw[22:].split(b"\x00", 1)[0].decode("ascii", "ignore")
            elif op == 0x05 and ln >= 12:
                pid, hid, qid, vsid, voff = struct.unpack_from("<HHHHH", raw, 2)
                if vstores.get(vsid) == "Setup" and ("ACPI" in smap.get(pid, "") or "睡眠" in smap.get(pid, "") or "Sleep" in smap.get(pid, "")):
                    opts = []
                    depth = 1 if sc else 0
                    j = idx + 1
                    while j < len(ops) and depth > 0:
                        coff, cop, csc, cln, craw = ops[j]
                        if csc: depth += 1
                        if cop == 0x09 and cln >= 7:
                            opts.append((coff, craw[4], craw[6]))  # (pe_off, flags, val)
                        elif cop == 0x29:
                            depth -= 1
                        j += 1
                    if any(val == 2 for _, _, val in opts):
                        ctrls.append({
                            "pkg_off": pkg_off,
                            "pkg_rel": off - pkg_off,
                            "voff": voff,
                            "opts": opts,
                        })
    return ctrls


def patch_setup_s3_4stores(buf: bytearray) -> list[str]:
    """Enable ACPI Sleep State = S3 (2) in FV_NVRAM StdDefaults, 9221315B, $SPF, and Setup IFR."""
    actions: list[str] = []
    mods, _ = ac.extract_modules(bytes(buf))
    setup_pe = mods[xri.GUID_SETUP]["pe"]
    ctrls = find_setup_s3_controls(setup_pe)
    if not ctrls:
        return actions

    voff = ctrls[0]["voff"]

    # 1. FV_NVRAM StdDefaults (both FV0 and FV1 if StdDefaults present)
    nv_changed = 0
    for rs in (0x000000, 0x040000):
        _, _, vmap = cr.find_stddef_longest(bytes(buf), rs)
        if "Setup" in vmap:
            data_abs, data_b = vmap["Setup"]
            if voff < len(data_b) and buf[data_abs + voff] != 2:
                buf[data_abs + voff] = 2
                nv_changed += 1
    if nv_changed:
        actions.append(f"NVRAM_S3(0x{voff:X}=2)")

    # 2. 9221315B FFS
    hit922 = find_ffs_raw(bytes(buf), G_922_LE)
    if hit922:
        _, ft9, attr9, body9 = hit922
        secs9 = ac.parse_sections(body9)
        lz9 = next((s for s in secs9 if isinstance(s[0], int) and s[0] == 0x02 and s[1][:16] == ac.GUID_LZMA), None)
        raw19 = next((d for t, d in secs9 if isinstance(t, int) and t == 0x19), None)
        if raw19 and raw19.startswith(b"NVAR"):
            raw19_ba = bytearray(raw19)
            z = raw19_ba.find(b"\x00", 11)
            sp = z + 1
            best_off = None
            best_len = -1
            while sp + 10 < len(raw19_ba) and raw19_ba[sp : sp + 4] == b"NVAR":
                ssz = struct.unpack_from("<H", raw19_ba, sp + 4)[0]
                if ssz < 10 or sp + ssz > len(raw19_ba):
                    break
                ze = raw19_ba.find(b"\x00", sp + 11, sp + ssz)
                if ze > sp + 11 and raw19_ba[sp + 11 : ze] == b"Setup":
                    dlen = (sp + ssz) - (ze + 1)
                    if dlen > best_len:
                        best_len = dlen
                        best_off = ze + 1
                sp += ssz
            if best_off is not None and voff < best_len and raw19_ba[best_off + voff] != 2:
                raw19_ba[best_off + voff] = 2
                if lz9:
                    orig_lzhdr = bytearray(lz9[1][:20])
                    doff = struct.unpack_from("<H", lz9[1], 16)[0]
                    orig_pl = lz9[1][doff - 4 :]
                    inner = []
                    after_lz = False
                    for item in secs9:
                        if item[0] == 0x02 and item[1][:16] == ac.GUID_LZMA:
                            after_lz = True
                            continue
                        if after_lz and isinstance(item[0], int):
                            st, sd = item
                            inner.append((st, bytes(raw19_ba) if st == 0x19 else sd))
                    inner_stream = cr.build_sections(inner)
                    comp = cr.lzma_compress_efi_with_hdr(inner_stream, orig_pl)
                    attr_val = struct.unpack_from("<H", orig_lzhdr, 18)[0] | 0x01
                    struct.pack_into("<H", orig_lzhdr, 18, attr_val)
                    new_body9 = cr.build_sections([(0x02, bytes(orig_lzhdr) + comp)])
                else:
                    direct9 = [(st, bytes(raw19_ba) if st == 0x19 else sd) for st, sd in secs9 if isinstance(st, int)]
                    new_body9 = cr.build_sections(direct9)
                new_ffs9 = cr.build_ffs(G_922_LE, ft9, attr9, new_body9, state=0xF8)
                cr.replace_or_relocate_ffs(buf, G_922_LE, new_ffs9)
                actions.append(f"9221315B_S3(0x{voff:X}=2)")

    # 3. $SPF (FE612B72)
    hit_spf = find_ffs_raw(bytes(buf), cr.G_SPF_LE)
    if hit_spf:
        _, fts, attrs, bodys = hit_spf
        secss = ac.parse_sections(bodys)
        lzs = next((s for s in secss if isinstance(s[0], int) and s[0] == 0x02 and s[1][:16] == ac.GUID_LZMA), None)
        if lzs:
            orig_lzhdr = bytearray(lzs[1][:20])
            doff = struct.unpack_from("<H", lzs[1], 16)[0]
            orig_pl = lzs[1][doff - 4 :]
            dec = ac.lzma_decompress_efi(orig_pl)
            dsecs = [(t, d) for t, d in ac.parse_sections(dec) if isinstance(t, int)]
        else:
            dsecs = [(t, d) for t, d in secss if isinstance(t, int)]
        sec18 = next((d for t, d in dsecs if t == 0x18), None)
        if sec18 and sec18[16:20] == b"$SPF":
            spf_ba = bytearray(sec18[16:])
            spf_updated = 0
            pkg_rels = [c["pkg_rel"] for c in ctrls]
            pos = 0
            while True:
                idx = spf_ba.find(b"\xff\xff\x00\x00\x09\x00\x00\x00", pos)
                if idx == -1:
                    break
                c = idx - 4
                if c >= 0 and c + 0x34 <= len(spf_ba):
                    ctype = struct.unpack_from("<H", spf_ba, c)[0]
                    cvar = struct.unpack_from("<H", spf_ba, c + 0x12)[0]
                    cptr = struct.unpack_from("<I", spf_ba, c + 0x14)[0]
                    dw = struct.unpack_from("<H", spf_ba, c + 0x24)[0]
                    if ctype == 6 and cvar == 1 and dw in (1, 2) and any(abs(cptr - pr) <= 0x10 for pr in pkg_rels):
                        val_b = struct.pack("<H", 2) if dw == 2 else b"\x02"
                        if spf_ba[c + 0x2C : c + 0x2C + dw] != val_b or spf_ba[c + 0x2C + dw : c + 0x2C + 2 * dw] != val_b:
                            spf_ba[c + 0x2C : c + 0x2C + dw] = val_b
                            spf_ba[c + 0x2C + dw : c + 0x2C + 2 * dw] = val_b
                            spf_updated += 1
                pos = idx + 1
            if spf_updated:
                new_sec18 = sec18[:16] + bytes(spf_ba)
                new_dsecs = [(t, new_sec18 if t == 0x18 else d) for t, d in dsecs]
                if lzs:
                    inner_stream = cr.build_sections(new_dsecs)
                    comp = cr.lzma_compress_efi_with_hdr(inner_stream, orig_pl)
                    attr_val = struct.unpack_from("<H", orig_lzhdr, 18)[0] | 0x01
                    struct.pack_into("<H", orig_lzhdr, 18, attr_val)
                    new_bodys = cr.build_sections([(0x02, bytes(orig_lzhdr) + comp)])
                else:
                    new_bodys = cr.build_sections(new_dsecs)
                new_ffss = cr.build_ffs(cr.G_SPF_LE, fts, attrs, new_bodys, state=0xF8)
                cr.replace_or_relocate_ffs(buf, cr.G_SPF_LE, new_ffss)
                actions.append(f"$SPF_S3(x{spf_updated})")

    # 4. Setup IFR ONE_OF_OPTION default flags (and optional same-length HII help update)
    hit_set = find_ffs_raw(bytes(buf), G_SETUP_LE)
    if hit_set:
        _, ft_s, attr_s, body_s = hit_set
        new_spe = bytearray(setup_pe)
        ifr_changed = 0
        for ctrl in ctrls:
            for coff, flags, val in ctrl["opts"]:
                if val == 2:
                    new_flags = (flags & ~0x30) | 0x30
                else:
                    new_flags = flags & ~0x30
                if new_spe[coff + 4] != new_flags:
                    new_spe[coff + 4] = new_flags
                    ifr_changed += 1
        # Same-length UTF-16LE HII help update if present (24 chars -> 24 chars, all glyphs verified)
        old_s3_help = "本固件默认禁用 S3 挂起以避免降压解锁唤醒异常。".encode("utf-16le")
        new_s3_help = "本固件已支持 S3 唤醒后自动恢复全核睿频与降压。".encode("utf-16le")
        assert len(old_s3_help) == len(new_s3_help)
        h_idx = new_spe.find(old_s3_help)
        while h_idx != -1:
            new_spe[h_idx : h_idx + len(old_s3_help)] = new_s3_help
            ifr_changed += 1
            h_idx = new_spe.find(old_s3_help, h_idx + len(new_s3_help))
        if ifr_changed:
            fixed_spe = cr.recompute_pe_checksum(bytes(new_spe))
            new_body_s = rebuild_pe_ffs_body(body_s, fixed_spe)
            new_ffs_s = cr.build_ffs(G_SETUP_LE, ft_s, attr_s, new_body_s, state=0xF8)
            cr.replace_or_relocate_ffs(buf, G_SETUP_LE, new_ffs_s)
            actions.append(f"SetupIFR_S3(x{ifr_changed})")

    return actions


def main() -> int:
    parser = argparse.ArgumentParser(description="Upgrade all 45 SnowMod-X99BIOS boards to v5.1")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--apply", action="store_true")
    parser.add_argument("--board", default=None, help="Optional single board filter")
    args = parser.parse_args()

    bdirs = sorted(
        [d for d in ROOT.iterdir() if d.is_dir() and d.name not in ac.EXCLUDED_DIRS and list(d.glob("*_8M.bin"))],
        key=lambda p: p.name,
    )
    if args.board:
        bdirs = [d for d in bdirs if d.name == args.board]
        if not bdirs:
            raise SystemExit(f"Board not found: {args.board}")

    a134_cache: dict[tuple[int, str], bytes] = {}
    s3_cache: dict[int, bytes] = {}
    mp_cache: dict[tuple[int, str], bytes] = {}
    brand_cache: dict[tuple, bytes] = {}

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = pathlib.Path(tmp)
        total_images = 0
        total_modified = 0
        s3_enabled_boards: list[str] = []

        for bdir in bdirs:
            bak8 = cr.get_bak8(bdir)
            ifd_me = cr.get_bak_16m_prefix(bdir)
            baks, _ = ac.extract_modules(bak8)
            intel_size = cr.get_intelsetup_size(bak8)
            targets = cr.find_target_8ms(bdir)

            prim = ac.find_primary_8m(bdir)
            pmods, _ = ac.extract_modules(prim.read_bytes())
            cur_diag = ac.analyze_a134(pmods[ac.GUID_A134]["pe"])["diag"]
            cur_brand_pe = pmods.get(ac.GUID_BRAND, {}).get("pe") or b""
            v51_brand = make_v51_brand(bp._extract_brand_fields(cur_brand_pe), bdir.name)
            brand_pe = compile_brand(v51_brand, brand_cache, tmp_dir)

            for path8, kind in targets:
                total_images += 1
                is_def = "_DEF_" in path8.name
                orig_8m = path8.read_bytes()
                buf = bytearray(orig_8m)
                changes: list[str] = []

                mods, pre_errs = ac.extract_modules(bytes(buf))
                if pre_errs:
                    raise RuntimeError(f"Pre-existing container errors on {path8}: {pre_errs}")

                # 1. A134C001 v5.1 (v5 & v5_opt only; Classic untouched)
                if kind in ("v5", "v5_opt"):
                    cur_a134 = mods[ac.GUID_A134]
                    cur_info = ac.analyze_a134(cur_a134["pe"])
                    if bdir.name in cr.DIAG_OVERRIDES:
                        diag_tag = cr.DIAG_OVERRIDES[bdir.name]
                    elif cur_info["diag"] and cur_info["diag"] != "-":
                        diag_tag = cur_info["diag"]
                    elif cur_diag and cur_diag != "-":
                        diag_tag = cur_diag
                    else:
                        clean_prefix = re.sub(r"[^A-Za-z0-9]", "", bdir.name)[:5]
                        diag_tag = f"{clean_prefix}A134Dig"

                    new_a134_pe = cr.compile_a134(intel_size, diag_tag, a134_cache, tmp_dir)
                    if (not pe_logical_equal(cur_a134["pe"], new_a134_pe)) or (cur_a134.get("depex") != cr.A134_DEPEX):
                        ui = "A134C001\x00".encode("utf-16le")
                        body = cr.build_sections([(0x13, cr.A134_DEPEX), (0x10, new_a134_pe), (0x15, ui)])
                        new_ffs = cr.build_ffs(cr.G_A134_LE, 0x07, 0x00, body, state=0xF8)
                        cr.replace_or_relocate_ffs(buf, cr.G_A134_LE, new_ffs)
                        changes.append(f"A134C001({intel_size:#x},{diag_tag})")

                # 2. X99MpAll v5.1 with Tau mirror (v5 & v5_opt images containing MpAll)
                if kind in ("v5", "v5_opt") and ac.GUID_MPALL in mods:
                    cur_mp = mods[ac.GUID_MPALL]
                    mp_ui = cur_mp["ui"]
                    mp_prefix = mp_ui.replace("MpAll", "")
                    new_mp_pe = compile_mpall(intel_size, mp_prefix, mp_cache, tmp_dir)
                    if (not pe_logical_equal(cur_mp["pe"], new_mp_pe)) or (cur_mp.get("depex") != cr.A134_DEPEX):
                        ui = f"{mp_ui}\x00".encode("utf-16le")
                        body = cr.build_sections([(0x13, cr.A134_DEPEX), (0x10, new_mp_pe), (0x15, ui)])
                        new_ffs = cr.build_ffs(G_MPALL_LE, 0x07, 0x00, body, state=0xF8)
                        cr.replace_or_relocate_ffs(buf, G_MPALL_LE, new_ffs)
                        changes.append(f"{mp_ui}(Tau)")

                # 3. A134S3Pei 32-bit XIP PEI injection in FV[2] (v5 & v5_opt, both sweetspot & _DEF)
                if kind in ("v5", "v5_opt"):
                    base_s3 = compile_a134s3_base(intel_size, s3_cache, tmp_dir)
                    s3_act = inject_a134s3pei(buf, base_s3)
                    if s3_act:
                        changes.append(s3_act)

                # 4. PpmInitialize 3-site check (v5 & v5_opt except ORIG_PPM_BOARDS)
                if kind in ("v5", "v5_opt") and bdir.name not in cr.ORIG_PPM_BOARDS:
                    cur_ppm = mods[ac.GUID_PPM]
                    new_ppm_pe, ppm_changed = cr.patch_ppm_pe(cur_ppm["pe"])
                    if ppm_changed:
                        hit_ppm = find_ffs_raw(bytes(buf), cr.G_PPM_LE)
                        _, p_ft, p_attr, p_body = hit_ppm
                        new_body = cr.rebuild_ppm_body_with_pe(p_body, new_ppm_pe)
                        new_ffs = cr.build_ffs(cr.G_PPM_LE, p_ft, p_attr, new_body, state=0xF8)
                        cr.replace_or_relocate_ffs(buf, cr.G_PPM_LE, new_ffs)
                        changes.append("PpmInit")

                # 5. Platform HII 205W/220W/230W/250W fallback -> Auto TDP (v5 & v5_opt)
                if kind in ("v5", "v5_opt"):
                    hii_act = patch_platform_auto_tdp_hii(buf)
                    if hii_act:
                        changes.append(hii_act)

                # 6. Enable ACPI Sleep State = S3 (2) on v5/v5_opt sweetspot (non-_DEF) if Setup IFR supports S3
                if kind in ("v5", "v5_opt") and not is_def:
                    s3_acts = patch_setup_s3_4stores(buf)
                    if s3_acts:
                        changes.extend(s3_acts)
                        if bdir.name not in s3_enabled_boards:
                            s3_enabled_boards.append(bdir.name)

                # 7. SnowModBrandDxe uniform -v5.1 (12/12/2026) across ALL 45 boards
                cur_br = mods.get(ac.GUID_BRAND)
                if cur_br and not pe_logical_equal(cur_br["pe"], brand_pe):
                    ui = "SnowModBrandDxe\x00".encode("utf-16le")
                    body = cr.build_sections([(0x13, BRAND_DEPEX), (0x10, brand_pe), (0x15, ui)])
                    new_ffs = cr.build_ffs(G_BRAND_LE, 0x07, 0x00, body, state=0xF8)
                    cr.replace_or_relocate_ffs(buf, G_BRAND_LE, new_ffs)
                    changes.append(f"Brand({v51_brand['brand_tag']})")

                # 7.5 Restore any outer 0x13 DXE_DEPEX dropped by earlier rebuilds
                changes.extend(restore_missing_outer_depex(buf, bak8))

                # 8. $SPF integrity, NVRAM active tail sync, and FV PAD/alignment normalization
                cur_mods_mid, _ = ac.extract_modules(bytes(buf))
                changes.extend(cr.fix_spf_in_rom(buf, bak8, cur_mods_mid, baks))
                changes.extend(cr.sync_nvram(buf, bak8, is_def=is_def))
                changes.extend(cr.normalize_fvs_pads_and_alignment(buf))

                # 9. Full in-memory validation BEFORE touching disk
                post_bytes = bytes(buf)
                assert len(post_bytes) == 0x800000
                depex_errs = check_outer_depex_preserved(bak8, post_bytes)
                if depex_errs:
                    raise AssertionError(f"Post DEPEX check failed on {path8}: {depex_errs}")
                fit_ok, fit_msg = ac.check_fit_and_ucode(post_bytes)
                if not fit_ok:
                    raise AssertionError(f"FIT check failed on {path8}: {fit_msg}")
                p_mods, p_errs = ac.extract_modules(post_bytes)
                p_errs.extend(ac.check_spf_integrity(bak8, post_bytes, baks, p_mods))
                if p_errs:
                    raise AssertionError(f"Post container errors on {path8}: {p_errs}")
                nv_chk = ac.audit_nvram(bak8, post_bytes, is_def=is_def)
                if nv_chk["issues"]:
                    raise AssertionError(f"Post NVRAM errors on {path8}: {nv_chk['issues']}")
                dxe_items = ad.audit_rom_ffs(post_bytes)
                dxe_bad = [it for it in dxe_items if not it["passed"]]
                if dxe_bad:
                    raise AssertionError(f"Post DXE audit failed on {path8}: {dxe_bad}")
                loc_res = xbl.verify_localization(post_bytes)
                if not loc_res["passed"]:
                    raise AssertionError(f"Post localization failed on {path8}: {loc_res['issues']}")
                if kind in ("v5", "v5_opt"):
                    if GUID_A134S3 not in p_mods:
                        raise AssertionError(f"A134S3Pei missing after injection on {path8}")
                    s3_chk, _, _ = ac.pe_checksum_valid(p_mods[GUID_A134S3]["pe"])
                    if not s3_chk:
                        raise AssertionError(f"A134S3Pei PE checksum invalid on {path8}")

                if post_bytes != orig_8m:
                    total_modified += 1
                    print(f"[{'DRY' if args.dry_run else 'WRITE'}] {bdir.name}/{path8.name}: {', '.join(changes)}")
                    if args.apply:
                        path8.write_bytes(post_bytes)
                        rom_path = path8.with_name(path8.name.replace("_8M.bin", ".ROM"))
                        if rom_path.exists():
                            use_prefix = ifd_me if ifd_me is not None else rom_path.read_bytes()[:0x800000]
                            rom_path.write_bytes(use_prefix + post_bytes)
                else:
                    print(f"[CLEAN] {bdir.name}/{path8.name}: converged")

            # 10. Sync tracked board src/*.efi files if present
            if args.apply and (bdir / "src").is_dir():
                src_dir = bdir / "src"
                p_mods_final, _ = ac.extract_modules(ac.find_primary_8m(bdir).read_bytes())
                if (src_dir / "A134C001.efi").exists() and bdir.name not in cr.CLASSIC_BOARDS:
                    (src_dir / "A134C001.efi").write_bytes(p_mods_final[ac.GUID_A134]["pe"])
                if (src_dir / "SnowModBrandDxe.efi").exists():
                    (src_dir / "SnowModBrandDxe.efi").write_bytes(p_mods_final[ac.GUID_BRAND]["pe"])
                if ac.GUID_MPALL in p_mods_final and bdir.name not in cr.CLASSIC_BOARDS:
                    mp_efi = src_dir / f"{p_mods_final[ac.GUID_MPALL]['ui']}.efi"
                    if mp_efi.exists():
                        mp_efi.write_bytes(p_mods_final[ac.GUID_MPALL]["pe"])

        print(f"\nSummary: {total_images} images checked, {total_modified} images {'would be modified' if args.dry_run else 'updated'}.")
        print(f"S3 newly/updated enabled on ({len(s3_enabled_boards)}): {s3_enabled_boards}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
