#!/usr/bin/env python3
"""
SnowMod-X99BIOS firmware convergence & stability closure tool.

Converges all 45 boards across:
  1. A134C001 v5-C recompilation & injection (MSR 0x620 [6:0]=MAX/[14:8]=MIN fix,
     upgrade of 6 legacy v5-early builds, Soyo-X99E-D3 dedicated SoyoA134Dig tag)
     for all v5 primary/DEF builds and all 7 optional *_V5 builds, while keeping
     the 7 verified Classic primary/DEF/NATIVE builds untouched on Classic A134C001.
  2. PpmInitialize (3FFCAE95) 3-site patch + PE OptionalHeader CheckSum unification
     across all v5 primary/DEF builds and all 7 optional *_V5 builds, while keeping
     the 7 Classic primary builds on Orig.
  3. Active NVRAM (FV0/FV1 0xF8) & Setup/IntelSetup tail-node sync against StdDefaults
     deltas on stale primary and modified _DEF images.
  4. Rebuilding 16 MB *.ROM files (preserving bak IFD/ME 0x000000..0x7FFFFF) and
     validating FV/FFS/LZMA/FIT/PE checksums before writing.

Usage:
    python tools/converge_roms.py --dry-run
    python tools/converge_roms.py --apply
"""

from __future__ import annotations

import argparse
import hashlib
import lzma
import pathlib
import re
import shutil
import struct
import subprocess
import tempfile
import uuid

import audit_convergence as ac

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE_C = ROOT / "common" / "src" / "A134C001.c"
CHKSTK_ASM = ROOT / "common" / "src" / "chkstk.asm"
FALLBACK_MSVC_BIN = pathlib.Path(r"C:\Users\nanxi\AppData\Local\Programs\msvc\bin\Hostx64\x64")

G_A134_LE = uuid.UUID(ac.GUID_A134).bytes_le
G_PPM_LE = uuid.UUID(ac.GUID_PPM).bytes_le
G_SPF_LE = uuid.UUID(ac.GUID_SPF).bytes_le
G_PAD_LE = b"\xFF" * 16

# All 45 boards unified on v5.1 (no Classic primary boards remain)
CLASSIC_BOARDS: set[str] = set()

# v5.1 boards that must retain unmodified stock PpmInitialize (e.g. QD4 12x lock / D4M4 reboot)
ORIG_PPM_BOARDS = {
    "Huananzhi-X99-QD4",
    "Koenao-X99D4M4",
}

# Verified 5 IntelSetup struct offset profiles (100% matched across all 45 boards' IFR + StdDefaults)
INTEL_SETUP_PROFILES: dict[int, dict[str, int]] = {
    0x17EC: {
        "INTEL_SETUP_SIZE": 0x17EC,
        "OFF_OC_FEATURE": 0x163F,
        "OFF_CORE_MAX_RATIO": 0x1661,
        "OFF_CORE_VOLT_MV": 0x1665,
        "OFF_CORE_VOLT_NEG": 0x1667,
        "OFF_PL1_EN": 0x13D8,
        "OFF_PL1_VAL": 0x13D6,
        "OFF_PL1_TIME_WIN": 0x13D9,
        "OFF_PL2_EN": 0x13DC,
        "OFF_PL2_VAL": 0x13DD,
        "OFF_CLR_MAX_RATIO": 0x169C,
        "OFF_CLR_VOLT_MV": 0x16A0,
        "OFF_CLR_VOLT_NEG": 0x16A2,
        "OFF_CLR_MIN_RATIO": 0x17C8,
        "OFF_SA_VOLT_MV": 0x16A5,
        "OFF_SA_VOLT_NEG": 0x16A7,
        "OFF_SVID_SUPPORT": 0x16AE,
        "OFF_SVID_VOLT_MV": 0x16AF,
    },
    0x17CB: {
        "INTEL_SETUP_SIZE": 0x17CB,
        "OFF_OC_FEATURE": 0x161E,
        "OFF_CORE_MAX_RATIO": 0x1640,
        "OFF_CORE_VOLT_MV": 0x1644,
        "OFF_CORE_VOLT_NEG": 0x1646,
        "OFF_PL1_EN": 0x13B7,
        "OFF_PL1_VAL": 0x13B5,
        "OFF_PL1_TIME_WIN": 0x13B8,
        "OFF_PL2_EN": 0x13BB,
        "OFF_PL2_VAL": 0x13BC,
        "OFF_CLR_MAX_RATIO": 0x167B,
        "OFF_CLR_VOLT_MV": 0x167F,
        "OFF_CLR_VOLT_NEG": 0x1681,
        "OFF_CLR_MIN_RATIO": 0x17A7,
        "OFF_SA_VOLT_MV": 0x1684,
        "OFF_SA_VOLT_NEG": 0x1686,
        "OFF_SVID_SUPPORT": 0x168D,
        "OFF_SVID_VOLT_MV": 0x168E,
    },
    0x17CA: {
        "INTEL_SETUP_SIZE": 0x17CA,
        "OFF_OC_FEATURE": 0x161E,
        "OFF_CORE_MAX_RATIO": 0x1640,
        "OFF_CORE_VOLT_MV": 0x1644,
        "OFF_CORE_VOLT_NEG": 0x1646,
        "OFF_PL1_EN": 0x13B7,
        "OFF_PL1_VAL": 0x13B5,
        "OFF_PL1_TIME_WIN": 0x13B8,
        "OFF_PL2_EN": 0x13BB,
        "OFF_PL2_VAL": 0x13BC,
        "OFF_CLR_MAX_RATIO": 0x167B,
        "OFF_CLR_VOLT_MV": 0x167F,
        "OFF_CLR_VOLT_NEG": 0x1681,
        "OFF_CLR_MIN_RATIO": 0x17A6,
        "OFF_SA_VOLT_MV": 0x1684,
        "OFF_SA_VOLT_NEG": 0x1686,
        "OFF_SVID_SUPPORT": 0x168D,
        "OFF_SVID_VOLT_MV": 0x168E,
    },
    0x17C5: {
        "INTEL_SETUP_SIZE": 0x17C5,
        "OFF_OC_FEATURE": 0x1619,
        "OFF_CORE_MAX_RATIO": 0x163B,
        "OFF_CORE_VOLT_MV": 0x163F,
        "OFF_CORE_VOLT_NEG": 0x1641,
        "OFF_PL1_EN": 0x13B2,
        "OFF_PL1_VAL": 0x13B0,
        "OFF_PL1_TIME_WIN": 0x13B3,
        "OFF_PL2_EN": 0x13B6,
        "OFF_PL2_VAL": 0x13B7,
        "OFF_CLR_MAX_RATIO": 0x1676,
        "OFF_CLR_VOLT_MV": 0x167A,
        "OFF_CLR_VOLT_NEG": 0x167C,
        "OFF_CLR_MIN_RATIO": 0x17A1,
        "OFF_SA_VOLT_MV": 0x167F,
        "OFF_SA_VOLT_NEG": 0x1681,
        "OFF_SVID_SUPPORT": 0x1688,
        "OFF_SVID_VOLT_MV": 0x1689,
    },
    0x17A4: {
        "INTEL_SETUP_SIZE": 0x17A4,
        "OFF_OC_FEATURE": 0x15F8,
        "OFF_CORE_MAX_RATIO": 0x161A,
        "OFF_CORE_VOLT_MV": 0x161E,
        "OFF_CORE_VOLT_NEG": 0x1620,
        "OFF_PL1_EN": 0x1391,
        "OFF_PL1_VAL": 0x138F,
        "OFF_PL1_TIME_WIN": 0x1392,
        "OFF_PL2_EN": 0x1395,
        "OFF_PL2_VAL": 0x1396,
        "OFF_CLR_MAX_RATIO": 0x1655,
        "OFF_CLR_VOLT_MV": 0x1659,
        "OFF_CLR_VOLT_NEG": 0x165B,
        "OFF_CLR_MIN_RATIO": 0x1780,
        "OFF_SA_VOLT_MV": 0x165E,
        "OFF_SA_VOLT_NEG": 0x1660,
        "OFF_SVID_SUPPORT": 0x1667,
        "OFF_SVID_VOLT_MV": 0x1668,
    },
}

# Diag tags for legacy v5-early boards and boards needing distinct naming
DIAG_OVERRIDES: dict[str, str] = {
    "Soyo-X99E-D3": "SoyoA134Dig",
    "Angxun-X99-P8D3": "P8d3A134Dig",
    "Huananzhi-X99-BD3": "Bd3A134Dig",
    "Jingsha-X99-D8I-PLUS": "D8iA134Dig",
    "Jingyue-X99M-H-D3": "Mhd3A134Dig",
    "Koenao-X99-D3M4": "D3m4A134Dig",
    "Koenao-X99-EV3-V1.23": "Ev3vA134Dig",
}

A134_DEPEX = (
    b"\x02" + uuid.UUID("665e3ff6-46cc-11d4-9a38-0090273fc14d").bytes_le
    + b"\x02" + uuid.UUID("0067835f-9a50-433a-8cbb-852078197814").bytes_le
    + b"\x03\x08"
)


def find_msvc_tool(name: str) -> str:
    found = shutil.which(name)
    if found:
        return found
    for vs_root in (
        pathlib.Path(r"C:\Program Files (x86)\Microsoft Visual Studio"),
        pathlib.Path(r"C:\Program Files\Microsoft Visual Studio"),
    ):
        if vs_root.is_dir():
            cands = sorted(vs_root.glob(f"*/*/VC/Tools/MSVC/*/bin/Hostx64/x64/{name}"), reverse=True)
            if cands:
                return str(cands[0])
    cand = FALLBACK_MSVC_BIN / name
    if cand.exists():
        return str(cand)
    raise FileNotFoundError(f"Cannot locate MSVC tool {name}")


def recompute_pe_checksum(pe: bytes) -> bytes:
    buf = bytearray(pe)
    e_lfanew = struct.unpack_from("<I", buf, 0x3C)[0]
    csum_off = e_lfanew + 0x58
    struct.pack_into("<I", buf, csum_off, 0)
    if len(buf) & 1:
        padded = bytes(buf) + b"\x00"
    else:
        padded = bytes(buf)
    total = 0
    for i in range(0, len(padded), 2):
        total += struct.unpack_from("<H", padded, i)[0]
        total = (total & 0xFFFF) + (total >> 16)
    total = (total & 0xFFFF) + (total >> 16)
    struct.pack_into("<I", buf, csum_off, total + len(pe))
    return bytes(buf)


def build_a134_defs(intel_size: int, diag_tag: str) -> list[str]:
    profile = INTEL_SETUP_PROFILES[intel_size]
    defs = [f"/D{macro}=0x{val:04X}U" for macro, val in profile.items()]
    defs.append(f'/DDIAG_VAR_NAME="{diag_tag}"')
    return defs


def compile_a134(
    intel_size: int,
    diag_tag: str,
    cache: dict[tuple[int, str], bytes],
    workdir: pathlib.Path,
) -> bytes:
    key = (intel_size, diag_tag)
    if key in cache:
        return cache[key]

    ml64 = find_msvc_tool("ml64.exe")
    cl = find_msvc_tool("cl.exe")
    link = find_msvc_tool("link.exe")

    sub = workdir / f"build_{intel_size:04X}_{diag_tag}"
    sub.mkdir(parents=True, exist_ok=True)
    asm_dst = sub / "chkstk.asm"
    asm_dst.write_bytes(CHKSTK_ASM.read_bytes())
    c_dst = sub / "A134C001.c"
    c_dst.write_text(TEMPLATE_C.read_text(encoding="utf-8"), encoding="utf-8")

    obj_chk = sub / "chkstk.obj"
    obj_c = sub / "A134C001.obj"
    efi_out = sub / "A134C001.efi"

    cmds = [
        [ml64, "/nologo", "/c", f"/Fo{obj_chk}", str(asm_dst)],
        [
            cl, "/nologo", "/c", "/O1", "/Gs999999", "/kernel", "/Zl", "/GS-",
            "/D_AMD64_", *build_a134_defs(intel_size, diag_tag), f"/Fo{obj_c}", str(c_dst),
        ],
        [
            link, "/nologo", "/SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0",
            "/ENTRY:EfiDriverEntry", "/NODEFAULTLIB", "/OPT:REF", "/OPT:ICF",
            "/BASE:0x10000", "/FIXED:NO", "/RELEASE",
            str(obj_c), str(obj_chk), f"/OUT:{efi_out}",
        ],
    ]
    for cmd in cmds:
        proc = subprocess.run(cmd, cwd=sub, capture_output=True, text=True)
        if proc.returncode != 0:
            raise RuntimeError(
                f"Compile failed for {key}: {' '.join(cmd)}\n{proc.stdout}\n{proc.stderr}"
            )

    pe = efi_out.read_bytes()
    chk_ok, hdr, calc = ac.pe_checksum_valid(pe)
    if not chk_ok:
        pe = recompute_pe_checksum(pe)
    info = ac.analyze_a134(pe)
    if info["msr620_swap"]:
        raise AssertionError(f"Compiled A134C001 still reports msr620_swap=True for {key}")
    if info["diag"] != diag_tag:
        raise AssertionError(f"Diag mismatch: expected {diag_tag}, got {info['diag']}")
    if not (info["csr"] and info["sa"]):
        raise AssertionError(f"Compiled A134C001 missing csr/sa feature bits: {info}")

    cache[key] = pe
    return pe


def patch_ppm_pe(pe: bytes) -> tuple[bytes, bool]:
    """Apply 3-site PpmInitialize patch + recompute PE CheckSum. Returns (pe_bytes, changed)."""
    sz = len(pe)
    if sz == 15040:  # sigA
        sites = [
            (0x1FA0, b"\x72\x08", b"\xEB\x08"),
            (0x3003, bytes.fromhex("0f83b9010000"), bytes.fromhex("90e9b9010000")),
            (0x32D2, bytes.fromhex("0f83e9010000"), bytes.fromhex("90e9e9010000")),
        ]
    elif sz == 15008:  # sigB
        sites = [
            (0x1F98, b"\x72\x08", b"\xEB\x08"),
            (0x2FFB, bytes.fromhex("0f83b9010000"), bytes.fromhex("90e9b9010000")),
            (0x32CA, bytes.fromhex("0f83e9010000"), bytes.fromhex("90e9e9010000")),
        ]
    else:
        raise ValueError(f"Unsupported PpmInitialize PE size {sz}")

    buf = bytearray(pe)
    for off, orig_b, patch_b in sites:
        cur = bytes(buf[off : off + len(orig_b)])
        if cur == orig_b:
            buf[off : off + len(patch_b)] = patch_b
        elif cur != patch_b:
            raise ValueError(f"Unexpected PpmInitialize bytes at 0x{off:X}: {cur.hex()}")

    csum_ok, _, _ = ac.pe_checksum_valid(bytes(buf))
    out = bytes(buf) if csum_ok else recompute_pe_checksum(bytes(buf))
    return out, (out != pe)


def build_sections(sec_list: list[tuple[int, bytes]]) -> bytes:
    out = bytearray()
    for idx, (sec_type, data) in enumerate(sec_list):
        sz = 4 + len(data)
        out += struct.pack("<I", sz)[:3] + bytes([sec_type]) + data
        if idx < len(sec_list) - 1:
            out += b"\x00" * ((-len(out)) & 3)
    return bytes(out)


def ffs_hdr_checksum(hdr24: bytearray | bytes) -> int:
    s = sum(hdr24[i] for i in range(24) if i not in (0x10, 0x11, 0x17))
    return (0x100 - (s & 0xFF)) & 0xFF


def build_ffs(guid_le: bytes, ftype: int, attr: int, body: bytes, state: int = 0xF8) -> bytes:
    fsz = 24 + len(body)
    hdr = bytearray(guid_le)
    hdr += bytes([0x00, 0xAA, ftype, attr])
    hdr += struct.pack("<I", fsz)[:3]
    hdr += bytes([state])
    hdr[0x10] = ffs_hdr_checksum(hdr)
    return bytes(hdr) + body


def build_ffs_pad(total_size: int) -> bytes:
    assert total_size >= 24
    return build_ffs(G_PAD_LE, 0xF0, 0x00, b"\xFF" * (total_size - 24), state=0xF8)


def update_fv_checksum(buf: bytearray, fv_s: int, fv_hl: int) -> None:
    struct.pack_into("<H", buf, fv_s + 0x32, 0)
    s = 0
    for i in range(0, fv_hl, 2):
        s = (s + struct.unpack_from("<H", buf, fv_s + i)[0]) & 0xFFFF
    struct.pack_into("<H", buf, fv_s + 0x32, (0x10000 - s) & 0xFFFF)


def lzma_compress_efi_with_hdr(inner_stream: bytes, orig_lzma_pl: bytes | None = None) -> bytes:
    """Compress inner_stream with explicit 64-bit uncompressed size matching EDK2/AMI LZMA."""
    if orig_lzma_pl and len(orig_lzma_pl) >= 5:
        prop = orig_lzma_pl[0]
        dict_size = struct.unpack_from("<I", orig_lzma_pl, 1)[0]
        lc = prop % 9
        rem = prop // 9
        lp = rem % 5
        pb = rem // 5
    else:
        prop, dict_size, lc, lp, pb = 0x5D, 0x01000000, 3, 0, 2
    filt = [{
        "id": lzma.FILTER_LZMA1,
        "dict_size": dict_size,
        "lc": lc,
        "lp": lp,
        "pb": pb,
        "mode": lzma.MODE_NORMAL,
        "nice_len": 64,
        "mf": lzma.MF_BT4,
    }]
    raw = lzma.compress(inner_stream, format=lzma.FORMAT_RAW, filters=filt)
    out = bytes([prop]) + struct.pack("<IQ", dict_size, len(inner_stream)) + raw
    dec = ac.lzma_decompress_efi(out)
    if dec != inner_stream:
        raise AssertionError("LZMA round-trip mismatch")
    return out


def parse_outer_sections(body: bytes) -> list[tuple[int, bytes]]:
    """Parse ONLY top-level (non-recursive) EFI sections of an FFS body."""
    out: list[tuple[int, bytes]] = []
    pos = 0
    n = len(body)
    while pos + 4 <= n:
        sz = int.from_bytes(body[pos : pos + 3], "little")
        st = body[pos + 3]
        if sz == 0xFFFFFF and pos + 8 <= n:
            sz = struct.unpack_from("<I", body, pos + 4)[0]
            hdr_len = 8
        else:
            hdr_len = 4
        if sz < hdr_len or pos + sz > n:
            break
        out.append((st, body[pos + hdr_len : pos + sz]))
        pos = (pos + sz + 3) & ~3
    return out


def rebuild_ppm_body_with_pe(orig_body: bytes, new_pe: bytes) -> bytes:
    outer_secs = parse_outer_sections(orig_body)
    has_lzma = any(st == 0x02 and sd[:16] == ac.GUID_LZMA for st, sd in outer_secs)
    if has_lzma:
        rebuilt_outer: list[tuple[int, bytes]] = []
        replaced = False
        for st, sd in outer_secs:
            if st == 0x02 and sd[:16] == ac.GUID_LZMA and not replaced:
                orig_lzma_hdr = bytearray(sd[:20])
                doff = struct.unpack_from("<H", sd, 16)[0]
                orig_pl = sd[doff - 4 :]
                dec = ac.lzma_decompress_efi(orig_pl)
                inner_outer = parse_outer_sections(dec)
                inner = [(ist, new_pe if ist in (0x10, 0x12) else isd) for ist, isd in inner_outer]
                if not any(ist in (0x10, 0x12) for ist, _ in inner):
                    raise ValueError("PE32 not found inside PpmInitialize LZMA stream")
                inner_stream = build_sections(inner)
                comp = lzma_compress_efi_with_hdr(inner_stream, orig_pl)
                attr_val = struct.unpack_from("<H", orig_lzma_hdr, 18)[0] | 0x01
                struct.pack_into("<H", orig_lzma_hdr, 18, attr_val)
                rebuilt_outer.append((0x02, bytes(orig_lzma_hdr) + comp))
                replaced = True
            else:
                rebuilt_outer.append((st, sd))
        return build_sections(rebuilt_outer)
    new_secs = [(st, new_pe if st in (0x10, 0x12) else sd) for st, sd in outer_secs]
    return build_sections(new_secs)


def replace_or_relocate_ffs(buf: bytearray, target_guid: bytes, new_ffs: bytes) -> None:
    """Replace FFS matching target_guid in its FV, using safe in-place or pad+append."""
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(bytes(buf)):
        fv_sub = bytes(buf[fv_s : fv_s + fv_l])
        found_pos = None
        found_sz = 0
        last_end = fv_hl
        scan_p = fv_hl
        while scan_p + 24 <= fv_l:
            scan_p = (scan_p + 7) & ~7
            if scan_p + 24 > fv_l or fv_sub[scan_p : scan_p + 24] == b"\xff" * 24:
                break
            fg = fv_sub[scan_p : scan_p + 16]
            fsz = struct.unpack("<I", fv_sub[scan_p + 0x14 : scan_p + 0x17] + b"\x00")[0]
            if fsz < 24 or scan_p + fsz > fv_l:
                break
            aligned_end = (scan_p + fsz + 7) & ~7
            if aligned_end > last_end:
                last_end = aligned_end
            if fg == target_guid:
                found_pos = scan_p
                found_sz = fsz
            scan_p += fsz
        if found_pos is None:
            continue

        old_slot_len = ((found_sz + 7) & ~7)
        new_aligned = (len(new_ffs) + 7) & ~7
        abs_pos = fv_s + found_pos

        if new_aligned <= old_slot_len:
            gap = old_slot_len - new_aligned
            if gap == 0:
                buf[abs_pos : abs_pos + len(new_ffs)] = new_ffs
                tail_pad = new_aligned - len(new_ffs)
                if tail_pad:
                    buf[abs_pos + len(new_ffs) : abs_pos + new_aligned] = b"\xFF" * tail_pad
                update_fv_checksum(buf, fv_s, fv_hl)
                return
            if gap >= 24:
                buf[abs_pos : abs_pos + len(new_ffs)] = new_ffs
                tail_pad = new_aligned - len(new_ffs)
                if tail_pad:
                    buf[abs_pos + len(new_ffs) : abs_pos + new_aligned] = b"\xFF" * tail_pad
                pad_ffs = build_ffs_pad(gap)
                buf[abs_pos + new_aligned : abs_pos + old_slot_len] = pad_ffs
                update_fv_checksum(buf, fv_s, fv_hl)
                return

        # Either larger than existing slot OR gap in (8, 16) too small for FFS_PAD:
        # Turn entire old slot into FFS_PAD and append new_ffs at trailing free 0xFF region.
        app_rel = (last_end + 7) & ~7
        if app_rel + new_aligned > fv_l:
            raise RuntimeError(f"Insufficient FV free space @ 0x{fv_s:X}: need {new_aligned}, have {fv_l - app_rel}")
        if buf[fv_s + app_rel : fv_s + app_rel + new_aligned] != b"\xFF" * new_aligned:
            raise RuntimeError(f"FV tail @ 0x{fv_s + app_rel:X} is not clean 0xFF")
        buf[abs_pos : abs_pos + old_slot_len] = build_ffs_pad(old_slot_len)
        buf[fv_s + app_rel : fv_s + app_rel + len(new_ffs)] = new_ffs
        update_fv_checksum(buf, fv_s, fv_hl)
        return
    raise KeyError(f"FFS GUID {ac.fmt_guid(target_guid)} not found in image")


def fix_spf_in_rom(buf: bytearray, bak8: bytes, mods: dict, baks: dict) -> list[str]:
    """Repair $SPF inner section layout (0x18+0x15), Platform FormSet length (+15), and LZMA header."""
    actions: list[str] = []

    def _find_spf_ffs(raw_buf: bytes):
        for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(raw_buf):
            fv_sub = raw_buf[fv_s : fv_s + fv_l]
            for fpos, fguid, ft, fbody in ac.iter_ffs(fv_sub, fv_hl):
                if fguid == G_SPF_LE:
                    return fv_s + fpos, ft, fv_sub[fpos + 0x13], fbody
        return None

    b_hit = _find_spf_ffs(bak8)
    m_hit = _find_spf_ffs(bytes(buf))
    if not b_hit or not m_hit:
        return actions

    _, _, _, b_fb = b_hit
    _, m_ft, m_attr, m_fb = m_hit

    def _decode_spf_ffs(fb: bytes):
        secs = ac.parse_sections(fb)
        lz = next((d for t, d in secs if t == 0x02 and len(d) >= 20 and d[:16] == ac.GUID_LZMA), None)
        if lz:
            doff = struct.unpack_from("<H", lz, 16)[0]
            pl = lz[doff - 4 :]
            dec = ac.lzma_decompress_efi(pl)
            dsecs = [(t, d) for t, d in ac.parse_sections(dec) if isinstance(t, int)]
            return True, lz[:20], pl, dec, dsecs
        dsecs = [(t, d) for t, d in secs if isinstance(t, int)]
        return False, None, None, b"", dsecs

    b_lzma, b_lzhdr, b_pl, b_dec, b_dsecs = _decode_spf_ffs(b_fb)
    m_lzma, m_lzhdr, m_pl, m_dec, m_dsecs = _decode_spf_ffs(m_fb)

    b_sec18 = next((d for t, d in b_dsecs if t == 0x18), None)
    if b_sec18 is None:
        return actions
    b_spf_body = b_sec18[16:]

    m_sec18 = next((d for t, d in m_dsecs if t == 0x18), None)
    need_rebuild = False
    if m_sec18 is None:
        # Missing 0x18 / 0x15 wrapper (e.g. EV3-V2.0, F8D-V2.0): m_dec is raw $SPF body
        if not m_dec.startswith(b"$SPF"):
            raise RuntimeError("Unexpected $SPF payload without $SPF header")
        m_spf_body = bytearray(m_dec)
        # Reconstruct exact inner sections from bak (0x18 with 16B subtype GUID + 0x15 UI)
        m_dsecs = [(t, d) for t, d in b_dsecs]
        actions.append("$SPF(restored 0x18+0x15)")
        need_rebuild = True
    else:
        m_spf_body = bytearray(m_sec18[16:])
        b_types = [t for t, _ in b_dsecs]
        m_types = [t for t, _ in m_dsecs]
        if b_types != m_types:
            m_dsecs = [(t, d) for t, d in b_dsecs]
            actions.append("$SPF(restored secs)")
            need_rebuild = True

    # Check Platform FormSet length sync (+15)
    b_plen = ac._plat_formset_len(baks.get(ac.GUID_PLAT, {}).get("pe"))
    m_plen = ac._plat_formset_len(mods.get(ac.GUID_PLAT, {}).get("pe"))
    if b_plen and m_plen and b_plen != m_plen:
        sig = b"\x01\x00\x00\x00" + struct.pack("<I", b_plen) + b"\x02\x00\x00\x00\x19\x00\x00\x00\x68\x00\x00\x00"
        idx = b_spf_body.find(sig)
        if idx != -1:
            cur_val = struct.unpack_from("<I", m_spf_body, idx + 4)[0]
            if cur_val != m_plen:
                struct.pack_into("<I", m_spf_body, idx + 4, m_plen)
                actions.append(f"$SPF(len:{cur_val}->{m_plen}@+0x{idx + 4 + 16:X})")
                need_rebuild = True

    if m_lzma and m_pl:
        exp_sz = struct.unpack_from("<Q", m_pl, 5)[0]
        if exp_sz != len(m_dec):
            actions.append("$SPF(lzma_len)")
            need_rebuild = True

    if not need_rebuild:
        return actions

    new_sec18_data = b_sec18[:16] + bytes(m_spf_body)
    new_dsecs = [(t, new_sec18_data if t == 0x18 else d) for t, d in m_dsecs]
    if m_lzma:
        inner_stream = build_sections(new_dsecs)
        comp = lzma_compress_efi_with_hdr(inner_stream, b_pl or m_pl)
        lzhdr = bytearray(b_lzhdr if b_lzhdr else m_lzhdr)
        # Ensure PROCESSING_REQUIRED (0x01) is set in GuidedSection Attributes
        attr_val = struct.unpack_from("<H", lzhdr, 18)[0] | 0x01
        struct.pack_into("<H", lzhdr, 18, attr_val)
        new_body = build_sections([(0x02, bytes(lzhdr) + comp)])
    else:
        new_body = build_sections(new_dsecs)

    new_ffs = build_ffs(G_SPF_LE, m_ft, m_attr, new_body, state=0xF8)
    replace_or_relocate_ffs(buf, G_SPF_LE, new_ffs)
    return actions


def normalize_fvs_pads_and_alignment(buf: bytearray) -> list[str]:
    """Ensure all FFS_PAD GUIDs are FF..FF and all aligned FFS satisfy (rel+24) % req_align == 0."""
    actions: list[str] = []
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(bytes(buf)):
        fv_sub = bytes(buf[fv_s : fv_s + fv_l])
        entries = []
        f_pos = fv_hl
        has_unaligned = False
        bad_pads = 0
        while f_pos + 24 <= fv_l:
            f_pos = (f_pos + 7) & ~7
            if f_pos + 24 > fv_l or fv_sub[f_pos : f_pos + 24] == b"\xFF" * 24:
                break
            fg = fv_sub[f_pos : f_pos + 16]
            ft = fv_sub[f_pos + 0x12]
            fa = fv_sub[f_pos + 0x13]
            fsz = struct.unpack("<I", fv_sub[f_pos + 0x14 : f_pos + 0x17] + b"\x00")[0]
            if fsz < 24 or f_pos + fsz > fv_l:
                raise RuntimeError(f"Corrupt FFS size {fsz} @ 0x{fv_s + f_pos:06X}")
            entries.append((f_pos, fg, ft, fa, fv_sub[f_pos : f_pos + fsz]))
            if ft == 0xF0:
                if fg != G_PAD_LE:
                    bad_pads += 1
            else:
                req_align = (1, 16, 128, 512, 1024, 4096, 32768, 65536)[(fa >> 3) & 7]
                if (f_pos + 24) % req_align != 0:
                    has_unaligned = True
            f_pos += fsz

        if not has_unaligned and bad_pads == 0:
            continue

        if not has_unaligned:
            # In-place normalize invalid PAD GUIDs to FFFFFFFF-...
            for e_pos, fg, ft, _, raw in entries:
                if ft == 0xF0 and fg != G_PAD_LE:
                    buf[fv_s + e_pos : fv_s + e_pos + len(raw)] = build_ffs_pad(len(raw))
            update_fv_checksum(buf, fv_s, fv_hl)
            actions.append(f"FV@0x{fv_s:X}:norm_pad({bad_pads})")
            continue

        # Repack FV cleanly while preserving leading FvExtHeader PAD (at fv_hl) and FIXED FFS offsets if feasible
        out = bytearray(fv_sub[:fv_hl])
        start_idx = 0
        if entries and entries[0][0] == fv_hl and entries[0][2] == 0xF0:
            # Keep leading FvExtHeader wrapper PAD body verbatim (FvExtHeader lives at ext_off=0x60 inside it!)
            lead_raw = bytearray(entries[0][4])
            if lead_raw[:16] != G_PAD_LE:
                lead_raw[:16] = G_PAD_LE
                lead_raw[0x10] = ffs_hdr_checksum(lead_raw[:24])
            out += lead_raw
            start_idx = 1

        for e_pos, fg, ft, fa, raw in entries[start_idx:]:
            if ft == 0xF0:
                continue
            out += b"\xFF" * ((-len(out)) & 7)
            # Preserve FFS_ATTRIB_FIXED (0x04) offset if gap allows a valid PAD
            if (fa & 0x04) and len(out) <= e_pos:
                gap = e_pos - len(out)
                if gap >= 24:
                    out += build_ffs_pad(gap)
            req_align = (1, 16, 128, 512, 1024, 4096, 32768, 65536)[(fa >> 3) & 7]
            rem = (len(out) + 24) % req_align
            if rem != 0:
                delta = req_align - rem
                while delta < 24:
                    delta += req_align
                out += build_ffs_pad(delta)
            out += raw

        if len(out) > fv_l:
            raise RuntimeError(f"FV@0x{fv_s:X} overflowed during alignment repack ({len(out)} > {fv_l})")
        out += b"\xFF" * (fv_l - len(out))
        buf[fv_s : fv_s + fv_l] = out
        update_fv_checksum(buf, fv_s, fv_hl)
        actions.append(f"FV@0x{fv_s:X}:repack_align(pads={bad_pads})")
    return actions


def find_stddef_longest(buf8: bytes, rs: int) -> tuple[int, int, dict[str, tuple[int, bytes]]]:
    """Return (sd_start, sd_size, {name: (data_abs_offset, data_bytes)}) in NVRAM region."""
    pos = rs + 0x60
    while pos + 10 < rs + 0x40000 and buf8[pos : pos + 4] == b"NVAR":
        sz = struct.unpack_from("<H", buf8, pos + 4)[0]
        if sz < 10:
            break
        z = buf8.find(b"\x00", pos + 11, pos + sz)
        if z > pos + 11 and buf8[pos + 11 : z] == b"StdDefaults":
            sp = z + 1
            out: dict[str, tuple[int, bytes]] = {}
            while sp + 10 < pos + sz and buf8[sp : sp + 4] == b"NVAR":
                ssz = struct.unpack_from("<H", buf8, sp + 4)[0]
                if ssz < 10 or sp + ssz > pos + sz:
                    break
                ze = buf8.find(b"\x00", sp + 11, sp + ssz)
                if ze > sp + 11:
                    nm = buf8[sp + 11 : ze].decode("ascii", "ignore")
                    d = buf8[ze + 1 : sp + ssz]
                    if nm not in out or len(d) > len(out[nm][1]):
                        out[nm] = (ze + 1, d)
                sp += ssz
            return pos, sz, out
        pos += sz
    return 0, 0, {}


def sync_nvram(buf: bytearray, bak8: bytes, is_def: bool) -> list[str]:
    """Sync active NVRAM StdDefaults and Setup/IntelSetup linked-list tail nodes."""
    actions: list[str] = []
    ffs0 = buf[0x48 + 0x17] if buf[0x28:0x2C] == b"_FVH" else 0
    ffs1 = buf[0x40048 + 0x17] if buf[0x40028:0x4002C] == b"_FVH" else 0
    active_regions = []
    if ffs0 == 0xF8:
        active_regions.append((0, 0x000000))
    if ffs1 == 0xF8:
        active_regions.append((1, 0x040000))

    for fv_idx, act_s in active_regions:
        inact_s = 0x040000 if act_s == 0x000000 else 0x000000
        # 1) If active FV has 0B diff vs bak while inactive FV StdDefaults WAS modified (e.g. D3-V4.1, D4M4)
        act_diff = sum(1 for a, b in zip(bak8[act_s : act_s + 0x40000], buf[act_s : act_s + 0x40000]) if a != b)
        b_s, b_sz, b_vars = find_stddef_longest(bak8, act_s)
        a_s, a_sz, a_vars = find_stddef_longest(bytes(buf), act_s)
        i_s, i_sz, i_vars = find_stddef_longest(bytes(buf), inact_s)

        if not is_def and act_diff == 0 and a_sz > 0 and i_sz == a_sz and buf[inact_s + 0x60 : inact_s + 0x60 + i_sz] != buf[act_s + 0x60 : act_s + 0x60 + a_sz]:
            # Copy exact modified StdDefaults bytes from inactive FV0 into active FV1 StdDefaults
            if bak8[act_s + 0x60 : act_s + 0x60 + a_sz] == bak8[inact_s + 0x60 : inact_s + 0x60 + i_sz]:
                buf[act_s + 0x60 : act_s + 0x60 + a_sz] = buf[inact_s + 0x60 : inact_s + 0x60 + i_sz]
                actions.append(f"Synced FV{fv_idx} StdDefaults from FV{1 - fv_idx}")
                _, _, a_vars = find_stddef_longest(bytes(buf), act_s)

        # 2) Reset ALL active Setup/IntelSetup tails in full to active StdDefaults
        # (prevents any dump-donor personal BIOS overrides from surviving in active NVRAM tails)
        for nm in ("Setup", "IntelSetup"):
            if nm not in a_vars:
                continue
            _, a_data = a_vars[nm]
            for _, tail, tsz in ac.nvar_tail(bytes(buf), act_s, act_s + 0x40000, nm.encode() + b"\x00"):
                attr = buf[tail + 9]
                hdr = 10 if (attr & 0x08) else (11 + len(nm) + 1)
                dlen = tsz - hdr
                if dlen != len(a_data):
                    continue
                changed_bytes = sum(1 for i in range(len(a_data)) if buf[tail + hdr + i] != a_data[i])
                if changed_bytes:
                    buf[tail + hdr : tail + tsz] = a_data
                    actions.append(f"FV{fv_idx} {nm} tail@0x{tail:05X} reset to StdDefaults ({changed_bytes}B)")
    return actions


def get_bak8(bdir: pathlib.Path) -> bytes:
    bak_raw = sorted((bdir / "bak").glob("*"))[0].read_bytes()
    return bak_raw[0x800000:] if len(bak_raw) >= 0x1000000 else bak_raw


def get_bak_16m_prefix(bdir: pathlib.Path) -> bytes | None:
    bak_raw = sorted((bdir / "bak").glob("*"))[0].read_bytes()
    return bak_raw[:0x800000] if len(bak_raw) == 0x1000000 else None


def get_intelsetup_size(bak8: bytes) -> int:
    for rs in (0x000000, 0x040000):
        _, _, vars_map = find_stddef_longest(bak8, rs)
        if "IntelSetup" in vars_map:
            sz = len(vars_map["IntelSetup"][1])
            if sz in INTEL_SETUP_PROFILES:
                return sz
    raise ValueError("Unable to determine valid IntelSetup size")


def find_target_8ms(bdir: pathlib.Path) -> list[tuple[pathlib.Path, str]]:
    """Return list of (path_8m, kind) where kind in {'classic', 'v5', 'v5_opt'}."""
    is_classic_board = bdir.name in CLASSIC_BOARDS
    targets: list[tuple[pathlib.Path, str]] = []
    for p in sorted(bdir.glob("*_8M.bin")):
        if p.name.upper().startswith("BACKUP_"):
            continue
        if "_V5_8M.bin" in p.name:
            targets.append((p, "v5_opt"))
        elif is_classic_board:
            targets.append((p, "classic"))
        else:
            targets.append((p, "v5"))
    return targets


def main() -> int:
    parser = argparse.ArgumentParser(description="Converge SnowMod-X99BIOS ROMs")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true", help="Plan and validate without modifying repo files")
    mode.add_argument("--apply", action="store_true", help="Apply converged binaries to workspace")
    args = parser.parse_args()

    bdirs = sorted(
        [d for d in ROOT.iterdir() if d.is_dir() and d.name not in ac.EXCLUDED_DIRS and list(d.glob("*_8M.bin"))],
        key=lambda p: p.name,
    )

    compiled_cache: dict[tuple[int, str], bytes] = {}
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = pathlib.Path(tmp)
        total_images = 0
        total_modified = 0

        for bdir in bdirs:
            bak8 = get_bak8(bdir)
            ifd_me = get_bak_16m_prefix(bdir)
            baks, _ = ac.extract_modules(bak8)
            intel_size = get_intelsetup_size(bak8)
            targets = find_target_8ms(bdir)

            # Determine canonical diag tag from primary build unless overridden
            prim = ac.find_primary_8m(bdir)
            pmods, _ = ac.extract_modules(prim.read_bytes())
            cur_diag = ac.analyze_a134(pmods[ac.GUID_A134]["pe"])["diag"]
            for path8, kind in targets:
                total_images += 1
                orig_8m = path8.read_bytes()
                buf = bytearray(orig_8m)
                changes: list[str] = []

                mods, _ = ac.extract_modules(bytes(buf))

                # 1. A134C001 convergence (PE + little-endian DEPEX)
                if kind in ("v5", "v5_opt"):
                    cur_a134 = mods[ac.GUID_A134]
                    cur_info = ac.analyze_a134(cur_a134["pe"])
                    if bdir.name in DIAG_OVERRIDES:
                        diag_tag = DIAG_OVERRIDES[bdir.name]
                    elif cur_info["diag"] and cur_info["diag"] != "-":
                        diag_tag = cur_info["diag"]
                    elif cur_diag and cur_diag != "-":
                        diag_tag = cur_diag
                    else:
                        clean_prefix = re.sub(r"[^A-Za-z0-9]", "", bdir.name)[:5]
                        diag_tag = f"{clean_prefix}A134Dig"
                    cur_chk_ok, _, _ = ac.pe_checksum_valid(cur_a134["pe"])
                    needs_recompile = (
                        cur_info["msr620_swap"]
                        or cur_info["gen"].startswith("v5-early")
                        or cur_info["diag"] != diag_tag
                        or not cur_chk_ok
                    )
                    # Keep Huananzhi-X99-F8D-V2.0 clean 9728B untouched
                    if bdir.name == "Huananzhi-X99-F8D-V2.0" and not cur_info["msr620_swap"] and cur_info["diag"] == "F8dv2A134Dig" and cur_chk_ok:
                        needs_recompile = False
                    needs_depex = (cur_a134.get("depex") != A134_DEPEX)
                    if needs_recompile or needs_depex:
                        new_pe = (
                            compile_a134(intel_size, diag_tag, compiled_cache, tmp_dir)
                            if needs_recompile
                            else cur_a134["pe"]
                        )
                        ui = "A134C001\x00".encode("utf-16le")
                        body = build_sections([(0x13, A134_DEPEX), (0x10, new_pe), (0x15, ui)])
                        new_ffs = build_ffs(G_A134_LE, 0x07, 0x00, body, state=0xF8)
                        replace_or_relocate_ffs(buf, G_A134_LE, new_ffs)
                        if needs_recompile:
                            changes.append(f"A134C001({intel_size:#x},{diag_tag})")
                        if needs_depex:
                            changes.append("A134_DEPEX")

                # 2. PpmInitialize convergence (all v5 / v5_opt except ORIG_PPM_BOARDS; Classic stays Orig)
                if kind in ("v5", "v5_opt") and bdir.name not in ORIG_PPM_BOARDS:
                    cur_ppm = mods[ac.GUID_PPM]
                    new_ppm_pe, ppm_changed = patch_ppm_pe(cur_ppm["pe"])
                    if ppm_changed:
                        orig_ftype, orig_attr, orig_body = 0x07, 0x00, b""
                        for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(bytes(buf)):
                            fv_sub = bytes(buf[fv_s : fv_s + fv_l])
                            for fpos, fguid, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
                                if fguid == G_PPM_LE:
                                    orig_ftype = ft
                                    orig_attr = fv_sub[fpos + 0x13]
                                    orig_body = fb
                                    break
                        new_body = rebuild_ppm_body_with_pe(orig_body, new_ppm_pe)
                        new_ffs = build_ffs(G_PPM_LE, orig_ftype, orig_attr, new_body, state=0xF8)
                        replace_or_relocate_ffs(buf, G_PPM_LE, new_ffs)
                        changes.append(f"PpmInit({len(new_ppm_pe)}B+csum)")

                # 3. $SPF container & Platform FormSet length sync (+15)
                spf_actions = fix_spf_in_rom(buf, bak8, mods, baks)
                changes.extend(spf_actions)

                # 4. NVRAM active region & tail-node convergence
                is_def = "_DEF_" in path8.name
                nv_actions = sync_nvram(buf, bak8, is_def=is_def)
                changes.extend(nv_actions)

                # 5. Normalize all FV PAD GUIDs (FF..FF) and FFS alignment (17088572 16B)
                fv_actions = normalize_fvs_pads_and_alignment(buf)
                changes.extend(fv_actions)

                # Validate post-converged 8M in-memory BEFORE touching disk
                post_bytes = bytes(buf)
                assert len(post_bytes) == 0x800000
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
                if kind in ("v5", "v5_opt"):
                    a_chk, _, _ = ac.pe_checksum_valid(p_mods[ac.GUID_A134]["pe"])
                    if not a_chk:
                        raise AssertionError(f"A134 PE checksum invalid after patch on {path8}")
                    if p_mods[ac.GUID_A134].get("depex") != A134_DEPEX:
                        raise AssertionError(f"A134 DEPEX invalid after patch on {path8}")
                    pa = ac.analyze_a134(p_mods[ac.GUID_A134]["pe"])
                    if pa["msr620_swap"]:
                        raise AssertionError(f"Post msr620_swap=True on {path8}")
                    if bdir.name not in ORIG_PPM_BOARDS:
                        p_chk, _, _ = ac.pe_checksum_valid(p_mods[ac.GUID_PPM]["pe"])
                        if not p_chk:
                            raise AssertionError(f"PPM PE checksum invalid after patch on {path8}")
                        pp = ac.analyze_ppm(baks[ac.GUID_PPM]["pe"], p_mods[ac.GUID_PPM]["pe"])
                        if not pp["patched"]:
                            raise AssertionError(f"Post PpmInitialize not patched on {path8}")

                if post_bytes != orig_8m:
                    total_modified += 1
                    print(f"[{'DRY' if args.dry_run else 'WRITE'}] {bdir.name}/{path8.name}: {', '.join(changes)}")
                    if args.apply:
                        path8.write_bytes(post_bytes)
                        rom_path = path8.with_name(path8.name.replace("_8M.bin", ".ROM"))
                        if rom_path.exists():
                            if ifd_me is None:
                                orig_rom = rom_path.read_bytes()
                                ifd_me_use = orig_rom[:0x800000]
                            else:
                                ifd_me_use = ifd_me
                            rom_path.write_bytes(ifd_me_use + post_bytes)

            # Sync src/A134C001.efi on boards whose primary A134C001 is tracked in src/
            if args.apply and bdir.name in ("Angxun-X99-DD41-V1.0", "Jingsha-X99-8D3"):
                src_efi = bdir / "src" / "A134C001.efi"
                if src_efi.exists():
                    p_mods, _ = ac.extract_modules(ac.find_primary_8m(bdir).read_bytes())
                    new_pe = p_mods[ac.GUID_A134]["pe"]
                    if src_efi.read_bytes() != new_pe:
                        src_efi.write_bytes(new_pe)
                        print(f"[WRITE] {bdir.name}/src/A134C001.efi synced")

        print(f"\nSummary: {total_images} images checked, {total_modified} images {'would be modified' if args.dry_run else 'updated'}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
