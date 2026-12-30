"""Check the published archive without loading datasets or running analyses."""

import base64
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = sorted((ROOT / "notebooks").glob("*.ipynb"))


def notebook(path):
    return json.loads(path.read_text(encoding="utf-8"))


def markdown(path):
    if path.suffix == ".ipynb":
        return "\n".join(
            "".join(cell["source"])
            for cell in notebook(path)["cells"]
            if cell["cell_type"] == "markdown"
        )
    return path.read_text(encoding="utf-8")


class RepositoryTests(unittest.TestCase):
    def test_notebooks(self):
        self.assertEqual(len(NOTEBOOKS), 6)
        for path in NOTEBOOKS:
            with self.subTest(path=path.name):
                cells = notebook(path)["cells"]
                code = [cell for cell in cells if cell["cell_type"] == "code"]
                self.assertEqual(code[0]["id"], "project-paths")
                self.assertTrue(any(cell["outputs"] for cell in code))

    def test_python_syntax(self):
        for path in (ROOT / "src/python").rglob("*.py"):
            compile(path.read_bytes(), str(path), "exec")
        for path in NOTEBOOKS:
            doc = notebook(path)
            if doc["metadata"]["kernelspec"]["language"] == "python":
                for cell in doc["cells"]:
                    if cell["cell_type"] == "code":
                        compile("".join(cell["source"]), f"{path}#{cell['id']}", "exec")

    def test_local_links(self):
        pages = [ROOT / "README.md", ROOT / "data/README.md", *NOTEBOOKS]
        for folder in ("docs", "results"):
            pages.extend((ROOT / folder).rglob("*.md"))
        for page in pages:
            for link in re.findall(r"\]\(([^)]+)\)", markdown(page)):
                if "://" in link:
                    continue
                with self.subTest(page=page.name, link=link):
                    name, _, anchor = link.partition("#")
                    target = (page.parent / name).resolve() if name else page
                    self.assertIn(ROOT, target.parents)
                    self.assertTrue(target.exists())
                    if anchor:
                        headings = re.findall(r"^#+ (.+)$", markdown(target), re.M)
                        slugs = [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                                 for h in headings]
                        self.assertIn(anchor, slugs)

    def test_network_gallery_matches_notebook(self):
        doc = notebook(ROOT / "notebooks/04_dynamic_bayesian_networks.ipynb")
        images = [
            base64.b64decode("".join(output["data"]["image/png"]))
            for cell in doc["cells"]
            for output in cell.get("outputs", [])
            if "image/png" in output.get("data", {})
        ]
        gallery = ROOT / "results/dbn/README.md"
        links = re.findall(r"!\[[^\]]+\]\(([^)]+)\)", markdown(gallery))
        self.assertEqual(len(images), 22)
        self.assertEqual(len(links), len(images))
        for link, image in zip(links, images):
            with self.subTest(image=link):
                self.assertTrue((gallery.parent / link).read_bytes() == image)


if __name__ == "__main__":
    unittest.main()
