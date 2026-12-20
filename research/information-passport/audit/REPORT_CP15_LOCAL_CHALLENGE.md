# CP-15 Local Challenge report

Date: 2026-09-27. Separately authored local behavioral checks, not an independent external certification.

The original CP-14 copy anomaly is intentionally reproduced only on unchanged CP-14. On CP-15, direct shallow/deep copy, nested deep copy, every available pickle protocol, nested serialization, direct reduction and state extraction are denied with stable contract errors. The suite also checks non-destructive failure, live-capability reservation, normal release after garbage collection, source enrollment after rejection, empty bare instance handling, derived class inheritance, and concurrent denial. A shallow copy of an *outer container* preserves the same policy reference by design.

The private in-process admin object remains readable via `vars(policy)`; this is classified as an explicit boundary, not a protection claim. No cross-process or production verification was run. See test log for actual results.
