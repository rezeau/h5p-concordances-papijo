# H5P.ConcordancesPapiJo 1.2.1

- Extends optional Display all sets on one page to learner-selected answer mode: Select word uses aggregate presentation; Type word stays sequential.
- Retry returns to mode selection and supports switching modes. Partial/completed aggregate attempts restore quietly.
- Default remains false. Fixed modes, typed hints, spelling warnings, scoring, parent APIs, dependencies and saved-state schemas are unchanged.
- A retained hidden true flag in an existing learner-choice activity now takes effect for Select word. Incompatible sequential dropdown snapshots are safely rejected; no migration is required. Typed snapshots retain their existing compatibility domains.
- Automated acceptance: 172 passed, 0 failed, 3 skipped. User-reported Firefox/CLI acceptance: all four tests passed. WordPress manual acceptance: all three tests passed; installed distribution integrity and existing activity/state preservation confirmed.

Built with the established release/build_release.py procedure and the unchanged accepted dependency snapshot. Publication approved. Official H5P package validation passed: Core API 1.28, 10 libraries, no errors or informational messages.

Package: `release/1.2.1/H5P.ConcordancesPapiJo-1.2.1.h5p`

Size: 856,522 bytes

SHA-256: `1560951cb4ee7cc188c6a5a615274ae61842c4a71e86c608b7c79c354ce431a6`
