# Contributing

Thanks for looking. This is a curated list of tools, libraries, datasets and resources for BIM, architecture and engineering: open BIM and IFC, Blender, CAD and code-CAD, computational design, simulation, reality capture, and AI for all of it. Add one by sending a pull request that adds a single row to `sources/projects.csv`, or by opening the [new entry form](../../issues/new?template=suggest_project.md). Licence, language, last commit and canonical address are read from the GitHub API, so you only supply the entry and an honest caveat.

## What gets in

- **Open source or source-available projects that people in AEC would actually use**, or research code that is the reference for a method (such as a dataset or a paper's implementation).
- **A real repository.** It must contain the thing it describes, with a README. An empty repository, a one-line stub or a link to a download page is not listed.
- **A caveat you would say to a colleague.** What is it not good for? What does it need installed? What does it change? What catches people out: age, licence, scope, language, what runs locally?
- **A description that says what it does**, in plain words, from the project's own README rather than from marketing.
- **Say if you work on it.** Entries by their authors are welcome and are labelled "Maintained by us" or "Maintained by the author".

## What does not

- Repositories that exist to sell or redirect downloads of commercial software, such as "free download" pages for Grasshopper, Vectorworks or Allplan. There are many; they are not listed.
- Closed-source products with only a marketing repository.
- Tools with no code, no README, or that only wrap a generic database or search.
- Near-duplicates and forks that add nothing. If several projects overlap, list the ones that differ in scope, licence or maintenance, and say how.
- Claims with no way to check them. If a project publishes tool counts, accuracy or speed figures, say they are the author's own.

## Rows

`name,kind,url,category,what_it_does,caveat,licence_note`

- `kind` is `github` for a repository (use the canonical `https://github.com/owner/repo` address, with no trailing slash) or `link` for a standard, site, community or documentation page.
- `category` must be one of the categories in `scripts/refresh.py`.
- `licence_note` is optional, and only used when GitHub cannot detect a licence and you can state it from the licence file.
- Keep the description and caveat under 330 characters, with no `|` and no line breaks. Do not use marketing words ("powerful", "cutting-edge", "seamless"): `scripts/validate.py` rejects them.

Do not edit the generated table in `README.md` by hand. Run:

```bash
GITHUB_TOKEN=<token> python3 scripts/refresh.py     # verifies every entry and regenerates the table
python3 scripts/validate.py                         # checks entries, index and README agree
python3 -m unittest discover -s tests
```

and commit the results. A repository that has been renamed fails validation until its row uses the new address.

## House rules

- **Honest over impressive.** Say what is untested, approximate or a judgment call. We have not run most of what is listed, and the list says so.
- **Sources.** Where a figure or claim comes from somewhere, link it.
- **No confidential material.** Nothing from a real client project.
- **Licence.** By contributing you agree your work is released under the list's licence (CC BY 4.0, see `LICENSE`).

Questions are welcome as issues. See also the [code of conduct](CODE_OF_CONDUCT.md).
