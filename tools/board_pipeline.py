#!/usr/bin/env python3
"""
SnowMod-X99BIOS unified manifest-driven build, relocation, sync, verify & script pipeline.

Commands:
    python tools/board_pipeline.py sync-manifest
    python tools/board_pipeline.py verify-all
    python tools/board_pipeline.py build-drivers --board <BoardDir> [--out-dir <Dir>]
    python tools/board_pipeline.py gen-flash-scripts [--board <BoardDir>] [--dry-run]
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import uuid

import audit_convergence as ac
import audit_dxe_driver as ad
import converge_roms as cr
import x99_bios_localize as xbl
import x99_rom_inspect as xri

ROOT = pathlib.Path(__file__).resolve().parent.parent
COMMON_DIR = ROOT / "common"
COMMON_SRC = COMMON_DIR / "src"
MANIFEST_PATH = COMMON_DIR / "boards.json"

SHARED_FID_GROUPS: dict[str, list[str]] = {
    "G3X99916": [
        "Huananzhi-X99-F8-V5.0",
        "Huananzhi-X99-T8-V2.0",
        "Huananzhi-X99-TF-V3.0-ReBAR-Native",
    ],
    "HN368001": [
        "Huananzhi-X99-T8-V6.0",
        "Huananzhi-X99-TF-V6.0",
    ],
    "X9MP2009": [
        "Jingyue-X99M-PLUS-D3-V4.1",
        "Jingyue-X99M-PLUS-D4-V4.1",
    ],
}

# Curated safety cross-check rules per board (merged into common/boards.json)
CURATED_BOARD_META: dict[str, dict] = {
    "Huananzhi-X99-TF-V3.0-ReBAR-Native": {
        "expected_memory": "ANY",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-TF|TF-V3R",
        "danger_product_regex": r"X99-F8|X99-T8",
        "danger_version_regex": r"V6\.?0|TF-?V60|HN368001",
        "danger_bios_date": "2026-04-17",
        "pcb_check_note": "请务必肉眼核对主板 PCB 丝印为 X99-TF V1.0 / V2.0 / V3.0！严禁刷入 X99-TF V6.0，也勿刷入共 $FID(G3X99916) 的 X99-F8 / X99-T8！",
    },
    "Huananzhi-X99-TF-V6.0": {
        "expected_memory": "ANY",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-TF|TF-V60",
        "danger_product_regex": r"X99-F8|X99-T8",
        "danger_version_regex": r"V[123]\.?0|TF-?V3R|TFV30|G3X99916",
        "danger_bios_date": "",
        "pcb_check_note": "请务必肉眼核对主板 PCB 丝印为 X99-TF V6.0！严禁刷入 X99-TF V1/V2/V3 批次，也勿刷入共 $FID(HN368001) 的 X99-T8 V6.0！",
    },
    "Huananzhi-X99-F8-V5.0": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-F8",
        "danger_product_regex": r"X99-TF|X99-T8",
        "danger_version_regex": r"V6\.?0",
        "danger_bios_date": "",
        "pcb_check_note": "G3X99916 为 X99-F8 V5.0 / X99-T8 V2.0 / X99-TF V3.0 共用 $FID，请确认主板为 X99-F8 V5.0 (DDR4)！",
    },
    "Huananzhi-X99-T8-V2.0": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-T8",
        "danger_product_regex": r"X99-TF|X99-F8",
        "danger_version_regex": r"V6\.?0|T8-?V60|HN368001",
        "danger_bios_date": "2026-04-17",
        "pcb_check_note": "G3X99916 为 X99-T8 V2.0 / X99-F8 V5.0 / X99-TF V3.0 共用 $FID；本板仅限 DDR3 初版 X99-T8 V2.0，严禁刷入 V6.0！",
    },
    "Huananzhi-X99-T8-V6.0": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99-T8",
        "danger_product_regex": r"X99-TF|X99-F8",
        "danger_version_regex": r"V2\.?0|T8V20|G3X99916",
        "danger_bios_date": "2022-10-29",
        "pcb_check_note": "HN368001 为 X99-T8 V6.0 / X99-TF V6.0 共用 $FID；本板仅限 X99-T8 V6.0 (DDR3)，严禁与 X99-T8 V2.0 或 X99-TF 混刷！",
    },
    "Jingyue-X99M-PLUS-D3-V4.1": {
        "expected_memory": "DDR3",
        "expected_sockets": 1,
        "expected_product_regex": r"X99M-PLUS D3|X99MD3",
        "danger_product_regex": r"X99M-PLUS D4|X99MD4|^X99M$",
        "danger_version_regex": r"MD4|V5\.",
        "danger_bios_date": "",
        "pcb_check_note": "X9MP2009 为精粤 X99M-PLUS D3 V4.1 与 D4 V4.1 共用 $FID！本固件仅限 DDR3 内存插槽的 D3 V4.1/V4.2，切勿刷入 D4 版！",
    },
    "Jingyue-X99M-PLUS-D4-V4.1": {
        "expected_memory": "DDR4",
        "expected_sockets": 1,
        "expected_product_regex": r"X99M|MD4V41",
        "danger_product_regex": r"X99M-PLUS D3|X99MD3",
        "danger_version_regex": r"D3|V5\.",
        "danger_bios_date": "",
        "pcb_check_note": "X9MP2009 为精粤 X99M-PLUS D4 V4.1 与 D3 V4.1 共用 $FID！本固件仅限 DDR4 内存插槽的 D4 V4.1，切勿刷入 D3 版！",
    },
}

STRICT_MEMORY_BOARDS: dict[str, str] = {
    "Aigo-X99-D3MAX": "DDR3",
    "Angxun-X99-2D3-V1.02": "DDR3",
    "Angxun-X99-DD31-V1.1": "DDR3",
    "Angxun-X99-DD41-V1.0": "DDR4",
    "Angxun-X99-P3": "DDR4",
    "Angxun-X99-P8D3": "DDR3",
    "Angxun-X99-XD3": "DDR3",
    "Angxun-X99M-DM3-V3.2": "DDR3",
    "Huananzhi-X99-AD3": "DDR3",
    "Huananzhi-X99-AD3-V3.0": "DDR3",
    "Huananzhi-X99-BD3": "DDR3",
    "Huananzhi-X99-CD4-GAMING": "DDR4",
    "Huananzhi-X99-F8-V5.0": "DDR4",
    "Huananzhi-X99-F8D-V2.0": "DDR4",
    "Huananzhi-X99-QD4": "DDR4",
    "Huananzhi-X99-T8-V2.0": "DDR3",
    "Huananzhi-X99-T8-V6.0": "DDR3",
    "Jingsha-X99-8D3": "DDR3",
    "Jingsha-X99-V1.0": "DDR3",
    "Jingyue-X99-8D3-2.5G": "DDR3",
    "Jingyue-X99M-GAMING-D3-ARGB": "DDR3",
    "Jingyue-X99M-H-D3": "DDR3",
    "Jingyue-X99M-PLUS-D3-V4.0": "DDR3",
    "Jingyue-X99M-PLUS-D3-V4.1": "DDR3",
    "Jingyue-X99M-PLUS-D4-V4.1": "DDR4",
    "Jingyue-X99M-PLUS-D4-V5.X": "DDR4",
    "Juxieshi-F-X9D-D4": "DDR4",
    "Juxieshi-X99-K9": "DDR4",
    "Kingbox-X99-Ultra-D3": "DDR3",
    "Kingbox-X99-Ultra-D4": "DDR4",
    "Koenao-X99-D3M4": "DDR3",
    "Koenao-X99-EV3-V2.0": "DDR4",
    "Koenao-X99D4M4": "DDR4",
    "Koenao-ZX-X99D3-V2.0": "DDR3",
    "Koenao-ZX-X99D3-V2.0-X99D3201": "DDR3",
    "Soyo-X99E-D3": "DDR3",
}

DUAL_SOCKET_BOARDS = {
    "Angxun-X99-DD31-V1.1",
    "Angxun-X99-DD41-V1.0",
    "Huananzhi-X99-F8D-V2.0",
    "Jingsha-X99-8D3",
    "Jingyue-X99-8D3-2.5G",
}

# Boards where base product regex shouldn't warn on generic OEM/rebadged SMBIOS
OEM_GENERIC_PRODUCT_OK = {
    "Angxun-X99-2D3-V1.02",
    "Angxun-X99-A3-V1.2",
    "Angxun-X99-DD31-V1.1",
    "Angxun-X99-DD41-V1.0",
    "Angxun-X99-P3",
    "Angxun-X99-P8D3",
    "Angxun-X99-XD3",
    "Angxun-X99M-DM3-V3.2",
    "Jingsha-X99-8D3",
    "Jingsha-X99-V1.0",
    "Jingyue-X99M-GAMING-D3-ARGB",
    "Jingyue-X99M-H-D3",
    "Jingyue-X99M-PLUS-D4-V5.X",
    "Koenao-X99-D3M4",
    "Koenao-X99-EV3",
    "Koenao-X99-EV3-V1.23",
    "Koenao-X99-EV3-V2.0",
    "Koenao-X99D4M4",
    "Koenao-ZX-X99D3-V2.0",
    "Koenao-ZX-X99D3-V2.0-X99D3201",
}


def _extract_brand_fields(brand_pe: bytes) -> dict:
    strs = [s.decode("ascii", "ignore") for s in re.findall(rb"[A-Za-z0-9][A-Za-z0-9 \-_/\.\(\)\|:\+]{3,120}", brand_pe)]
    vendor = next((s for s in strs if "SnowMod-X99BIOS (" in s), "SnowMod-X99BIOS (AMI)")
    oem = next((s for s in strs if "SnowMod-X99BIOS | Build:" in s), "")
    tag = ""
    if oem:
        m = re.search(r"Build:\s*([^\s|]+)", oem)
        if m:
            tag = m.group(1)
    if not tag:
        tag = next((s for s in strs if s.startswith("SnowMod-") and " (" not in s and " |" not in s), "")
    sys_prod = next((s for s in strs if "(SnowMod-X99BIOS)" in s), "")
    bios_date = next((s for s in strs if re.fullmatch(r"\d{2}/\d{2}/\d{4}", s)), "")
    bb_ver = next((s for s in strs if " / " in s and "Build:" not in s), "")
    return {
        "brand_vendor": vendor,
        "brand_tag": tag,
        "brand_bios_date": bios_date,
        "brand_sys_product": sys_prod,
        "brand_bb_version": bb_ver,
        "brand_oem_string": oem,
    }


def _detect_rebar_info(mods: dict, baks: dict, extra_bins: list[str]) -> dict:
    has_rebar_dxe = any("rebar" in (m.get("ui") or "").lower() for m in mods.values())
    pcibus_same = mods.get(ac.GUID_PCIBUS, {}).get("pe") == baks.get(ac.GUID_PCIBUS, {}).get("pe")
    has_native_variant = any("_NATIVE_" in x for x in extra_bins)
    if has_rebar_dxe and has_native_variant:
        strategy = "hybrid_rebar_dxe_and_native"
    elif has_rebar_dxe:
        strategy = "rebar_dxe"
    elif pcibus_same:
        strategy = "native_stock_pcibus"
    else:
        strategy = "native_transplanted_pcibus"
    return {
        "strategy": strategy,
        "has_rebar_dxe": has_rebar_dxe,
        "pcibus_modified": not pcibus_same,
    }


def build_board_entry(bdir: pathlib.Path) -> dict:
    bak_f = sorted((bdir / "bak").glob("*"))[0]
    bak_raw = bak_f.read_bytes()
    bak8 = bak_raw[0x800000:] if len(bak_raw) >= 0x1000000 else bak_raw
    p8m = ac.find_primary_8m(bdir)
    mod8 = p8m.read_bytes()

    fid = xri.extract_fid(bak8)
    intel_sz = cr.get_intelsetup_size(bak8)
    intel_profile = cr.INTEL_SETUP_PROFILES[intel_sz]

    ffs0 = mod8[0x48 + 0x17] if mod8[0x28:0x2C] == b"_FVH" else 0
    rs = 0x000000 if ffs0 == 0xF8 else 0x040000
    bak_std = xri.extract_stddef_vars(bak8, rs)
    mod_std = xri.extract_stddef_vars(mod8, rs)
    bs_setup = bak_std.get("Setup", b"")
    ms_setup = mod_std.get("Setup", b"")
    setup_deltas = [
        {"offset": f"0x{i:X}", "stock": bs_setup[i], "sweetspot": ms_setup[i]}
        for i in range(min(len(bs_setup), len(ms_setup)))
        if bs_setup[i] != ms_setup[i]
    ]

    mods, _ = ac.extract_modules(mod8)
    baks, _ = ac.extract_modules(bak8)

    a134_info = ac.analyze_a134(mods[ac.GUID_A134]["pe"])
    ppm_info = ac.analyze_ppm(baks[ac.GUID_PPM]["pe"], mods[ac.GUID_PPM]["pe"])
    mp_mod = mods.get(ac.GUID_MPALL)
    mp_ui = mp_mod["ui"] if mp_mod else None
    mp_prefix = mp_ui.replace("MpAll", "") if mp_ui and mp_ui.endswith("MpAll") else None

    brand_pe = mods.get(ac.GUID_BRAND, {}).get("pe") or b""
    brand_fields = _extract_brand_fields(brand_pe)

    bak_fit = xri.parse_fit_entries(bak8)
    mod_fit = xri.parse_fit_entries(mod8)
    bak_uc = [f"{u['cpuid']}:{u['rev']}" for u in bak_fit["ucodes"]]
    mod_uc = [f"{u['cpuid']}:{u['rev']}" for u in mod_fit["ucodes"]]

    bins_8m = sorted(p.name for p in bdir.glob("*_8M.bin"))
    roms = sorted(p.name for p in bdir.glob("*.ROM"))
    bat_bios = sorted(bdir.glob("FLASH_WINDOWS_*_BIOS_ONLY.bat"))[0]
    bat_prefix = bat_bios.name.replace("FLASH_WINDOWS_", "").replace("_BIOS_ONLY.bat", "")

    spec = xri.inspect_special_ffs(bak8)
    static_smbios = spec.get("DAF4BF89", {}).get("strings", [])[:15]

    curated = CURATED_BOARD_META.get(bdir.name, {})
    shared_siblings = [x for x in SHARED_FID_GROUPS.get(fid, []) if x != bdir.name]

    # Auto-derive expected_product_regex if not curated
    exp_prod_rx = curated.get("expected_product_regex")
    if not exp_prod_rx:
        if bdir.name in OEM_GENERIC_PRODUCT_OK:
            exp_prod_rx = ""
        else:
            # Build safe product token from directory name
            parts = [p for p in bdir.name.split("-") if p.startswith("X99") or len(p) >= 3]
            exp_prod_rx = re.escape(parts[1]) if len(parts) >= 2 else ""

    exp_mem = curated.get("expected_memory", STRICT_MEMORY_BOARDS.get(bdir.name, "ANY"))
    exp_sockets = curated.get("expected_sockets", 2 if bdir.name in DUAL_SOCKET_BOARDS else 1)
    if bdir.name == "Jingsha-X99-V1.0":
        exp_sockets = 1

    readme = (bdir / "README.md").read_text(encoding="utf-8")
    status = "verified" if "✅ 已实机验证" in readme else ("community" if "✅" in readme else "untested")

    return {
        "board": bdir.name,
        "status": status,
        "fid": fid,
        "bak_file": f"bak/{bak_f.name}",
        "bak_size": len(bak_raw),
        "images": {
            "primary_8m": p8m.name,
            "def_8m": p8m.name.replace("_8M.bin", "_DEF_8M.bin") if (bdir / p8m.name.replace("_8M.bin", "_DEF_8M.bin")).exists() else None,
            "all_8m": bins_8m,
            "all_rom": roms,
        },
        "flash_script_prefix": bat_prefix,
        "sockets": exp_sockets,
        "a134": {
            "primary_gen": "Classic" if bdir.name in cr.CLASSIC_BOARDS else "v5-C",
            "diag_tag": None if a134_info["diag"] == "-" else a134_info["diag"],
            "has_opt_v5": any("_V5_8M.bin" in x for x in bins_8m),
            "intel_setup_size": f"0x{intel_sz:04X}",
            "intel_setup_offsets": {k: f"0x{v:04X}" for k, v in intel_profile.items()},
        },
        "mp_all": {
            "enabled": mp_ui is not None,
            "module_name": mp_ui,
            "var_prefix": mp_prefix,
            "has_sa_csr": bool(mp_ui and bdir.name not in cr.CLASSIC_BOARDS),
        } if mp_ui else {"enabled": False},
        "ppm": {
            "strategy": "patched_3site" if ppm_info["patched"] else "stock",
            "sig": ppm_info["sig"],
        },
        "setup": {
            "setup_size": f"0x{len(bs_setup):X}",
            "sweetspot_deltas": setup_deltas,
        },
        "rebar": _detect_rebar_info(mods, baks, bins_8m),
        "microcode": {
            "strategy": "remove_0x306F2_keep_v4_mpdt",
            "removed": [u for u in bak_uc if u not in mod_uc],
            "kept": mod_uc,
            "has_mpdt": mod_fit["has_mpdt"],
        },
        "brand": brand_fields,
        "flash_precheck": {
            "fid": fid,
            "shared_fid_siblings": shared_siblings,
            "expected_memory": exp_mem,
            "expected_sockets": exp_sockets,
            "expected_product_regex": exp_prod_rx,
            "danger_product_regex": curated.get("danger_product_regex", ""),
            "danger_version_regex": curated.get("danger_version_regex", ""),
            "danger_bios_date": curated.get("danger_bios_date", ""),
            "pcb_check_note": curated.get("pcb_check_note", ""),
            "static_smbios_sample": static_smbios,
        },
    }


def load_manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def cmd_sync_manifest(_args: argparse.Namespace) -> int:
    bdirs = sorted(
        [d for d in ROOT.iterdir() if d.is_dir() and d.name not in ac.EXCLUDED_DIRS and list(d.glob("*_8M.bin"))],
        key=lambda p: p.name,
    )
    entries = [build_board_entry(b) for b in bdirs]
    payload = {
        "schema_version": 1,
        "board_count": len(entries),
        "shared_fid_groups": SHARED_FID_GROUPS,
        "intel_setup_profiles": {
            f"0x{sz:04X}": {k: f"0x{v:04X}" for k, v in prof.items()}
            for sz, prof in cr.INTEL_SETUP_PROFILES.items()
        },
        "boards": entries,
    }
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote manifest with {len(entries)} boards -> {MANIFEST_PATH}")
    return 0


def compile_from_common(board_entry: dict, out_dir: pathlib.Path) -> list[pathlib.Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    ml64 = cr.find_msvc_tool("ml64.exe")
    cl = cr.find_msvc_tool("cl.exe")
    link = cr.find_msvc_tool("link.exe")

    chk_obj = out_dir / "chkstk.obj"
    proc = subprocess.run(
        [ml64, "/nologo", "/c", f"/Fo{chk_obj}", str(COMMON_SRC / "chkstk.asm")],
        cwd=out_dir, capture_output=True, text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"ml64 failed:\n{proc.stdout}\n{proc.stderr}")

    built: list[pathlib.Path] = []
    offsets = board_entry["a134"]["intel_setup_offsets"]

    def _compile_link(src_c: pathlib.Path, out_name: str, defs: list[str]) -> pathlib.Path:
        obj = out_dir / f"{out_name}.obj"
        efi = out_dir / f"{out_name}.efi"
        cmd_cl = [cl, "/nologo", "/c", "/O1", "/Gs999999", "/kernel", "/Zl", "/GS-", "/D_AMD64_"] + defs + [
            f"/Fo{obj}", str(src_c)
        ]
        p1 = subprocess.run(cmd_cl, cwd=out_dir, capture_output=True, text=True)
        if p1.returncode != 0:
            raise RuntimeError(f"cl failed for {out_name}:\n{p1.stdout}\n{p1.stderr}")
        cmd_lk = [
            link, "/nologo", "/SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0",
            "/ENTRY:EfiDriverEntry", "/NODEFAULTLIB", "/OPT:REF", "/OPT:ICF",
            "/BASE:0x10000", "/FIXED:NO", "/RELEASE",
            str(obj), str(chk_obj), f"/OUT:{efi}",
        ]
        p2 = subprocess.run(cmd_lk, cwd=out_dir, capture_output=True, text=True)
        if p2.returncode != 0:
            raise RuntimeError(f"link failed for {out_name}:\n{p2.stdout}\n{p2.stderr}")
        pe = cr.recompute_pe_checksum(efi.read_bytes())
        efi.write_bytes(pe)
        pe_audit = ad.audit_pe_bytes(pe)
        if not pe_audit["passed"]:
            raise AssertionError(f"PE audit failed for {out_name}: {pe_audit['issues']}")
        return efi

    # 1. A134C001 v5-C (when primary_gen == v5-C or has_opt_v5)
    a134_cfg = board_entry["a134"]
    if a134_cfg["primary_gen"] == "v5-C" or a134_cfg["has_opt_v5"]:
        diag_tag = a134_cfg["diag_tag"] or f"{re.sub(r'[^A-Za-z0-9]', '', board_entry['board'])[:5]}A134Dig"
        defs = [f"/D{k}={v}U" for k, v in offsets.items()] + [f'/DDIAG_VAR_NAME="{diag_tag}"']
        built.append(_compile_link(COMMON_SRC / "A134C001.c", "A134C001", defs))

    # 2. SnowModBrandDxe
    br = board_entry["brand"]
    if br.get("brand_tag"):
        bdefs = [
            f'/DBRAND_VENDOR="{br["brand_vendor"]}"',
            f'/DBRAND_TAG="{br["brand_tag"]}"',
            f'/DBRAND_BIOS_DATE="{br["brand_bios_date"] or "12/11/2026"}"',
            f'/DBRAND_SYS_PRODUCT="{br["brand_sys_product"]}"',
            f'/DBRAND_BB_VERSION="{br["brand_bb_version"]}"',
        ]
        if br.get("brand_oem_string"):
            bdefs.append(f'/DBRAND_OEM_STRING="{br["brand_oem_string"]}"')
        built.append(_compile_link(COMMON_SRC / "SnowModBrandDxe.c", "SnowModBrandDxe", bdefs))

    # 3. X99MpAll (if board uses MpAll)
    mp_cfg = board_entry["mp_all"]
    if mp_cfg.get("enabled"):
        mdefs = [f"/D{k}={v}U" for k, v in offsets.items() if k in (
            "INTEL_SETUP_SIZE", "OFF_OC_FEATURE", "OFF_CORE_VOLT_MV", "OFF_CORE_VOLT_NEG",
            "OFF_CLR_VOLT_MV", "OFF_CLR_VOLT_NEG", "OFF_SA_VOLT_MV", "OFF_SA_VOLT_NEG",
        )]
        mdefs.append(f'/DMP_VAR_PREFIX="{mp_cfg["var_prefix"]}"')
        mdefs.append(f'/DMP_ENABLE_SA_CSR={1 if mp_cfg.get("has_sa_csr", True) else 0}')
        built.append(_compile_link(COMMON_SRC / "X99MpAll.c", mp_cfg["module_name"], mdefs))

    return built


def cmd_build_drivers(args: argparse.Namespace) -> int:
    manifest = load_manifest()
    entry = next((b for b in manifest["boards"] if b["board"] == args.board), None)
    if entry is None:
        raise SystemExit(f"Board not found in manifest: {args.board}")
    if args.out_dir:
        out_dir = args.out_dir
        built = compile_from_common(entry, out_dir)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            built = compile_from_common(entry, pathlib.Path(tmp))
            for p in built:
                print(f"[BUILT+PASS] {args.board}: {p.name} ({p.stat().st_size}B)")
            return 0
    for p in built:
        print(f"[BUILT+PASS] {args.board}: {p} ({p.stat().st_size}B)")
    return 0


def _apply_pack_and_sync(entry: dict, apply_changes: bool) -> int:
    """Manifest-driven compile -> FFS pack/relocate -> Ppm patch -> NVRAM sync -> verify."""
    bdir = ROOT / entry["board"]
    bak_path = bdir / entry["bak_file"]
    bak_raw = bak_path.read_bytes()
    bak8 = bak_raw[0x800000:] if len(bak_raw) >= 0x1000000 else bak_raw
    ifd_me = bak_raw[:0x800000] if len(bak_raw) == 0x1000000 else None

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = pathlib.Path(tmp)
        built = {p.stem: p.read_bytes() for p in compile_from_common(entry, tmp_dir)}

        for img_name in entry["images"]["all_8m"]:
            path8 = bdir / img_name
            orig_8m = path8.read_bytes()
            buf = bytearray(orig_8m)
            changes: list[str] = []

            is_classic = entry["a134"]["primary_gen"] == "Classic" and "_V5_" not in img_name
            if not is_classic and "A134C001" in built:
                mods, errs = ac.extract_modules(bytes(buf))
                if errs:
                    raise RuntimeError(f"Pre-existing error in {path8}: {errs}")
                cur_pe = mods[ac.GUID_A134]["pe"]
                if cur_pe != built["A134C001"]:
                    ui = "A134C001\x00".encode("utf-16le")
                    body = cr.build_sections([(0x13, cr.A134_DEPEX), (0x10, built["A134C001"]), (0x15, ui)])
                    new_ffs = cr.build_ffs(cr.G_A134_LE, 0x07, 0x00, body, state=0xF8)
                    cr.replace_or_relocate_ffs(buf, cr.G_A134_LE, new_ffs)
                    changes.append(f"A134C001({len(built['A134C001'])}B)")

                new_ppm_pe, ppm_changed = cr.patch_ppm_pe(mods[ac.GUID_PPM]["pe"])
                if ppm_changed:
                    orig_ftype, orig_attr, orig_body = 0x07, 0x00, b""
                    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(bytes(buf)):
                        fv_sub = bytes(buf[fv_s : fv_s + fv_l])
                        for fpos, fguid, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
                            if fguid == cr.G_PPM_LE:
                                orig_ftype = ft
                                orig_attr = fv_sub[fpos + 0x13]
                                orig_body = fb
                                break
                    new_body = cr.rebuild_ppm_body_with_pe(orig_body, new_ppm_pe)
                    new_ffs = cr.build_ffs(cr.G_PPM_LE, orig_ftype, orig_attr, new_body, state=0xF8)
                    cr.replace_or_relocate_ffs(buf, cr.G_PPM_LE, new_ffs)
                    changes.append(f"PpmInit({len(new_ppm_pe)}B)")

            nv_actions = cr.sync_nvram(buf, bak8, is_def=("_DEF_" in img_name))
            changes.extend(nv_actions)

            post_bytes = bytes(buf)
            fit_ok, fit_msg = ac.check_fit_and_ucode(post_bytes)
            if not fit_ok:
                raise AssertionError(f"FIT check failed on {path8}: {fit_msg}")
            dxe_items = ad.audit_rom_ffs(post_bytes)
            dxe_bad = [it for it in dxe_items if not it["passed"]]
            if dxe_bad:
                raise AssertionError(f"DXE audit failed on {path8}: {dxe_bad}")
            loc_res = xbl.verify_localization(post_bytes)
            if not loc_res["passed"]:
                raise AssertionError(f"Localization check failed on {path8}: {loc_res['issues']}")

            if post_bytes != orig_8m:
                print(f"[{'WRITE' if apply_changes else 'DRY'}] {entry['board']}/{img_name}: {', '.join(changes)}")
                if apply_changes:
                    path8.write_bytes(post_bytes)
                    rom_path = path8.with_name(img_name.replace("_8M.bin", ".ROM"))
                    if rom_path.exists():
                        use_prefix = ifd_me if ifd_me is not None else rom_path.read_bytes()[:0x800000]
                        rom_path.write_bytes(use_prefix + post_bytes)
            else:
                print(f"[CLEAN] {entry['board']}/{img_name}: converged (no diff)")
    return 0


def cmd_pack_and_sync(args: argparse.Namespace) -> int:
    manifest = load_manifest()
    entry = next((b for b in manifest["boards"] if b["board"] == args.board), None)
    if entry is None:
        raise SystemExit(f"Board not found in manifest: {args.board}")
    return _apply_pack_and_sync(entry, apply_changes=args.apply)


def cmd_verify_all(_args: argparse.Namespace) -> int:
    manifest = load_manifest()
    failures = 0
    for entry in manifest["boards"]:
        bdir = ROOT / entry["board"]
        bak_path = bdir / entry["bak_file"]
        p8m = bdir / entry["images"]["primary_8m"]
        rom_p = bdir / p8m.name.replace("_8M.bin", ".ROM")
        target = rom_p if rom_p.exists() else p8m

        r_ver = xri.verify_image(target, bak_path)
        dxe_items = ad.audit_rom_ffs(p8m.read_bytes())
        dxe_bad = [it for it in dxe_items if not it["passed"]]
        loc_res = xbl.verify_localization(p8m.read_bytes())

        errs = list(r_ver["errors"])
        for it in dxe_bad:
            errs.append(f"DXE {it['label']}: {it['issues']}")
        if not loc_res["passed"]:
            errs.extend(f"Localize: {x}" for x in loc_res["issues"])

        # Verify no outer 0x13 (DXE_DEPEX) section present in bak was dropped
        bak_bytes = bak_path.read_bytes()
        bak8 = bak_bytes[0x800000:] if len(bak_bytes) == 0x1000000 else bak_bytes
        cur8 = p8m.read_bytes()
        bak_depex: dict[bytes, bytes] = {}
        for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(bak8):
            fv_sub = bak8[fv_s : fv_s + fv_l]
            for _, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
                if ft != 0xF0:
                    for st, sd in cr.parse_outer_sections(fb):
                        if st == 0x13:
                            bak_depex[fg] = sd
                            break
        for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(cur8):
            fv_sub = cur8[fv_s : fv_s + fv_l]
            for _, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
                if ft != 0xF0 and fg in bak_depex:
                    cur_depex = next((sd for st, sd in cr.parse_outer_sections(fb) if st == 0x13), None)
                    if cur_depex != bak_depex[fg]:
                        errs.append(f"Missing/mismatched outer DXE_DEPEX on {uuid.UUID(bytes_le=fg)}")

        if entry["fid"] != r_ver["fid"]:
            errs.append(f"Manifest FID mismatch: {entry['fid']} != {r_ver['fid']}")

        if errs:
            failures += 1
            print(f"[FAIL] {entry['board']}: {errs}")
        else:
            print(
                f"[PASS] {entry['board']:35} | $FID={entry['fid']:9} | "
                f"DXE={len(dxe_items)} | Glyphs={loc_res['total_glyphs']}(miss=0)"
            )
    print(f"\nVerified {len(manifest['boards'])} boards: {failures} failed.")
    return 1 if failures else 0


# ---- Windows BIOS_ONLY Flash Script Generator ----

PRECHECK_BLOCK_START = "# ---------- Read-Only Environment & Hardware Pre-Check ----------"
VARIANT_SEL_ANCHOR = "# ---------- Variant Selection ----------"
HW_PRECHECK_ANCHOR = "# ---------- Hardware Pre-Check ----------"
COMPAT_NOTICE_ANCHOR = "# ---------- Compatibility & Safety Notices ----------"
CONFIRM_ANCHOR = "# ---------- Confirmation ----------"
BACKUP_ANCHOR = "# ---------- [1/3] Backup ----------"


def _ps_quote(s: str) -> str:
    return "'" + s.replace("'", "''") + "'"


def build_precheck_ps_block(entry: dict) -> str:
    pc = entry["flash_precheck"]
    sibs = ", ".join(_ps_quote(x) for x in pc["shared_fid_siblings"])
    return "\n".join([
        PRECHECK_BLOCK_START,
        "$BoardPrecheck = @{",
        f"    Board                = {_ps_quote(entry['board'])}",
        f"    Fid                  = {_ps_quote(pc['fid'])}",
        f"    SharedFidSiblings    = @({sibs})",
        f"    ExpectedMemory       = {_ps_quote(pc['expected_memory'])}",
        f"    ExpectedSockets      = {pc['expected_sockets']}",
        f"    ExpectedProductRegex = {_ps_quote(pc['expected_product_regex'])}",
        f"    DangerProductRegex   = {_ps_quote(pc['danger_product_regex'])}",
        f"    DangerVersionRegex   = {_ps_quote(pc['danger_version_regex'])}",
        f"    DangerBiosDate       = {_ps_quote(pc['danger_bios_date'])}",
        f"    PcbCheckNote         = {_ps_quote(pc['pcb_check_note'])}",
        "}",
        "",
        "Write-Host '[只读环境体检与智能推荐 / Read-Only Environment Pre-Check]' -ForegroundColor Cyan",
        "$BootMode = 'Unknown'",
        "try {",
        "    $peType = (Get-ItemProperty -Path 'HKLM:\\SYSTEM\\CurrentControlSet\\Control' -Name 'PEFirmwareType' -ErrorAction SilentlyContinue).PEFirmwareType",
        "    if ($peType -eq 2) { $BootMode = 'UEFI' }",
        "    elseif ($peType -eq 1) { $BootMode = 'Legacy' }",
        "} catch {}",
        "if ($BootMode -eq 'Unknown') {",
        "    try {",
        "        $bcd = (& bcdedit /enum '{current}' 2>$null) -join \"`n\"",
        "        if ($bcd -match 'winload\\.efi') { $BootMode = 'UEFI' }",
        "        elseif ($bcd -match 'winload\\.exe') { $BootMode = 'Legacy' }",
        "    } catch {}",
        "}",
        "",
        "$DiskStyle = 'Unknown'",
        "$DiskInfoStr = 'Unknown'",
        "try {",
        "    $sysDrive = $env:SystemDrive.TrimEnd(':')",
        "    $part = Get-Partition -DriveLetter $sysDrive -ErrorAction Stop",
        "    $disk = Get-Disk -Number $part.DiskNumber -ErrorAction Stop",
        "    $DiskStyle = [string]$disk.PartitionStyle",
        "    $DiskInfoStr = \"Disk #$($disk.Number) ($DiskStyle) - $($disk.Model)\"",
        "} catch {",
        "    try {",
        "        $ld = Get-CimInstance -Query \"ASSOCIATORS OF {Win32_LogicalDisk.DeviceID='$($env:SystemDrive)'} WHERE AssocClass=Win32_LogicalDiskToPartition\" -ErrorAction Stop | Select-Object -First 1",
        "        if ($ld) {",
        "            if ($ld.Type -match 'GPT') { $DiskStyle = 'GPT' } else { $DiskStyle = 'MBR' }",
        "            $DiskInfoStr = \"Disk #$($ld.DiskIndex) ($DiskStyle)\"",
        "        }",
        "    } catch {}",
        "}",
        "$IsUefiGpt = ($BootMode -eq 'UEFI' -and $DiskStyle -eq 'GPT')",
        "$IsLegacyOrMbr = ($BootMode -eq 'Legacy' -or $DiskStyle -eq 'MBR')",
        "",
        "$BbManuf = ''; $BbProd = ''; $BbVer = ''; $BiosVer = ''; $BiosDate = ''",
        "try {",
        "    $b = Get-CimInstance Win32_BaseBoard -ErrorAction Stop",
        "    $s = Get-CimInstance Win32_BIOS -ErrorAction Stop",
        "    $BbManuf = [string]$b.Manufacturer; $BbProd = [string]$b.Product; $BbVer = [string]$b.Version",
        "    $BiosVer = [string]$s.SMBIOSBIOSVersion",
        "    if ($s.ReleaseDate) { $BiosDate = $s.ReleaseDate.ToString('yyyy-MM-dd') }",
        "    Write-Host ('  主板 Board   : ' + $BbManuf + ' ' + $BbProd + '  Rev. ' + $BbVer) -ForegroundColor White",
        "    Write-Host ('  BIOS 版本    : ' + $BiosVer + '  (' + $(if ($BiosDate) { $BiosDate } else { 'N/A' }) + ')') -ForegroundColor White",
        "} catch {",
        "    Write-Host '  主板 Board   : (无法读取 WMI SMBIOS 信息)' -ForegroundColor DarkGray",
        "}",
        "",
        "$SocketCount = 0; $CpuSummary = 'Unknown'",
        "try {",
        "    $cpus = @(Get-CimInstance Win32_Processor -ErrorAction Stop)",
        "    $SocketCount = $cpus.Count",
        "    if ($SocketCount -gt 0) { $CpuSummary = \"$SocketCount x $($cpus[0].Name.Trim())\" }",
        "} catch {}",
        "$MemType = 'Unknown'; $MemSummary = 'Unknown'",
        "try {",
        "    $mems = @(Get-CimInstance Win32_PhysicalMemory -ErrorAction Stop)",
        "    if ($mems.Count -gt 0) {",
        "        $totalGb = [math]::Round((($mems | Measure-Object -Property Capacity -Sum).Sum) / 1GB, 0)",
        "        $types = @($mems | ForEach-Object { if ($_.SMBIOSMemoryType -eq 26) { 'DDR4' } elseif ($_.SMBIOSMemoryType -eq 24) { 'DDR3' } elseif ($_.MemoryType -eq 24) { 'DDR3' } elseif ($_.MemoryType -eq 26) { 'DDR4' } else { '' } } | Where-Object { $_ } | Select-Object -Unique)",
        "        if ($types.Count -eq 1) { $MemType = $types[0] } elseif ($types.Count -gt 1) { $MemType = ($types -join '/') }",
        "        $MemSummary = \"$MemType ${totalGb}GB ($($mems.Count) DIMMs)\"",
        "    }",
        "} catch {}",
        "Write-Host ('  CPU / 内存   : ' + $CpuSummary + ' | ' + $MemSummary) -ForegroundColor White",
        "",
        "$GpuNames = @()",
        "try {",
        "    $gpus = @(Get-CimInstance Win32_VideoController -ErrorAction Stop)",
        "    foreach ($g in $gpus) { if ($g.Name) { $GpuNames += $g.Name.Trim() } }",
        "} catch {}",
        "Write-Host ('  显卡 GPU     : ' + $(if ($GpuNames.Count -gt 0) { $GpuNames -join ' + ' } else { 'Unknown' })) -ForegroundColor White",
        "",
        "$BootColor = if ($IsUefiGpt) { 'Green' } elseif ($IsLegacyOrMbr) { 'Red' } else { 'Yellow' }",
        "Write-Host ('  引导 / 磁盘  : ' + $BootMode + ' | ' + $DiskInfoStr) -ForegroundColor $BootColor",
        "",
        "$HwIds = @()",
        "try {",
        "    $pnp = @(Get-CimInstance Win32_PnPEntity -Filter \"PNPClass='System' OR PNPClass='Net'\" -ErrorAction Stop)",
        "    foreach ($dev in $pnp) {",
        "        if ($dev.PNPDeviceID -match '^PCI\\\\VEN_(8086|10EC)&DEV_([0-9A-F]{4})') {",
        "            if ($Matches[2] -match '^8D4' -or $dev.Name -match 'LPC|C610|X99|Realtek|Intel\\(R\\) Ethernet|2\\.5GbE|GBE') {",
        "                $HwIds += \"$($dev.Name) [$($Matches[1]):$($Matches[2])]\"",
        "            }",
        "        }",
        "    }",
        "} catch {}",
        "if ($HwIds.Count -gt 0) {",
        "    Write-Host ('  芯片组/网卡  : ' + (($HwIds | Select-Object -Unique | Select-Object -First 3) -join ' ; ')) -ForegroundColor DarkCyan",
        "}",
        "Write-Host ''",
        "",
        "if ($IsLegacyOrMbr) {",
        "    Write-Host '  [!] 引导预警 / BOOT COMPATIBILITY WARNING:' -ForegroundColor Red",
        "    Write-Host \"      当前系统为 $BootMode + $DiskStyle 模式！\" -ForegroundColor Yellow",
        "    Write-Host '      若选择 [1] 甜点版（默认关闭 CSM），刷完重启将直接进入 BIOS 找不到系统引导，老无 GOP 显卡还可能黑屏！' -ForegroundColor Red",
        "    Write-Host '      => 强烈建议优先选择 [2] _DEF 原版默认版（保持 CSM 开启），或先用 mbr2gpt 转换 GPT 并启用 UEFI 后再切甜点版。' -ForegroundColor Green",
        "    Write-Host ''",
        "} elseif ($IsUefiGpt) {",
        "    Write-Host '  [OK] 当前为 UEFI + GPT 引导，满足甜点版纯 UEFI 与原生 ReBAR 前置条件；若显卡支持 UEFI GOP，推荐选 [1] 甜点版。' -ForegroundColor Green",
        "    Write-Host ''",
        "} else {",
        "    Write-Host '  [i] 未能确认引导模式/分区表：若不确定显卡是否支持 UEFI GOP 或系统盘是否为 GPT，建议先选 [2] _DEF 保底亮机。' -ForegroundColor Yellow",
        "    Write-Host ''",
        "}",
        "",
        "# ---------- WMI/SMBIOS & Hardware Cross-Check ----------",
        "$HwRiskLevel = 'OK'",
        "$HwRiskReasons = @()",
        "$CombinedVer = \"$BbVer $BiosVer\".Trim()",
        "$IsGenericProd = ($BbProd -eq '' -or $BbProd -match 'Default string|To be filled|^INTEL$|^X99$|^X99M$')",
        "if ($BoardPrecheck.SharedFidSiblings.Count -gt 0) {",
        "    Write-Host ('  [共 $FID 提示] 本板 $FID (' + $BoardPrecheck.Fid + ') 与以下主板共用：' + ($BoardPrecheck.SharedFidSiblings -join '、')) -ForegroundColor Yellow",
        "    Write-Host '                 刷写前请务必确认 PCB 丝印型号完全一致，切勿混刷！' -ForegroundColor Yellow",
        "}",
        "if ($BoardPrecheck.DangerProductRegex -and $BbProd -and ($BbProd -match $BoardPrecheck.DangerProductRegex)) {",
        "    $HwRiskLevel = 'HIGH'",
        "    $HwRiskReasons += \"检测到 SMBIOS 主板型号 '$BbProd' 属于不兼容的同族/共 FID 型号！\"",
        "}",
        "if ($BoardPrecheck.DangerVersionRegex -and $CombinedVer -and ($CombinedVer -match $BoardPrecheck.DangerVersionRegex)) {",
        "    $HwRiskLevel = 'HIGH'",
        "    $HwRiskReasons += \"检测到当前版本信息 '$CombinedVer' 疑似为不兼容硬件批次（如 V1/V2/V3 与 V6.0 互刷风险）！\"",
        "}",
        "if ($BoardPrecheck.DangerBiosDate -and $BiosDate -eq $BoardPrecheck.DangerBiosDate) {",
        "    $HwRiskLevel = 'HIGH'",
        "    $HwRiskReasons += \"检测到当前 BIOS 日期 '$BiosDate' 疑似属于不兼容批次固件！\"",
        "}",
        "if ($BoardPrecheck.ExpectedMemory -ne 'ANY' -and $MemType -in @('DDR3','DDR4') -and $MemType -ne $BoardPrecheck.ExpectedMemory) {",
        "    $HwRiskLevel = 'HIGH'",
        "    $HwRiskReasons += \"检测到当前系统内存为 $MemType，但本固件适用 $($BoardPrecheck.ExpectedMemory) 主板！\"",
        "}",
        "if ($BoardPrecheck.ExpectedSockets -eq 1 -and $SocketCount -gt 1) {",
        "    $HwRiskLevel = 'HIGH'",
        "    $HwRiskReasons += \"检测到当前为 $SocketCount 路多处理器系统，而本固件为单路主板固件！\"",
        "}",
        "if ($HwRiskLevel -eq 'OK' -and $BoardPrecheck.ExpectedProductRegex -and -not $IsGenericProd -and ($BbProd -notmatch $BoardPrecheck.ExpectedProductRegex)) {",
        "    $HwRiskLevel = 'WARN'",
        "    $HwRiskReasons += \"当前 SMBIOS 型号 '$BbProd' 与目标主板预期不完全一致（若原厂底包或其它魔改固件修改过 DMI 请人工核对 PCB 丝印）。\"",
        "}",
        "if ($BoardPrecheck.PcbCheckNote) {",
        "    $noteColor = if ($HwRiskLevel -eq 'HIGH') { 'Red' } else { 'Yellow' }",
        "    Write-Host ('  [PCB 核对] ' + $BoardPrecheck.PcbCheckNote) -ForegroundColor $noteColor",
        "}",
        "if ($HwRiskLevel -eq 'HIGH') {",
        "    Write-Host '  [高危冲突 WARNING] 硬件交叉检测发现高危不匹配：' -ForegroundColor Red",
        "    foreach ($r in $HwRiskReasons) { Write-Host ('    - ' + $r) -ForegroundColor Red }",
        "} elseif ($HwRiskLevel -eq 'WARN') {",
        "    Write-Host '  [型号核对提示] ' -ForegroundColor Yellow",
        "    foreach ($r in $HwRiskReasons) { Write-Host ('    - ' + $r) -ForegroundColor Yellow }",
        "}",
        "Write-Host ''",
    ])


def _patch_variant_render(ps_text: str) -> str:
    old_loop = """Write-Host '[请选择刷写版本 / Select Firmware Variant]' -ForegroundColor Yellow
foreach ($v in $Variants) {
    $hdrColor = 'Cyan'
    if ([int]$v.Key % 2 -eq 1) { $hdrColor = 'Green' }
    Write-Host ('  ' + $v.Label) -ForegroundColor $hdrColor
    foreach ($d in $v.Desc) {
        Write-Host ('      ' + $d) -ForegroundColor Gray
    }
}"""
    new_loop = """Write-Host '[请选择刷写版本 / Select Firmware Variant]' -ForegroundColor Yellow
foreach ($v in $Variants) {
    $hdrColor = 'Cyan'
    if ([int]$v.Key % 2 -eq 1) { $hdrColor = 'Green' }
    $recTag = ''
    $isDefVar = ($v.Img -match '_DEF(_|\\.)')
    if ($IsLegacyOrMbr -and $isDefVar) {
        $recTag = '  << [推荐: Legacy/MBR 防黑屏不进系统]'
        $hdrColor = 'Yellow'
    } elseif ($IsUefiGpt -and ($v.Key -eq '1' -or $v.Img -match '_NATIVE_8M')) {
        $recTag = '  << [推荐: UEFI+GPT 匹配]'
    }
    Write-Host ('  ' + $v.Label + $recTag) -ForegroundColor $hdrColor
    foreach ($d in $v.Desc) {
        Write-Host ('      ' + $d) -ForegroundColor Gray
    }
}"""
    if old_loop not in ps_text:
        raise ValueError("Variant selection loop not found")
    ps_text = ps_text.replace(old_loop, new_loop, 1)

    old_sel = """$TargetImg = $Selected.Img
Write-Host ('已选择镜像 / Selected image: ' + $TargetImg) -ForegroundColor Green
Write-Host ''"""
    new_sel = """$TargetImg = $Selected.Img
Write-Host ('已选择镜像 / Selected image: ' + $TargetImg) -ForegroundColor Green
if ($IsLegacyOrMbr -and ($TargetImg -notmatch '_DEF(_|\\.)')) {
    Write-Host ''
    Write-Host '[警告] 当前为 Legacy/MBR 系统，所选镜像默认关闭 CSM！刷完重启大概率直接进 BIOS 找不到系统引导。' -ForegroundColor Red
    Write-Host -NoNewline '确认仍要继续刷入此关闭 CSM 的版本? 输入 Y 继续，其他键取消 [Y/N]: ' -ForegroundColor Yellow
    $CsmAck = Read-Host
    if ("$CsmAck".Trim().ToUpperInvariant() -ne 'Y') {
        Write-Host '已取消刷写，请重新运行并选择 [2] _DEF 版本 / Cancelled.' -ForegroundColor DarkYellow
        Wait-KeyExit 0
    }
}
Write-Host ''"""
    if old_sel not in ps_text:
        raise ValueError("Selected image block not found")
    return ps_text.replace(old_sel, new_sel, 1)


def _strip_old_sections(ps_text: str) -> str:
    # Remove any prior PRECHECK_BLOCK_START .. VARIANT_SEL_ANCHOR
    if PRECHECK_BLOCK_START in ps_text:
        i0 = ps_text.index(PRECHECK_BLOCK_START)
        i1 = ps_text.index(VARIANT_SEL_ANCHOR)
        ps_text = ps_text[:i0] + ps_text[i1:]
    # Remove duplicate Hardware Pre-Check after Required Files since it's now before Variant Selection
    if HW_PRECHECK_ANCHOR in ps_text and COMPAT_NOTICE_ANCHOR in ps_text:
        i0 = ps_text.index(HW_PRECHECK_ANCHOR)
        i1 = ps_text.index(COMPAT_NOTICE_ANCHOR)
        ps_text = ps_text[:i0] + ps_text[i1:]
    return ps_text


def _patch_confirmation_guard(ps_text: str) -> str:
    old_conf = """$AckPromptRendered = $AckPrompt.Replace('%TARGET_IMG%', $TargetImg)
Write-Host -NoNewline $AckPromptRendered -ForegroundColor Yellow
$Ack = Read-Host
if ("$Ack".Trim().ToUpperInvariant() -ne 'Y') {
    Write-Host '已取消刷写 / Flashing cancelled.' -ForegroundColor DarkYellow
    Wait-KeyExit 0
}"""
    new_conf = """$AckPromptRendered = $AckPrompt.Replace('%TARGET_IMG%', $TargetImg)
Write-Host -NoNewline $AckPromptRendered -ForegroundColor Yellow
$Ack = Read-Host
if ("$Ack".Trim().ToUpperInvariant() -ne 'Y') {
    Write-Host '已取消刷写 / Flashing cancelled.' -ForegroundColor DarkYellow
    Wait-KeyExit 0
}
if ($HwRiskLevel -eq 'HIGH') {
    Write-Host ''
    Write-Host '[高危防误刷二次确认 / SECONDARY CONFIRMATION REQUIRED]' -ForegroundColor Red
    foreach ($r in $HwRiskReasons) { Write-Host ('  * ' + $r) -ForegroundColor Red }
    if ($BoardPrecheck.PcbCheckNote) { Write-Host ('  * ' + $BoardPrecheck.PcbCheckNote) -ForegroundColor Yellow }
    Write-Host -NoNewline '若确认硬件丝印无误并强行继续，请输入 CONFIRM (全大写)，其他键中止: ' -ForegroundColor Red
    $Ack2 = Read-Host
    if ("$Ack2".Trim() -cne 'CONFIRM') {
        Write-Host '已安全中止刷写 / Aborted on secondary hardware guard.' -ForegroundColor DarkYellow
        Wait-KeyExit 0
    }
}"""
    if old_conf not in ps_text:
        raise ValueError("Confirmation block not found")
    return ps_text.replace(old_conf, new_conf, 1)


def update_flash_script(bat_path: pathlib.Path, entry: dict, dry_run: bool) -> bool:
    raw_text = bat_path.read_text(encoding="utf-8").replace("\r\n", "\n")
    text = _strip_old_sections(raw_text)

    # Restore clean variant loop if re-running
    precheck = build_precheck_ps_block(entry)
    idx_var = text.index(VARIANT_SEL_ANCHOR)
    text = text[:idx_var] + precheck + "\n" + text[idx_var:]
    if "$recTag" not in text:
        text = _patch_variant_render(text)
    if "SECONDARY CONFIRMATION REQUIRED" not in text:
        text = _patch_confirmation_guard(text)

    crlf_bytes = text.replace("\n", "\r\n").encode("utf-8")
    if crlf_bytes != bat_path.read_bytes():
        if not dry_run:
            bat_path.write_bytes(crlf_bytes)
        return True
    return False


def cmd_gen_flash_scripts(args: argparse.Namespace) -> int:
    manifest = load_manifest()
    targets = manifest["boards"]
    if args.board:
        targets = [b for b in targets if b["board"] == args.board]
        if not targets:
            raise SystemExit(f"Board not found in manifest: {args.board}")

    changed = 0
    for entry in targets:
        bdir = ROOT / entry["board"]
        bat_path = sorted(bdir.glob("FLASH_WINDOWS_*_BIOS_ONLY.bat"))[0]
        if update_flash_script(bat_path, entry, dry_run=args.dry_run):
            changed += 1
            print(f"[{'DRY' if args.dry_run else 'WRITE'}] {bat_path.relative_to(ROOT)}")
    print(f"Processed {len(targets)} BIOS_ONLY scripts, {changed} {'would be updated' if args.dry_run else 'updated'}.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="SnowMod-X99BIOS unified board pipeline")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_sm = sub.add_parser("sync-manifest", help="Generate/refresh common/boards.json from repo")
    p_sm.set_defaults(func=cmd_sync_manifest)

    p_va = sub.add_parser("verify-all", help="Verify all 45 boards against common/boards.json")
    p_va.set_defaults(func=cmd_verify_all)

    p_bd = sub.add_parser("build-drivers", help="Compile DXE drivers for a board from common/src/")
    p_bd.add_argument("--board", required=True)
    p_bd.add_argument("--out-dir", type=pathlib.Path, default=None)
    p_bd.set_defaults(func=cmd_build_drivers)

    p_ps = sub.add_parser("pack-and-sync", help="Compile, relocate, sync NVRAM, and verify a board")
    p_ps.add_argument("--board", required=True)
    p_ps.add_argument("--apply", action="store_true", help="Write changes to disk (default dry-run)")
    p_ps.set_defaults(func=cmd_pack_and_sync)

    p_gf = sub.add_parser("gen-flash-scripts", help="Update FLASH_WINDOWS_*_BIOS_ONLY.bat pre-check")
    p_gf.add_argument("--board", default=None)
    p_gf.add_argument("--dry-run", action="store_true")
    p_gf.set_defaults(func=cmd_gen_flash_scripts)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
