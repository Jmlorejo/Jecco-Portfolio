"""Generate static HTML for GitHub Pages from the Flask templates.

Usage:
    python generate_static.py

This script starts the Flask app in test mode, fetches the root endpoint (and any
additional endpoints if needed) and writes the resulting HTML to the `docs/`
directory.  Committing the contents of `docs/` updates the GitHub Pages site.
"""

import os
import shutil

from app import app


def write_file(filename: str, content: str) -> None:
    path = os.path.join(os.getcwd(), "docs", filename)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    content = "\n".join(line.rstrip() for line in content.splitlines()) + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


if __name__ == "__main__":
    with app.test_client() as client:
        # fetch index and write to docs/index.html
        resp = client.get("/")
        if resp.status_code == 200:
            content = resp.data.decode("utf-8")
            # Use paths relative to the GitHub Pages project root.
            content = content.replace('="/static/', '="static/')
            content = content.replace('href="/resume"', 'href="static/Jecco_Reyes_Resume.pdf"')
            write_file("index.html", content)
            print("Wrote docs/index.html")
        else:
            raise RuntimeError(f"Failed to render /, status {resp.status_code}")

        # optionally render sections if you want separate files
        sections = ["work", "about", "experience", "skills", "education"]
        for sec in sections:
            resp = client.get(f"/section/{sec}")
            if resp.status_code == 200:
                write_file(f"{sec}.html", resp.data.decode("utf-8"))
                print(f"Wrote docs/{sec}.html")
            else:
                raise RuntimeError(f"Failed to render section {sec}, status {resp.status_code}")

    # Copy static files
    if os.path.exists('static'):
        shutil.copytree('static', 'docs/static', dirs_exist_ok=True)
        print("Copied static/ to docs/static/")
