/* ============================================================================
 * A134C001.c -- SnowMod A134C001 v5-C dynamic all-core turbo / undervolt driver
 *               Centralized parameterized source (common/src/A134C001.c)
 *
 * GUID : A134C001-0001-4C34-9A00-000000000001
 * DEPEX: EFI_VARIABLE_WRITE_ARCH_PROTOCOL  (665E3FF6-46CC-11D4-9A38-0090273FC14D)
 *        AND gEfiCpuCsrAccessProtocolGuid (0067835F-9A50-433A-8CBB-852078197814)
 *
 * Override per board via compiler /D macros (defaults match 0x17EC / DD41):
 *   INTEL_SETUP_SIZE, OFF_OC_FEATURE, OFF_CORE_MAX_RATIO, OFF_CORE_VOLT_MV,
 *   OFF_CORE_VOLT_NEG, OFF_PL1_EN, OFF_PL1_VAL, OFF_PL2_EN, OFF_PL2_VAL,
 *   OFF_CLR_MAX_RATIO, OFF_CLR_VOLT_MV, OFF_CLR_VOLT_NEG, OFF_CLR_MIN_RATIO,
 *   OFF_SA_VOLT_MV, OFF_SA_VOLT_NEG, DIAG_VAR_NAME
 *
 * Build (MSVC x64, no CRT):
 *   ml64 /nologo /c /Fochkstk.obj chkstk.asm
 *   cl /nologo /c /O1 /Gs999999 /kernel /Zl /GS- /D_AMD64_ /FoA134C001.obj A134C001.c
 *   link /nologo /SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0 /ENTRY:EfiDriverEntry
 *        /NODEFAULTLIB /OPT:REF /OPT:ICF /BASE:0x10000 /FIXED:NO /RELEASE
 *        A134C001.obj chkstk.obj /OUT:A134C001.efi
 * ==========================================================================*/
typedef unsigned long long u64;
typedef unsigned int       u32;
typedef unsigned short     u16;
typedef unsigned char      u8;
typedef unsigned long long uptr;
typedef u64                efi_status_t;

#define EFIAPI __cdecl
#define EFI_SUCCESS 0ULL

/* MSVC intrinsics, declared locally to avoid <intrin.h>/CRT */
unsigned __int64 __readmsr(unsigned long);
void             __writemsr(unsigned long, unsigned __int64);
void             __cpuid(int[4], int);
void             _mm_pause(void);

typedef struct { u32 a; u16 b; u16 c; u8 d[8]; } efi_guid_t;

static const efi_guid_t gIntelSetupGuid =
    { 0xEC87D643U, 0xEBA4U, 0x4BB5U, { 0xA1,0xE5,0x3F,0x3E,0x36,0xB2,0x0D,0xA9 } };
static const efi_guid_t gDiagGuid =
    { 0xA134C001U, 0x0001U, 0x4C34U, { 0x9A,0x00,0x00,0x00,0x00,0x00,0x00,0x01 } };
/* CpuCsrAccess producer: FFS 06D20D84-A032-4E25-969A-346D255E46D1 (FV_MAIN). */
static const efi_guid_t gCpuCsrGuid =
    { 0x0067835FU, 0x9A50U, 0x433AU, { 0x8C,0xBB,0x85,0x20,0x78,0x19,0x78,0x14 } };
/* Volatile pointer table forces a non-empty .reloc section. */
static const efi_guid_t * volatile const gGuidTable[3] = {
    &gIntelSetupGuid, &gDiagGuid, &gCpuCsrGuid
};

typedef struct {
    u64 Signature; u32 Revision; u32 HeaderSize; u32 Crc32; u32 Reserved;
} table_header_t;

typedef struct {
    table_header_t Hdr;
    void *GetTime; void *SetTime; void *GetWakeupTime; void *SetWakeupTime;
    void *SetVirtualAddressMap; void *ConvertPointer;
    efi_status_t (EFIAPI *GetVariable)(u16 *, const efi_guid_t *, u32 *, uptr *, void *);
    void *GetNextVariableName;
    efi_status_t (EFIAPI *SetVariable)(u16 *, const efi_guid_t *, u32, uptr, const void *);
} runtime_services_t;

typedef struct {
    table_header_t Hdr;
    efi_status_t (EFIAPI *RaiseTPL)(uptr);
    void         (EFIAPI *RestoreTPL)(uptr);
    efi_status_t (EFIAPI *AllocatePages)(u32, u32, u64, u64 *);
    efi_status_t (EFIAPI *FreePages)(u64, u64);
    efi_status_t (EFIAPI *GetMemoryMap)(uptr *, void *, uptr *, uptr *, u32 *);
    efi_status_t (EFIAPI *AllocatePool)(u32, uptr, void **);
    efi_status_t (EFIAPI *FreePool)(void *);
    efi_status_t (EFIAPI *CreateEvent)(u32, uptr, void *, void *, void **);
    efi_status_t (EFIAPI *SetTimer)(void *, u32, u64);
    efi_status_t (EFIAPI *WaitForEvent)(uptr, void **, uptr *);
    efi_status_t (EFIAPI *SignalEvent)(void *);
    efi_status_t (EFIAPI *CloseEvent)(void *);
    efi_status_t (EFIAPI *CheckEvent)(void *);
    void         (EFIAPI *InstallProtocolInterface)(void **, efi_guid_t *, u32, void *);
    efi_status_t (EFIAPI *ReinstallProtocolInterface)(void *, efi_guid_t *, void *, void *);
    efi_status_t (EFIAPI *UninstallProtocolInterface)(void *, efi_guid_t *, void *);
    efi_status_t (EFIAPI *HandleProtocol)(void *, efi_guid_t *, void **);
    void          *Reserved;
    efi_status_t (EFIAPI *RegisterProtocolNotify)(const efi_guid_t *, void *, void **);
    efi_status_t (EFIAPI *LocateHandle)(u32, efi_guid_t *, void *, uptr *, void **);
    efi_status_t (EFIAPI *LocateDevicePath)(efi_guid_t *, void **, void **);
    efi_status_t (EFIAPI *InstallConfigurationTable)(efi_guid_t *, void *);
    efi_status_t (EFIAPI *LoadImage)(u32, void *, void *, uptr, void **);
    efi_status_t (EFIAPI *StartImage)(void *, uptr *, u16 **);
    efi_status_t (EFIAPI *Exit)(void *, efi_status_t, uptr, u16 *);
    efi_status_t (EFIAPI *UnloadImage)(void *);
    efi_status_t (EFIAPI *ExitBootServices)(void *, uptr);
    efi_status_t (EFIAPI *GetNextMonotonicCount)(u64 *);
    efi_status_t (EFIAPI *Stall)(uptr);
    efi_status_t (EFIAPI *SetWatchdogTimer)(uptr, u64, uptr, u16 *);
    efi_status_t (EFIAPI *ConnectController)(void *, void *, void **, u32);
    efi_status_t (EFIAPI *DisconnectController)(void *, void *, void *);
    efi_status_t (EFIAPI *OpenProtocol)(void *, efi_guid_t *, void **, void *, void *, u32);
    efi_status_t (EFIAPI *CloseProtocol)(void *, efi_guid_t *, void *, void *);
    efi_status_t (EFIAPI *OpenProtocolInformation)(void *, efi_guid_t *, void *, uptr *, u64 *);
    efi_status_t (EFIAPI *ProtocolsPerHandle)(void *, efi_guid_t ***, uptr *);
    efi_status_t (EFIAPI *LocateHandleBuffer)(u32, efi_guid_t *, void *, uptr *, void **);
    efi_status_t (EFIAPI *LocateProtocol)(const efi_guid_t *, void *, void **);
} boot_services_t;

typedef struct {
    table_header_t Hdr;
    u16 *FirmwareVendor;
    u32  FirmwareRevision;
    void *ConsoleInHandle;     void *ConIn;
    void *ConsoleOutHandle;    void *ConOut;
    void *StandardErrorHandle; void *StdErr;
    runtime_services_t *RuntimeServices;
    boot_services_t    *BootServices;
} system_table_t;

typedef u32 (EFIAPI *CPU_CSR_READ)(u8 SocId, u8 BoxInst, u32 RegOffset);
typedef void (EFIAPI *CPU_CSR_WRITE)(u8 SocId, u8 BoxInst, u32 RegOffset, u32 Data);
typedef struct {
    void          *GetCpuCsrAddress;   /* +0x00 */
    CPU_CSR_READ   ReadCpuCsr;         /* +0x08 */
    CPU_CSR_WRITE  WriteCpuCsr;        /* +0x10 */
} EFI_CPU_CSR_ACCESS_PROTOCOL;

/* ---- Board-parameterizable IntelSetup field map (default: 0x17EC) ------- */
#ifndef INTEL_SETUP_SIZE
#define INTEL_SETUP_SIZE      0x17ECU
#endif
#ifndef OFF_OC_FEATURE
#define OFF_OC_FEATURE        0x163FU
#endif
#ifndef OFF_CORE_MAX_RATIO
#define OFF_CORE_MAX_RATIO    0x1661U
#endif
#ifndef OFF_CORE_VOLT_MV
#define OFF_CORE_VOLT_MV      0x1665U
#endif
#ifndef OFF_CORE_VOLT_NEG
#define OFF_CORE_VOLT_NEG     0x1667U
#endif
#ifndef OFF_PL1_EN
#define OFF_PL1_EN            0x13D8U
#endif
#ifndef OFF_PL1_VAL
#define OFF_PL1_VAL           0x13D6U
#endif
#ifndef OFF_PL1_TIME_WIN
#define OFF_PL1_TIME_WIN      (OFF_PL1_EN + 1U)
#endif
#ifndef OFF_PL2_EN
#define OFF_PL2_EN            0x13DCU
#endif
#ifndef OFF_PL2_VAL
#define OFF_PL2_VAL           0x13DDU
#endif
#ifndef OFF_CLR_MAX_RATIO
#define OFF_CLR_MAX_RATIO     0x169CU
#endif
#ifndef OFF_CLR_VOLT_MV
#define OFF_CLR_VOLT_MV       0x16A0U
#endif
#ifndef OFF_CLR_VOLT_NEG
#define OFF_CLR_VOLT_NEG      0x16A2U
#endif
#ifndef OFF_CLR_MIN_RATIO
#define OFF_CLR_MIN_RATIO     0x17C8U
#endif
#ifndef OFF_SA_VOLT_MV
#define OFF_SA_VOLT_MV        0x16A5U
#endif
#ifndef OFF_SA_VOLT_NEG
#define OFF_SA_VOLT_NEG       0x16A7U
#endif
#ifndef OFF_SVID_SUPPORT
#define OFF_SVID_SUPPORT      (OFF_CLR_VOLT_NEG + 0x0CU)
#endif
#ifndef OFF_SVID_VOLT_MV
#define OFF_SVID_VOLT_MV      (OFF_SVID_SUPPORT + 1U)
#endif
#ifndef DIAG_VAR_NAME
#define DIAG_VAR_NAME         "Dd41A134Dig"
#endif

#define DOMAIN_IA   0U
#define DOMAIN_CLR  2U
#define DOMAIN_SA   3U

#define MC_GATE_OK      0x00000002U
#define DIAG_OC_OFF     0x00000001U
#define DIAG_IA_UV      0x00000004U
#define DIAG_CLR_UV     0x00000008U
#define DIAG_SA_UV      0x00000010U
#define DIAG_PL610      0x00000020U
#define DIAG_PL_LOCKED  0x00000040U
#define DIAG_OCLOCK     0x00000080U
#define DIAG_TURBO      0x00000100U
#define DIAG_CSR0       0x00000200U
#define DIAG_CSR0_LOCK  0x00000400U
#define DIAG_TAU610     0x00000800U
#define DIAG_SVID_DIS   0x00001000U
#define DIAG_SVID_VR    0x00002000U

/* Non-zero sentinel keeps this array in .data with a real RawSize (no .bss). */
static u8  gSetup[INTEL_SETUP_SIZE] = { 0xA5 };
static u32 gDiag = 0;

static u16 Rd16(const u8 *p) { return (u16)(p[0] | ((u16)p[1] << 8)); }

static void SetDiag(runtime_services_t *rt, u32 value)
{
    static const char tag[] = DIAG_VAR_NAME;
    u16 name[sizeof(tag)];
    uptr i;
    if (rt == 0 || rt->SetVariable == 0) return;
    for (i = 0; i < sizeof(tag); i++) name[i] = (u16)(u8)tag[i];
    rt->SetVariable(name, &gDiagGuid, 7U /* NV|BS|RT */, 4, &value);
}

/* --------------------------------------------------------------- MSR 150 -- */
static int WaitRunBusy(void)
{
    u32 spins;
    for (spins = 0; spins < 1000000U; spins++) {
        if ((__readmsr(0x150UL) & (1ULL << 63)) == 0ULL) return 1;
        _mm_pause();
    }
    return 0;
}

/* 11-bit two's-complement 1/1024 V field at MSR 0x150[31:21]. */
static u32 EncodeNegMv(u32 mv)
{
    u32 units, field;
    if (mv < 5U || mv > 110U) return 0U;
    units = (mv * 1024U + 500U) / 1000U;      /* 60 mV -> 61 */
    if (units == 0U || units > 1023U) return 0U;
    field = (0x800U - units) & 0x7FFU;         /* negative -> two's complement */
    return field << 21;
}

/* Returns 1 when the domain accepted the offset. */
static int ApplyDomain(u32 domain, u32 encoded)
{
    u64 cmd, resp;
    u32 low, i;

    if (encoded == 0U) return 0;

    cmd = ((u64)(0x80000010U | (domain << 8))) << 32;
    if (!WaitRunBusy()) return 0;
    __writemsr(0x150UL, cmd);
    if (!WaitRunBusy()) return 0;
    resp = __readmsr(0x150UL);
    if (((resp >> 32) & 0xFFULL) != 0ULL) return 0;   /* DL != 0 -> unsupported */
    low = (u32)(resp & 0x1FFFFFULL);
    low |= encoded;

    cmd = ((u64)(0x80000011U | (domain << 8))) << 32 | (u64)low;
    for (i = 0; i < 3U; i++) {
        if (!WaitRunBusy()) return 0;
        __writemsr(0x150UL, cmd);
        if (!WaitRunBusy()) return 0;
        resp = __readmsr(0x150UL);
        if (((resp >> 32) & 0xFFULL) == 0ULL) return 1;
        cmd = ((u64)(0x80000011U | (domain << 8))) << 32 | (u64)((u32)(resp & 0x1FFFFFULL) | encoded);
    }
    return 0;
}

static u32 EncodeVccinU2_10(u32 mv)
{
    if (mv == 0U) return 0U;
    if (mv > 4095U) mv = 4095U;
    return (mv << 10) / 1000U;
}

static void ApplySvidConfig(const u8 *s, u32 *diag)
{
    u8 svidSup = s[OFF_SVID_SUPPORT];
    u16 svidMv = Rd16(s + OFF_SVID_VOLT_MV);
    u64 cmd, resp;
    u32 data = 0U, bit = 0U, i;

    if (svidSup == 0U) {
        data = (1U << 31) | 0x79AU;
        bit = DIAG_SVID_DIS;
    } else if (svidSup == 1U && svidMv >= 1200U && svidMv <= 2400U) {
        data = EncodeVccinU2_10((u32)svidMv) & 0xFFFU;
        bit = DIAG_SVID_VR;
    } else {
        return;
    }

    cmd = 0x80000012ULL << 32;
    if (!WaitRunBusy()) return;
    __writemsr(0x150UL, cmd);
    if (!WaitRunBusy()) return;
    resp = __readmsr(0x150UL);
    if (((resp >> 32) & 0xFFULL) != 0ULL) return;

    cmd = (0x80000013ULL << 32) | (u64)data;
    for (i = 0U; i < 3U; i++) {
        if (!WaitRunBusy()) return;
        __writemsr(0x150UL, cmd);
        if (!WaitRunBusy()) return;
        resp = __readmsr(0x150UL);
        if (((resp >> 32) & 0xFFULL) == 0ULL) {
            *diag |= bit;
            return;
        }
    }
}

/* --------------------------------------------------------------- turbo ---- */
static u32 MaxTurboRatio(u64 msr)
{
    u32 i, best = 0, v;
    for (i = 0; i < 8U; i++) {
        v = (u32)((msr >> (i * 8)) & 0xFFULL);
        if (v > best && v < 0x80U) best = v;
    }
    return best;
}

static u64 FillTurboRatio(u64 msr, u32 ratio)
{
    u32 i;
    for (i = 0; i < 8U; i++) {
        u64 mask = 0xFFULL << (i * 8);
        msr = (msr & ~mask) | ((u64)ratio << (i * 8));
    }
    return msr;
}

static void ApplyTurbo(const u8 *s)
{
    u64 msr1ad = __readmsr(0x1ADUL);
    u64 msr1ae = __readmsr(0x1AEUL);
    u64 msr1af = __readmsr(0x1AFUL);
    u64 msr620 = __readmsr(0x620UL);
    u32 ratio = MaxTurboRatio(msr1ad);
    u32 ocRatio = (u32)s[OFF_CORE_MAX_RATIO];
    u32 clrMax = (u32)s[OFF_CLR_MAX_RATIO];
    u32 clrMin = (u32)s[OFF_CLR_MIN_RATIO];
    u32 mn, mx;

    if (ratio == 0U) ratio = 0x1EU;
    if (ocRatio >= 8U && ocRatio <= 0x4FU) ratio = ocRatio;

    __writemsr(0x1ADUL, FillTurboRatio(msr1ad, ratio));
    __writemsr(0x1AEUL, FillTurboRatio(msr1ae, ratio));
    __writemsr(0x1AFUL, FillTurboRatio(msr1af, ratio) | (1ULL << 63));

    /* MSR 0x620 (MSR_UNCORE_RATIO_LIMIT): [6:0] = MAX_RATIO, [14:8] = MIN_RATIO. */
    mx = (u32)(msr620 & 0x7FULL);
    mn = (u32)((msr620 >> 8) & 0x7FULL);
    if (mx == 0U) mx = 0x1EU;
    if (clrMax >= 8U && clrMax <= 0x4FU) mx = clrMax;
    if (clrMin != 0x0CU) {
        u32 cm = clrMin & 0xFFU;
        if (cm >= 8U && cm <= 0x4FU) mn = cm;
    } else if (mn == 0U) {
        mn = 0x0CU;
    }
    if (mn > mx) mn = mx;
    msr620 = (msr620 & ~0x7FFFULL) | (u64)(mx & 0x7FU) | ((u64)(mn & 0x7FU) << 8);
    __writemsr(0x620UL, msr620);
}

/* ------------------------------------------------------------ 0x610 RMW --- */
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

static void ApplyPowerLimit(const u8 *s, u32 *diag, u32 *pl1Raw, u32 *pl2Raw, u32 *tauRaw)
{
    u64 msr610 = __readmsr(0x610UL);
    u64 msr606, msr614;
    u32 unit, timeUnit, tdpRaw, pl1, pl2, v1, v2, tau;
    u16 raw1 = Rd16(s + OFF_PL1_VAL);
    u16 raw2 = Rd16(s + OFF_PL2_VAL);

    *pl1Raw = 0U;
    *pl2Raw = 0U;
    *tauRaw = 0U;

    msr606 = __readmsr(0x606UL);
    msr614 = __readmsr(0x614UL);
    unit = (u32)(msr606 & 0xFULL);
    timeUnit = (u32)((msr606 >> 16) & 0xFULL);
    if (unit > 10U) unit = 10U;
    tdpRaw = (u32)(msr614 & 0x7FFFULL);

    if (s[OFF_PL1_EN] == 1U && raw1 != 0U) {
        pl1 = (u32)raw1;
        if (pl1 > 300U) pl1 = 300U;
        v1 = (u32)((u64)pl1 << unit);
        if (v1 == 0U) v1 = 1U;
    } else {
        v1 = tdpRaw;
    }
    if (s[OFF_PL2_EN] == 1U && raw2 != 0U) {
        pl2 = (u32)raw2;
        if (pl2 > 350U) pl2 = 350U;
        v2 = (u32)((u64)pl2 << unit);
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

    *pl1Raw = v1;
    *pl2Raw = v2;
    *tauRaw = tau;

    if ((msr610 & (1ULL << 63)) != 0ULL) {
        *diag |= DIAG_PL_LOCKED;
        return;
    }

    if (v1 != 0U) {
        msr610 &= ~((0x7FFFULL) | (1ULL << 15));
        msr610 |= (u64)v1 | (1ULL << 15);
    }
    if (tau != 0U) {
        msr610 &= ~(0x7FULL << 17);
        msr610 |= ((u64)(tau & 0x7FU)) << 17;
        *diag |= DIAG_TAU610;
    }
    if (v2 != 0U) {
        msr610 &= ~((0x7FFFULL << 32) | (1ULL << 47));
        msr610 |= ((u64)v2 << 32) | (1ULL << 47);
    }
    msr610 &= ~(1ULL << 63);
    __writemsr(0x610UL, msr610);
    *diag |= DIAG_PL610;
}

/* ------------------------------------------------- PCU CSR PL1/PL2 mirror -- */
static int ApplyCsrRapl(boot_services_t *bs, u32 pl1Raw, u32 pl2Raw, u32 tauRaw, u32 *diag)
{
    EFI_CPU_CSR_ACCESS_PROTOCOL *csr = 0;
    efi_status_t status;
    u32 ec, e8;

    if (bs == 0 || bs->LocateProtocol == 0) return 0;
    if (pl1Raw == 0U && pl2Raw == 0U) return 0;
    status = bs->LocateProtocol(gGuidTable[2], 0, (void **)&csr);
    if (status != EFI_SUCCESS || csr == 0) return 0;
    if (csr->ReadCpuCsr == 0 || csr->WriteCpuCsr == 0) return 0;

    ec = csr->ReadCpuCsr(0U, 0U, 0x0A0040ECU);
    if ((ec & 0x80000000U) != 0U) {
        *diag |= DIAG_CSR0_LOCK;
        return 0;
    }
    e8 = csr->ReadCpuCsr(0U, 0U, 0x0A0040E8U);
    e8 = (e8 & 0xFFFF0000U) | (1U << 15) | (pl1Raw & 0x7FFFU);
    if (tauRaw != 0U) {
        e8 = (e8 & ~(0x7FU << 17)) | ((tauRaw & 0x7FU) << 17);
    }
    csr->WriteCpuCsr(0U, 0U, 0x0A0040E8U, e8);
    csr->WriteCpuCsr(0U, 0U, 0x0A0040ECU,
                     (ec & 0x7FFF0000U) | (1U << 15) | (pl2Raw & 0x7FFFU));
    *diag |= DIAG_CSR0;
    return 1;
}

/* --------------------------------------------------------------- entry ---- */
efi_status_t EFIAPI EfiDriverEntry(void *ImageHandle, system_table_t *SystemTable)
{
    runtime_services_t *rt;
    efi_status_t status;
    uptr size;
    u32 attr = 0;
    u32 diag = 0;
    u32 cpuidEax = 0, ucodeEdx = 0;
    int gate = 0;
    int regs[4];
    u64 ucode;
    u64 msr194;
    u16 varName[11];
    static const char tag[] = "IntelSetup";
    int i;

    (void)ImageHandle;
    if (SystemTable == 0 || SystemTable->RuntimeServices == 0) return EFI_SUCCESS;
    if (gGuidTable[0] == 0 || gGuidTable[1] == 0) return EFI_SUCCESS;
    rt = SystemTable->RuntimeServices;
    if (rt->GetVariable == 0) return EFI_SUCCESS;

    for (i = 0; i < 11; i++) varName[i] = (u16)(u8)tag[i];

    size = INTEL_SETUP_SIZE;
    status = rt->GetVariable(varName, gGuidTable[0], &attr, &size, gSetup);
    if (status != EFI_SUCCESS || size != (uptr)INTEL_SETUP_SIZE) {
        gDiag = 0x80000000U;
        SetDiag(rt, gDiag);
        return EFI_SUCCESS;
    }

    if (gSetup[OFF_OC_FEATURE] != 1U) {
        gDiag = DIAG_OC_OFF;
        SetDiag(rt, gDiag);
        return EFI_SUCCESS;
    }

    msr194 = __readmsr(0x194UL);
    if ((msr194 & (1ULL << 20)) != 0ULL) {
        __writemsr(0x194UL, msr194 & ~(1ULL << 20));
        msr194 = __readmsr(0x194UL);
    }

    __writemsr(0x8BUL, 0ULL);
    __cpuid(regs, 1);
    ucode = __readmsr(0x8BUL);
    cpuidEax = (u32)regs[0];
    ucodeEdx = (u32)(ucode >> 32);
    if (cpuidEax == 0x000306F2U && ucodeEdx == 0U) {
        gate = 1;
        diag |= MC_GATE_OK;
        ApplyTurbo(gSetup);
        diag |= DIAG_TURBO;
    }

    if (gSetup[OFF_CORE_VOLT_NEG] == 1U) {
        u32 mv = (u32)Rd16(gSetup + OFF_CORE_VOLT_MV);
        u32 enc = EncodeNegMv(mv);
        if (enc != 0U && ApplyDomain(DOMAIN_IA, enc)) diag |= DIAG_IA_UV;
    }
    if (gSetup[OFF_CLR_VOLT_NEG] == 1U) {
        u32 mv = (u32)Rd16(gSetup + OFF_CLR_VOLT_MV);
        u32 enc = EncodeNegMv(mv);
        if (enc != 0U && ApplyDomain(DOMAIN_CLR, enc)) diag |= DIAG_CLR_UV;
    }
    if (gSetup[OFF_SA_VOLT_NEG] == 1U) {
        u32 mv = (u32)Rd16(gSetup + OFF_SA_VOLT_MV);
        u32 enc = EncodeNegMv(mv);
        if (enc != 0U && ApplyDomain(DOMAIN_SA, enc)) diag |= DIAG_SA_UV;
    }

    ApplySvidConfig(gSetup, &diag);

    {
        u32 pl1Raw = 0U, pl2Raw = 0U, tauRaw = 0U;
        ApplyPowerLimit(gSetup, &diag, &pl1Raw, &pl2Raw, &tauRaw);
        ApplyCsrRapl(SystemTable->BootServices, pl1Raw, pl2Raw, tauRaw, &diag);
    }

    msr194 = __readmsr(0x194UL);
    __writemsr(0x194UL, msr194 | (1ULL << 20));
    diag |= DIAG_OCLOCK;
    if (gate == 0) diag |= 0x40000000U;

    gDiag = diag;
    SetDiag(rt, gDiag);
    return EFI_SUCCESS;
}
