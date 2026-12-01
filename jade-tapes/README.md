# JADE tape overview page

A page that shows the run coverage, overlaps and centre-of-mass energies of the
JADE data tapes (`JADnnn/fileNNN`, record 26999).

The scan of the tapes, the SQLite database `jade_tapes.sqlite` and the script
that writes the JADE dataset records (`manage_jade_data records`) are in
`datacatalog/` of the JADE software (https://github.com/andriish/JADE); see its
`README.md`. The database is not kept in this repository.

- `viz/extract.py <db> <out dir>`: writes `summary.json` and `runs.json` for
  `viz/jade-runs.html` from the database.
- `viz/jade-runs.html`: the page; it loads the two JSON files from its own
  directory.

Typical use:

    python3 viz/extract.py /path/to/JADE/datacatalog/jade_tapes.sqlite viz
    python3 -m http.server -d viz    # then open http://localhost:8000/jade-runs.html
