# sepietta.github.io, industry edition

Personal site of Pedro Antonio Pérez-Ferrer, written for hiring managers in industry. English at the root, Spanish under `es/`.
Pages: home, work (seven projects as problem, approach, result), CV, publications.

## How it is built

All text lives in `build.py`. Each string that differs between languages is written as
`t("English", "Español")`. The script needs only Python 3.

    python3 build.py

It rewrites the eight HTML pages. Commit the result and push. GitHub Pages serves the files as they are
(`.nojekyll` turns Jekyll off).

## Common edits

- New publication: add an entry at the top of `PUBLICATIONS` in `build.py`.
- Manuscript accepted: move its entry from `IN_REVIEW` to `PUBLICATIONS` and add `year` and `doi`.
- New talk or poster: add a line to `TALKS`.
- New project on the work page: add an entry to `cases()`.
- Email or profile links: constants at the top of `build.py`.
- Photos: put a JPEG in `assets/img/` and reference it with `figure("name.jpg", alt, caption)`.
- Colors and type: `assets/style.css`, variables at the top.

## CV as PDF

`cv.html` and `es/cv.html` are the single source of the general CV. The two PDFs in `assets/` are those
pages printed with the print stylesheet. After editing the CV, rebuild and regenerate them:

    python3 build.py
    python3 -m http.server 8000 &
    google-chrome --headless=new --no-pdf-header-footer --print-to-pdf=assets/PedroPerezFerrer_CV.pdf http://localhost:8000/cv.html
    google-chrome --headless=new --no-pdf-header-footer --print-to-pdf=assets/PedroPerezFerrer_CV_es.pdf http://localhost:8000/es/cv.html

Printing the page from any browser and saving as PDF gives the same result.

## Credits

- Fonts: Barlow and Barlow Condensed, under the SIL Open Font License, served from `assets/fonts/`.
- Figures from published articles keep their reference and license in the caption.
