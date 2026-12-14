# hi_class | Evidence and limits

[Reviewed preprint 1605.06102v2](https://arxiv.org/abs/1605.06102v2) · [Journal record](https://doi.org/10.1088/1475-7516/2017/08/019) · [Source versions, input URLs and checksums](SOURCES.json)

Both reductions use a common adapted Planck 2013 cosmology and shared physical solvers. One read rasterized curves and one read vector paths. For braiding amplitudes 0.625, 1.25, 1.875 and 2.5 the relative changes at k = 1 h/Mpc are 2.77%, 5.93%, 9.62% and 14.08%. The lower anchor is outside the shared support. The first build stalled before testing the claims. Journal wording and corrections remain unverified.

## Source comparisons and saved results

In Fig. 2, lower right, the four high anchors and four crossings agree. The common grid does not support the four checks at 1.2 × 10⁻⁵ h/Mpc. The primary count is eight passes, four unavailable. The separate native-grid diagnostic passed twelve of twelve with a maximum low-anchor difference of 0.092 percentage points. In the control runs the maximum difference from CLASS 2.4.5 was 0.0027%, below 0.1%. This comparison used the released propto_omega mapping. The arXiv v2 text describing suppression at small wavenumber refers to small scales, although the corresponding wavelengths are long.

## What the code checks

Recover four high-wavenumber deviations and check each recorded crossing against its figure tolerance. Run `python3 reproduce.py` from the extracted directory. The script verifies [values.json](values.json) before use. Its success covers these calculations only. The saved summaries are derived from the review, so this is not an independent analysis of raw observations. All other comparisons are documentary here.

[Original method excerpts](METHOD.md) · [Decision rules](PROTOCOL.md) · [Recorded review resources](PROVENANCE.json)

The DOI identifies the journal article. Version equivalence and absence of corrections are not assumed. Absolute power accuracy, microwave background panels and the full model family remain outside the checked scope.
