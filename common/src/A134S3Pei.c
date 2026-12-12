/*
 * SnowMod-X99BIOS - A134S3Pei (32-bit IA32 PEI S3 Resume Restorer)
 *
 * Runs during PEI when BootMode == BOOT_ON_S3_RESUME (0x11), before DxeIpl
 * invokes S3Resume2Pei/PiSmmCpuDxeSmm (so MSR 0x194[20] OC_LOCK is still 0).
 * Reads IntelSetup from NVRAM via EFI_PEI_READ_ONLY_VARIABLE2_PPI and restores:
 *   - MSR 0x1AD/0x1AE/0x1AF (E5 v3 all-core turbo when 0x306F2 && ucode==0)
 *   - MSR 0x620 (Ring / Uncore min/max ratio)
 *   - MSR 0x150 (IA / CLR / SA negative voltage offsets + SVID config 0x13)
 *   - MSR 0x610 & PCU PCI 0xE8/0xEC (PL1, PL2, and PL1 Tau window 0x13B8)
 *
 * Stateless (no writable globals) and pure 32-bit register arithmetic (no CRT).
 */

/* MSVC intrinsics declared locally to avoid <intrin.h>/CRT */
unsigned __int64 __readmsr(unsigned long);
void             __writemsr(unsigned long, unsigned __int64);
void             __cpuid(int[4], int);
void             _mm_pause(void);
unsigned long    __indword(unsigned short);
void             __outdword(unsigned short, unsigned long);
#pragma intrinsic(__readmsr, __writemsr, __cpuid, _mm_pause, __indword, __outdword)

typedef unsigned char       u8;
typedef unsigned short      u16;
typedef unsigned int        u32;
typedef unsigned long long  u64;
typedef u32                 efi_status_t;

#define EFI_SUCCESS         0U
#define BOOT_ON_S3_RESUME   0x11U
#define EFIAPI              __cdecl

typedef struct {
    u32 Data1;
    u16 Data2;
    u16 Data3;
    u8  Data4[8];
} efi_guid_t;

typedef struct _pei_read_only_var2_ppi pei_read_only_var2_ppi_t;
typedef struct _pei_services_t pei_services_t;

typedef efi_status_t (EFIAPI *pei_get_var_fn)(
    const pei_read_only_var2_ppi_t *This,
    const u16 *VariableName,
    const efi_guid_t *VariableGuid,
    u32 *Attributes,
    u32 *DataSize,
    void *Data
);

struct _pei_read_only_var2_ppi {
    pei_get_var_fn GetVariable;
    void *NextVariableName;
};

typedef efi_status_t (EFIAPI *pei_locate_ppi_fn)(
    const pei_services_t **PeiServices,
    const efi_guid_t *Guid,
    u32 Instance,
    void **PpiDescriptor,
    void **Ppi
);

typedef efi_status_t (EFIAPI *pei_get_boot_mode_fn)(
    const pei_services_t **PeiServices,
    u32 *BootMode
);

struct _pei_services_t {
    u8  Hdr[24];                  /* +0x00 EFI_TABLE_HEADER */
    void *InstallPpi;             /* +0x18 */
    void *ReInstallPpi;           /* +0x1C */
    pei_locate_ppi_fn LocatePpi;  /* +0x20 */
    void *NotifyPpi;              /* +0x24 */
    pei_get_boot_mode_fn GetBootMode; /* +0x28 */
};

#ifndef INTEL_SETUP_SIZE
#define INTEL_SETUP_SIZE      0x17CBU
#endif
#ifndef OFF_OC_FEATURE
#define OFF_OC_FEATURE        0x161EU
#endif
#ifndef OFF_CORE_MAX_RATIO
#define OFF_CORE_MAX_RATIO    0x1640U
#endif
#ifndef OFF_CORE_VOLT_MV
#define OFF_CORE_VOLT_MV      0x1644U
#endif
#ifndef OFF_CORE_VOLT_NEG
#define OFF_CORE_VOLT_NEG     0x1646U
#endif
#ifndef OFF_PL1_EN
#define OFF_PL1_EN            0x13B7U
#endif
#ifndef OFF_PL1_VAL
#define OFF_PL1_VAL           0x13B5U
#endif
#ifndef OFF_PL1_TIME_WIN
#define OFF_PL1_TIME_WIN      (OFF_PL1_EN + 1U)
#endif
#ifndef OFF_PL2_EN
#define OFF_PL2_EN            0x13BBU
#endif
#ifndef OFF_PL2_VAL
#define OFF_PL2_VAL           0x13BCU
#endif
#ifndef OFF_CLR_MAX_RATIO
#define OFF_CLR_MAX_RATIO     0x167BU
#endif
#ifndef OFF_CLR_VOLT_MV
#define OFF_CLR_VOLT_MV       0x167FU
#endif
#ifndef OFF_CLR_VOLT_NEG
#define OFF_CLR_VOLT_NEG      0x1681U
#endif
#ifndef OFF_CLR_MIN_RATIO
#define OFF_CLR_MIN_RATIO     0x17A7U
#endif
#ifndef OFF_SA_VOLT_MV
#define OFF_SA_VOLT_MV        0x1684U
#endif
#ifndef OFF_SA_VOLT_NEG
#define OFF_SA_VOLT_NEG       0x1686U
#endif
#ifndef OFF_SVID_SUPPORT
#define OFF_SVID_SUPPORT      (OFF_CLR_VOLT_NEG + 0x0CU)
#endif
#ifndef OFF_SVID_VOLT_MV
#define OFF_SVID_VOLT_MV      (OFF_SVID_SUPPORT + 1U)
#endif

#define DOMAIN_IA   0U
#define DOMAIN_CLR  2U
#define DOMAIN_SA   3U

/* Const GUIDs live in .rdata (zero writable globals). */
static const efi_guid_t gReadOnlyVar2Guid = {
    0x2AB86EF5U, 0xECB5U, 0x4134U, { 0xB5, 0x56, 0x38, 0x54, 0xCA, 0x1F, 0xE1, 0xB4 }
};
static const efi_guid_t gIntelSetupGuid = {
    0xEC87D643U, 0xEBA4U, 0x4BB5U, { 0xA1, 0xE5, 0x3F, 0x3E, 0x36, 0xB2, 0x0D, 0xA9 }
};

static void ReadMsrParts(u32 msr, u32 *lo, u32 *hi)
{
    u64 v = __readmsr(msr);
    *lo = (u32)v;
    *hi = (u32)(v >> 32);
}

static void WriteMsrParts(u32 msr, u32 lo, u32 hi)
{
    u64 v = ((u64)hi << 32) | (u64)lo;
    __writemsr(msr, v);
}

static u16 Rd16(const u8 *p)
{
    return (u16)(p[0] | ((u16)p[1] << 8));
}

static u32 PciCfgAddr(u32 bus, u32 dev, u32 fun, u32 reg)
{
    return 0x80000000U | ((bus & 0xFFU) << 16) | ((dev & 0x1FU) << 11)
           | ((fun & 0x07U) << 8) | (reg & 0xFCU);
}

static u32 PciRead32(u32 bus, u32 dev, u32 fun, u32 reg)
{
    __outdword(0xCF8U, PciCfgAddr(bus, dev, fun, reg));
    return __indword(0xCFCU);
}

static void PciWrite32(u32 bus, u32 dev, u32 fun, u32 reg, u32 val)
{
    __outdword(0xCF8U, PciCfgAddr(bus, dev, fun, reg));
    __outdword(0xCFCU, val);
}

static int WaitRunBusy(void)
{
    u32 spins, lo, hi;
    for (spins = 0U; spins < 1000000U; spins++) {
        ReadMsrParts(0x150U, &lo, &hi);
        if ((hi & 0x80000000U) == 0U) return 1;
        _mm_pause();
    }
    return 0;
}

static u32 EncodeNegMv(u32 mv)
{
    u32 units, field;
    if (mv < 5U || mv > 110U) return 0U;
    units = (mv * 1024U + 500U) / 1000U;
    if (units == 0U || units > 1023U) return 0U;
    field = (0x800U - units) & 0x7FFU;
    return field << 21;
}

static void ApplyDomain(u32 domain, u32 encoded)
{
    u32 lo, hi, low, i;
    if (encoded == 0U) return;

    if (!WaitRunBusy()) return;
    WriteMsrParts(0x150U, 0U, 0x80000010U | (domain << 8));
    if (!WaitRunBusy()) return;
    ReadMsrParts(0x150U, &lo, &hi);
    if ((hi & 0xFFU) != 0U) return;
    low = (lo & 0x1FFFFFU) | encoded;

    for (i = 0U; i < 3U; i++) {
        if (!WaitRunBusy()) return;
        WriteMsrParts(0x150U, low, 0x80000011U | (domain << 8));
        if (!WaitRunBusy()) return;
        ReadMsrParts(0x150U, &lo, &hi);
        if ((hi & 0xFFU) == 0U) return;
        low = (lo & 0x1FFFFFU) | encoded;
    }
}

static u32 EncodeVccinU2_10(u32 mv)
{
    if (mv == 0U) return 0U;
    if (mv > 4095U) mv = 4095U;
    return (mv << 10) / 1000U;
}

static void ApplySvidConfig(const u8 *s)
{
    u8 svidSup = s[OFF_SVID_SUPPORT];
    u16 svidMv = Rd16(s + OFF_SVID_VOLT_MV);
    u32 data, lo, hi, i;

    if (svidSup == 0U) {
        data = (1U << 31) | 0x79AU;
    } else if (svidSup == 1U && svidMv >= 1200U && svidMv <= 2400U) {
        data = EncodeVccinU2_10((u32)svidMv) & 0xFFFU;
    } else {
        return;
    }

    if (!WaitRunBusy()) return;
    WriteMsrParts(0x150U, 0U, 0x80000012U);
    if (!WaitRunBusy()) return;
    ReadMsrParts(0x150U, &lo, &hi);
    if ((hi & 0xFFU) != 0U) return;

    for (i = 0U; i < 3U; i++) {
        if (!WaitRunBusy()) return;
        WriteMsrParts(0x150U, data, 0x80000013U);
        if (!WaitRunBusy()) return;
        ReadMsrParts(0x150U, &lo, &hi);
        if ((hi & 0xFFU) == 0U) return;
    }
}

static u32 MaxTurboWord(u32 w)
{
    u32 i, v, best = 0U;
    for (i = 0U; i < 4U; i++) {
        v = (w >> (i * 8U)) & 0xFFU;
        if (v > best && v < 0x80U) best = v;
    }
    return best;
}

static void ApplyTurbo(const u8 *s)
{
    u32 lo1ad, hi1ad, lo620, hi620;
    u32 b0, b1, ratio, fill;
    u32 ocRatio = (u32)s[OFF_CORE_MAX_RATIO];
    u32 clrMax = (u32)s[OFF_CLR_MAX_RATIO];
    u32 clrMin = (u32)s[OFF_CLR_MIN_RATIO];
    u32 mn, mx;

    ReadMsrParts(0x1ADU, &lo1ad, &hi1ad);
    b0 = MaxTurboWord(lo1ad);
    b1 = MaxTurboWord(hi1ad);
    ratio = (b0 >= b1) ? b0 : b1;
    if (ratio == 0U) ratio = 0x1EU;
    if (ocRatio >= 8U && ocRatio <= 0x4FU) ratio = ocRatio;

    fill = (ratio & 0xFFU) * 0x01010101U;
    WriteMsrParts(0x1ADU, fill, fill);
    WriteMsrParts(0x1AEU, fill, fill);
    WriteMsrParts(0x1AFU, fill, fill | 0x80000000U);

    ReadMsrParts(0x620U, &lo620, &hi620);
    mx = lo620 & 0x7FU;
    mn = (lo620 >> 8) & 0x7FU;
    if (mx == 0U) mx = 0x1EU;
    if (clrMax >= 8U && clrMax <= 0x4FU) mx = clrMax;
    if (clrMin != 0x0CU) {
        u32 cm = clrMin & 0xFFU;
        if (cm >= 8U && cm <= 0x4FU) mn = cm;
    } else if (mn == 0U) {
        mn = 0x0CU;
    }
    if (mn > mx) mn = mx;
    lo620 = (lo620 & ~0x7FFFU) | (mx & 0x7FU) | ((mn & 0x7FU) << 8);
    WriteMsrParts(0x620U, lo620, hi620);
}

static u32 EncodeTau7(u32 sec, u32 timeUnit)
{
    static const u8 secs[19] = { 1,2,3,4,5,6,7,8,10,12,14,16,20,24,28,32,40,48,56 };
    static const u8 codes[19] = {
        0x0A,0x0B,0x4B,0x0C,0x2C,0x4C,0x6C,0x0D,0x2D,0x4D,
        0x6D,0x0E,0x2E,0x4E,0x6E,0x0F,0x2F,0x4F,0x6F
    };
    u32 i, code = 0x0AU;
    int y;
    if (sec == 0U) return 0U;
    for (i = 0U; i < 19U; i++) {
        if (sec >= (u32)secs[i]) code = (u32)codes[i];
    }
    y = (int)(code & 0x1FU) + ((int)timeUnit - 10);
    if (y < 0) y = 0;
    if (y > 31) y = 31;
    return (code & 0x60U) | (u32)y;
}

static void ApplyPowerAndCsr(const u8 *s)
{
    u32 lo606, hi606, lo614, hi614, lo610, hi610;
    u32 lo300, hi300, bus1;
    u32 unit, timeUnit, tdpRaw, pl1, pl2, v1, v2, tau;
    u16 raw1 = Rd16(s + OFF_PL1_VAL);
    u16 raw2 = Rd16(s + OFF_PL2_VAL);

    ReadMsrParts(0x606U, &lo606, &hi606);
    ReadMsrParts(0x614U, &lo614, &hi614);
    unit = lo606 & 0xFU;
    timeUnit = (lo606 >> 16) & 0xFU;
    if (unit > 10U) unit = 10U;
    tdpRaw = lo614 & 0x7FFFU;

    if (s[OFF_PL1_EN] == 1U && raw1 != 0U) {
        pl1 = (u32)raw1;
        if (pl1 > 300U) pl1 = 300U;
        v1 = pl1 << unit;
        if (v1 == 0U) v1 = 1U;
    } else {
        v1 = tdpRaw;
    }
    if (s[OFF_PL2_EN] == 1U && raw2 != 0U) {
        pl2 = (u32)raw2;
        if (pl2 > 350U) pl2 = 350U;
        v2 = pl2 << unit;
        if (v2 == 0U) v2 = 1U;
    } else {
        v2 = (tdpRaw * 6U) / 5U;
    }
    if (v1 > 0x7FFFU) v1 = 0x7FFFU;
    if (v2 > 0x7FFFU) v2 = 0x7FFFU;
    if (v2 < v1) v2 = v1;

    if (v1 == 0U && v2 == 0U) {
        return;
    }

    tau = (s[OFF_PL1_EN] == 1U && s[OFF_PL1_TIME_WIN] > 0U)
              ? EncodeTau7((u32)s[OFF_PL1_TIME_WIN], timeUnit)
              : 0U;

    ReadMsrParts(0x610U, &lo610, &hi610);
    if ((hi610 & 0x80000000U) == 0U) {
        if (v1 != 0U) {
            lo610 = (lo610 & ~0xFFFFU) | (1U << 15) | v1;
        }
        if (tau != 0U) {
            lo610 = (lo610 & ~(0x7FU << 17)) | ((tau & 0x7FU) << 17);
        }
        if (v2 != 0U) {
            hi610 = (hi610 & ~0x8000FFFFU) | (1U << 15) | v2;
        }
        WriteMsrParts(0x610U, lo610, hi610);
    }

    /* Update PCU_FUN0 (Bus1:Dev30:Fun0) RAPL CSRs 0xE8/0xEC if unlocked. */
    ReadMsrParts(0x300U, &lo300, &hi300);
    bus1 = (lo300 >> 8) & 0xFFU;
    if (bus1 != 0U) {
        u32 vid = PciRead32(bus1, 30U, 0U, 0x00U) & 0xFFFFU;
        u32 cls = PciRead32(bus1, 30U, 0U, 0x08U) >> 16;
        if (vid == 0x8086U && cls == 0x0880U) {
            u32 ec = PciRead32(bus1, 30U, 0U, 0xECU);
            u32 e8 = PciRead32(bus1, 30U, 0U, 0xE8U);
            if ((ec & 0x80000000U) == 0U && (e8 & 0x7FFFU) != 0U) {
                e8 = (e8 & 0xFFFF0000U) | (1U << 15) | v1;
                if (tau != 0U) {
                    e8 = (e8 & ~(0x7FU << 17)) | ((tau & 0x7FU) << 17);
                }
                PciWrite32(bus1, 30U, 0U, 0xE8U, e8);
                PciWrite32(bus1, 30U, 0U, 0xECU, (ec & 0x7FFF0000U) | (1U << 15) | v2);
            }
        }
    }
}

efi_status_t EFIAPI PeiEntry(void *FileHandle, const pei_services_t **PeiServices)
{
    u32 bootMode = 0U;
    pei_read_only_var2_ppi_t *var2 = 0;
    u32 size;
    u8 setup[INTEL_SETUP_SIZE];
    u16 varName[11];
    static const char tag[] = "IntelSetup";
    u32 msr194Lo, msr194Hi, ucLo, ucHi;
    int regs[4];
    u32 i;

    (void)FileHandle;
    if (PeiServices == 0 || *PeiServices == 0) return EFI_SUCCESS;
    if ((*PeiServices)->GetBootMode == 0 || (*PeiServices)->LocatePpi == 0) return EFI_SUCCESS;

    if ((*PeiServices)->GetBootMode(PeiServices, &bootMode) != EFI_SUCCESS) return EFI_SUCCESS;
    if (bootMode != BOOT_ON_S3_RESUME) return EFI_SUCCESS;

    if ((*PeiServices)->LocatePpi(PeiServices, &gReadOnlyVar2Guid, 0U, 0, (void **)&var2) != EFI_SUCCESS ||
        var2 == 0 || var2->GetVariable == 0) {
        return EFI_SUCCESS;
    }

    for (i = 0U; i < 11U; i++) varName[i] = (u16)(u8)tag[i];
    size = INTEL_SETUP_SIZE;
    if (var2->GetVariable(var2, varName, &gIntelSetupGuid, 0, &size, setup) != EFI_SUCCESS ||
        size != INTEL_SETUP_SIZE) {
        return EFI_SUCCESS;
    }

    if (setup[OFF_OC_FEATURE] != 1U) return EFI_SUCCESS;

    /* Never attempt to clear OC_LOCK (WRMSR 0x194 when locked triggers #GP);
     * leave OC_LOCK untouched so PiSmmCpuDxeSmm S3 replay can write 0x194 cleanly. */
    ReadMsrParts(0x194U, &msr194Lo, &msr194Hi);

    WriteMsrParts(0x8BU, 0U, 0U);
    __cpuid(regs, 1);
    ReadMsrParts(0x8BU, &ucLo, &ucHi);
    if ((u32)regs[0] == 0x000306F2U && ucHi == 0U) {
        ApplyTurbo(setup);
    }

    if ((msr194Lo & (1U << 20)) == 0U) {
        if (setup[OFF_CORE_VOLT_NEG] == 1U) {
            ApplyDomain(DOMAIN_IA, EncodeNegMv((u32)Rd16(setup + OFF_CORE_VOLT_MV)));
        }
        if (setup[OFF_CLR_VOLT_NEG] == 1U) {
            ApplyDomain(DOMAIN_CLR, EncodeNegMv((u32)Rd16(setup + OFF_CLR_VOLT_MV)));
        }
        if (setup[OFF_SA_VOLT_NEG] == 1U) {
            ApplyDomain(DOMAIN_SA, EncodeNegMv((u32)Rd16(setup + OFF_SA_VOLT_MV)));
        }
        ApplySvidConfig(setup);
    }

    ApplyPowerAndCsr(setup);
    return EFI_SUCCESS;
}
