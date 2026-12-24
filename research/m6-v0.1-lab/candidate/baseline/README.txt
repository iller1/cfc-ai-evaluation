Laboratory candidate only. Original v0.2 source retained. Run RUN_TESTS.ps1 in Windows PowerShell 5.1. Ten original fixtures unchanged. v0.3 accepts only flat ASCII JSON string policies without escapes or duplicate keys. No service, execution or production authorization. C# compilation/runtime not tested by builder.

Intent tests: run RUN_INTENT.ps1 in fresh directory. Linux report uses supplied AC report, not fresh C# execution. IR08 probes invalid database path only. Synthetic effects only.

Recovery: run RUN_RECOVERY.ps1 on Windows. Synthetic SQLite only. Local Linux test used supplied AC report. Initial harness failure retained: instrumentation was applied before bridge verification; corrected before rerun.
