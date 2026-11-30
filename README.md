# Mutual Green energies on concentric circles: answers to three questions of Dubinin

Jingkun Zhang (张景焜), Independent Researcher; ORCID [0009-0002-5055-2527](https://orcid.org/0009-0002-5055-2527). AI research collaborators: Astra/Codex (initial proof strategy and candidate results) and ChatGPT (mathematical rederivation, equality analysis, numerical checks and manuscript preparation). Approved public research note v0.1; not peer reviewed. No claim of worldwide priority.

## Main results
For two concentric circles strictly inside a grounded annulus, the mutual Dirichlet Green energy is minimized by the regular polygon if directions are shared; equality is unique up to common rotation and relabeling. The exact value is given by a power-map rescaling. If directions vary independently, two antipodal clusters approach the exact infimum; for distinct points and N>=2 it is not attained. The staggered regular polygon proposal fails, including an explicit two-point counterexample. The logarithmic mutual energy has an analogous exact infimum. These address Dubinin (2023), §5 Problems 1–3, [DOI 10.4213/im9343e](https://doi.org/10.4213/im9343e), not Problems 4–6 or total signed energy.

## Files
- [Full research paper (PDF)](A01_Dubinin_mutual_energy_v0.1.pdf)
- [Complete reproducibility archive (ZIP)](A01_Dubinin_mutual_energy_v0.1.zip)
- [Proof companion](proof.md): analytic arguments and exact statements.
- [Verification program](verify_a01_annulus.py): standard-library numerical checks, not formal proof.
- [Artifact registry](ARTIFACTS.md): exact frozen paper and reproducibility ZIP checksums; both files verified byte-for-byte by SHA-256.
- [Chinese summary](README_CN.md) · [Licensing](LICENSE.md).

Run `python verify_a01_annulus.py` from this directory. Prior run: 315 random shared-angle comparisons, 21 covering identities, 21 clustering comparisons. The proof is analytic; no Lean or independent human referee verification. The frozen five-page PDF and ZIP contain the exact typeset manuscript, LaTeX, code, checks and manifest. Their historical pre-publication wording is retained byte-for-byte. The public proof record is not journal publication, global-priority certification or a new universal-optimality theorem. Version 0.1 is published on Zenodo: [10.5281/zenodo.24677734](https://doi.org/10.5281/zenodo.24677734). The record is an open software/reproducibility archive, not a peer-reviewed article.
