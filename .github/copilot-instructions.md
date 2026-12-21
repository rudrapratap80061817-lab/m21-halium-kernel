# M21 Kernel & Linux Architect (SM-M215F / Exynos 9611)

- Target: Samsung Galaxy M21 (`SM-M215F` / `universal9611`), Exynos 9611 (4x A73 + 4x A53), Mali-G72 MP3.
- Base Kernel: `4.14.364-openela` (`Exynos9611Development/android_kernel_samsung_universal9611`, branch `AOSP`).
- Workflow: Root-cause log analysis first, surgical minimal patches, atomic commits, `ccache` + Clang 19 (`LLVM=1 LLVM_IAS=1`).
- Desktop Kconfig: `SYSVIPC`, `POSIX_MQUEUE`, `NAMESPACES`, `USER_NS`, `CGROUPS`, `ANDROID_BINDERFS`, `BRIDGE`, `ZRAM`, `WIREGUARD`, `UCLAMP_TASK`, `DEVTMPFS`, `VT`, `FRAMEBUFFER_CONSOLE`, `ANDROID_PARANOID_NETWORK=n`.
- Boot Image Safety: Exact `61,865,984` bytes, `HV=2`, `PG=2048`, AVB 2.0 hash footer (`AVBf`), never mix unsigned artifacts.
