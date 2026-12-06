# PRR15A-R1–R5 — idle process termination and orphan lock

2026-12-06. Operator reports isolated copy from pinned PRR14E archive, state and ledger copied from pinned evidence. Baseline R3 18/18 named checks PASS, reference and lab export/state/ledger correspondence and unchanged data.

Initial termination script safely stopped because WindowsApps Python intermediary and real Python interpreter both matched launcher arguments. R4B revalidated process tree and distinct listener ownership, forced termination of the isolated lab tree only, confirmed lab port closed, reference HTTP export available, both instances' state and ledger pins unchanged. Lock existed before and after. This is an idle forced process termination, not power loss or interrupted write.

R5: matching lab Python processes absent; orphan lock contents PID 4032. Restart with unchanged lock failed, exit code 1, traceback FileExistsError at exclusive lock.open('x') in start_reviewer.py line 22. Conservative refusal observed; stale lock recognition and automatic recovery absent in this observed path, operator-readable diagnostic inadequate. REL-05 confirmed for tested scenario. No claim of general concurrent-start safety. Next: check both data pins, lock identity and absence of lab processes and original lock owner; preserve orphan lock by rename within lab only, then restart and reconcile. No automatic deletion, no code modification. Interrupted writes, missing files, malformed ledger and replay remain separate tests.

Operator-reported results, not independent reproduction. CFC FROZEN; M6 HOLD; CP15 NOT_CONNECTED; Reviewer Release HOLD. No merge.
