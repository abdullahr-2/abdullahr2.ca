from pathlib import Path
from shutil import copytree

from app import app


def build():
    root = Path(__file__).resolve().parent
    output = root / "dist"
    output.mkdir(exist_ok=True)

    routes = {
        "/": "index.html",
        "/projects": "projects.html",
        "/resume": "resume.html",
        "/resume-download.pdf": "resume-download.pdf",
    }
    header_rules = []
    with app.test_client() as client:
        for route, filename in routes.items():
            response = client.get(route)
            if response.status_code != 200:
                raise RuntimeError(f"Could not build {route}: HTTP {response.status_code}")
            (output / filename).write_bytes(response.data)
            disposition = response.headers.get("Content-Disposition")
            if disposition:
                header_rules.append(f"{route}\n  Content-Disposition: {disposition}\n")

    (output / "_headers").write_text("\n".join(header_rules), encoding="utf-8", newline="\n")
    copytree(app.static_folder, output / "static", dirs_exist_ok=True)


if __name__ == "__main__":
    build()
