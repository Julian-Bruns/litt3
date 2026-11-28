# Litt common-cover research

[Start with the handoff](Research/STATE.md). [Theorem index](Theorems/README.md) · [Controls and boundaries](Research/CONTROLS.md)

## Look up a result

```sh
python3 scripts/research_workspace.py resume
python3 scripts/research_workspace.py lookup "relative prym" --both
python3 scripts/research_workspace.py lookup "affine degree" --routes
python3 scripts/research_workspace.py show field_intersection_and_the_relative_prym
python3 scripts/research_workspace.py proof field_intersection_and_the_relative_prym --outline
```

Lookup reads the local registry and short public archive index. `--archive` searches only the published library. Open a hit's link or fetch its statement with `show --archive` and its proof with `proof --archive`, passing the listed path or its ID. These commands fetch only the selected file. The archive index uses filenames and points to a pinned revision.

`--routes` searches the compact control and case notes. The previous local route files and computation store were deleted during cleanup. Some older experiments survive only in the notes or in public history, as indicated by their links.

Use `validate`, `links`, and `index --check` to check the local registry and files. The original public library and Lean formalizations are on [the repository’s main branch](https://github.com/Julian-Bruns/litt3/tree/main).
