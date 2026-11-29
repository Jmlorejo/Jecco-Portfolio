# Jecco Reyes — Portfolio

A responsive personal portfolio for Jecco Reyes, built with Flask, Jinja templates, CSS, and lightweight JavaScript. The content is based on the supplied résumé and highlights experience in technical support, customer service, content moderation, and production.

## Run locally

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open `http://localhost:5001`.

## Update the GitHub Pages site

The Flask app serves the editable templates. GitHub Pages serves the pre-rendered files in `docs/`. Regenerate the static site after changing the portfolio content or templates:

```powershell
python generate_static.py
```

The GitHub Actions workflow generates the static site and deploys it to GitHub Pages whenever changes are pushed to `main`. You can also trigger a deployment manually from the repository's Actions tab.

## Project layout

- `app.py` — portfolio content and Flask routes.
- `templates/` — page layout and section templates.
- `static/css/portfolio.css` — responsive visual design and motion.
- `static/js/portfolio.js` — role typing animation and accessible scroll reveals.
- `static/jecco-reyes-profile.png` — profile portrait.
- `static/Jecco_Reyes_Resume.pdf` — downloadable résumé.
- `generate_static.py` — exports the site into `docs/` for GitHub Pages.
