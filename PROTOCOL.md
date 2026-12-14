# Review protocol for 1605.06102v2

Public edition of the first-pass protocol. The decision rules below are selected excerpts from the original records. Codes C1, C2 and so on refer to the original tests. S0 denotes a presentation issue, S1 a local calculation issue and V5 the later critique. Conditions describe planned tests, not outcomes. File names refer to the original analysis. The replay in this package uses saved summaries. [Source fingerprints](SOURCES.json) identify the original files and revisions.

Compare relative power at redshift zero, within 2.5 percentage points for amplitudes and a factor of 1.3 for crossing location. Separate the primary common grid from the native-grid diagnostic.

## PROTOCOL.md (2026-12-08)

SHA-256 `516b2c33a5edfdad464fdceab987600c5336b9385b5fe1cbe0688fe3030f9011`

~~~text
- **Build.** Fails: all checks `not_checked` (environment), no finding.
- **C1.** Both within 0.1 %: `reproduced`. hi_class without the scalar field differs: code-era mismatch, investigate (no finding). alpha-hat_B = 0 differs while the no-field run agrees: S0 note at most (the figure shows that curve on zero).
- **C2.** All plateaus, end values and crossings within tolerance: `reproduced`. A miss on a single quantity within 2x tolerance: S0 note (reading or fiducial). Systematic misses beyond that: `not reproduced` under this fiducial; no S1 from this plan before a second-fiducial addendum, because the paper does not state its parameters.
- **C3.** All three patterns found: `reproduced`; otherwise S0 (code does not implement the stated parameterisation).
~~~

## PROTOCOL-AMENDMENT-1.md (2026-12-08)

SHA-256 `a1b0ec9018d4a9f3922d6fd97a2eabbdf18446dc621c8bf3e5d831206838179f`

~~~text
- The relative deviation is evaluated only on reference k values inside the common support of both spectra; nothing is extrapolated.
- A requested k (the low-k plateau at `k_low_h_Mpc` or k = 1 h/Mpc) outside that common support: that comparison `not_checked`, no severity.
- R0 (stock CLASS LCDM) missing: every C2 comparison `not_checked`. (C1 already marked missing runs `not_run`.)
~~~

## PROTOCOL-AMENDMENT-2.md (2026-12-09)

SHA-256 `a0116f447a3b86d23229ec8628bd919587feeed8111c698efc2bb44b66357e84`

See the original revision fingerprint in SOURCES.json. No additional decision rule is quoted here.

## PROTOCOL-AMENDMENT-3.md (2026-12-09)

SHA-256 `6da9a4fbe1e9c76cec1fb2edee417c9e919e91fa961e43048f13e1079ca1e09c`

See the original revision fingerprint in SOURCES.json. No additional decision rule is quoted here.
