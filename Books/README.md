# Building the papers

The [contents](../Theorems/README.md) link to the PDFs. To rebuild with Python 3.10 or later and Tectonic, run the following at the project root. The first run may download TeX packages and fonts.

~~~sh
python3 Books/build.py towers
python3 Books/build.py
~~~

The first command builds one paper. The second builds the collection, one paper at a time. Use `--tex-only` for standalone LaTeX in `tmp/pdfs/`. The compiled papers go to `Papers/`.

The [catalogue](catalog.json) gives the order of the sections, the main results and the direct dependencies of each proof. Each result has one statement and one proof in matching subject folders. For a paper we include the full dependency closure once, putting results from earlier subjects in appendices. The supplementary arguments and the programs for the computations are included where used.

Run `python3 Books/index.py` after changing the catalogue. It rebuilds the subject indexes and rejects circular dependencies between subjects. Use `--check` to compare them without writing. These checks concern the organization of the arguments. The mathematical claims are research notes and have not been independently verified.
