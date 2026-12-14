# hi\_class: Horndeski in the Cosmic Linear Anisotropy Solving System

[1605.06102v2](https://arxiv.org/abs/1605.06102v2) · Review 0.1.0-rc2

**Reproduced in scope.** All four power curves pass the high-wavenumber and zero-crossing tests. Four long-wavelength points fall outside the shared grid.

**Limit:** The exact inputs behind Figure 2 remain unknown. The separate native-grid check cannot replace the original comparison.

## Checked scope

- hi\_class · Compare relative power at redshift zero, within 2.5 percentage points for amplitudes and a factor of 1.3 for crossing location. Separate the primary common grid from the native-grid diagnostic.

Not checked: Absolute power accuracy, microwave background panels and the full model family

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| review-1: Figure 2, lower right — At redshift zero the four relative matter power curves pass eight of eight available comparisons. Four of twelve checks were unavailable on the common grid. A separately planned native-grid check passed all twelve. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-2: Braiding parameter — The released implementation follows the tested parameter mapping. The two controls differ from the reference solver by at most 0.0027%. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-3: Scale terminology — The preprint calls small wavenumbers small scales. The suppression in this part of the figure occurs at long wavelengths. | source\_check | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude carried out the first check. Codex checked the selected results separately before comparison. Recorded model settings and usage appear in PROVENANCE.json.

Tools: Claude (first review); Codex (independent check and critique); Python. Human involvement: The project owner selected the scope and reviewed the scientific outcome.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later, standard library only. Recover four high-wavenumber deviations and check each recorded crossing against its figure tolerance. The full analysis and documentary observations are outside this replay.
