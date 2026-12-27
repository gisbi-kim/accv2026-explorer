# ACCV 2026 Paper Explorer

Browse **373 unique main-conference papers** from the [18th Asian Conference on Computer Vision](https://accv2026.org/), held December 14–18, 2026 in Osaka, Japan. Technical paper sessions ran December 16–18. All times are session windows in Japan Standard Time.

## Coverage

The [detailed programme](https://accv2026.org/conference-program/) contains 409 appearances across nine oral and three poster sessions. All 36 oral papers also appear in that afternoon's poster session. The explorer counts each paper once and displays the oral session for those 36 papers. All poster sessions run from 15:30 to 17:30 in the Event Hall on the third floor.

| Date | Oral | Poster only | Unique papers |
| --- | ---: | ---: | ---: |
| [December 16](https://accv2026.org/conference-program/#day-1) | 12 | 113 | 125 |
| [December 17](https://accv2026.org/conference-program/#day-2) | 12 | 113 | 125 |
| [December 18](https://accv2026.org/conference-program/#day-3) | 12 | 111 | 123 |
| **Total** | **36** | **337** | **373** |

The programme chairs report 1,308 submissions and 373 remaining acceptances (28.5%) as of November 18, 2026, in the official programme booklet, page 6. The [accepted-papers table](https://accv2026.org/accepted-papers/) lists 378 IDs. Five of those IDs (251, 367, 522, 659, 902) have no entry in the detailed programme and are excluded.

## Data and verification

The official web programme is labelled tentative. The December 27 snapshot uses its titles, author names, session windows, and paper and presentation IDs. It preserves the web programme's wording where the accepted-paper table or printed booklet differs. All 373 presentation IDs were checked against the booklet. Room assignments come from the overview on page 15. The four [awards and honorable mentions](https://accv2026.org/awards/) were matched to their scheduled papers by title.

`data.json` contains 1,555 author credits. The `id` field is the conference paper number, `code` is the session code, and `presentation` is the individual presentation ID. Each oral paper has an additional `poster` field for the second appearance. Links lead to the official session sections. The dataset excludes abstracts, full papers, workshops, demos, and tutorials.

## Rebuild and preview

With Python 3.10 or later, run these commands in the repository directory.

```sh
python -m pip install beautifulsoup4==4.14.3 requests==2.32.5
python build.py
python -m http.server 8000
```

Open [localhost:8000](http://localhost:8000/). If the conference site restricts automated requests, the builder also accepts local HTML copies of both public pages via `python build.py --programme program.html --accepted accepted.html`. Keep source downloads outside the published directory. The build checks for duplicate papers, verifies repeated oral entries against their poster listings, and validates all session and paper counts before writing the dataset.

## Using the explorer

[Open the explorer](https://gisbi-kim.github.io/accv2026-explorer/) · [All conferences](https://gisbi-kim.github.io/conference-explorers/) · [Trends](https://gisbi-kim.github.io/accv2026-explorer/#trends)

Use the search box to match every entered word across the public metadata. Choose a filter or select a name, session or chart bar to narrow the list. Copy link preserves the view and filters. Bookmarks are kept in this browser only. CSV exports all matching rows across pages.

The charts count distinct records per exact label. Names can have variants or refer to different people. Title terms are lowercased words with a common-word exclusion list. Counts reflect the indexed snapshot. They do not estimate acceptance rates.

The static frontend uses `index.html`, `style.css`, `app.js`, the APRL theme and mascot, and `data.json`. GitHub Pages serves the root of `main`. To verify a refresh, compare the total and session filters with the source, test search and bookmarks, and check that the row count of a filtered CSV matches the displayed total.
