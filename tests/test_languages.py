"""Las traducciones deben seguir al método y distribuirse con cada adaptación."""

import hashlib
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build

SRC = build.ROOT / "src"
SOURCES = (SRC / "core.md", SRC / "filosofico.md")


def read(path):
    return path.read_text(encoding="utf-8")


def rows(code):
    """Return [(ID, Spanish text, translation)] from a language file."""
    return re.findall(r"^\| `(\w+)` \| (.+?) \| (.+?) \|$", read(SRC / f"i18n/{code}.md"), re.M)


class Languages(unittest.TestCase):
    def test_declared_languages_match_files(self):
        self.assertEqual({path.stem for path in (SRC / "i18n").glob("*.md")}, set(build.LANGUAGES))
        core = read(SRC / "core.md")
        self.assertEqual(re.findall(r"^<!-- i18n:(inicio|fin) -->$", core, re.M), ["inicio", "fin"])
        block = core.split("<!-- i18n:inicio -->")[1].split("<!-- i18n:fin -->")[0]
        for code in build.LANGUAGES:
            self.assertIn(f"`{code}`", block)
            self.assertIn(f"`idioma={code}`", read(build.ROOT / "README.md"))

    def test_translations_are_up_to_date(self):
        digest = hashlib.sha256(b"".join(path.read_bytes() for path in SOURCES)).hexdigest()[:12]
        for code in build.LANGUAGES:
            with self.subTest(code):
                header = read(SRC / f"i18n/{code}.md").splitlines()[0]
                self.assertIn(f" idioma={code} ", header)
                self.assertIn(f"fuente-sha256={digest} ", header,
                              f"revisa la traducción y pon fuente-sha256={digest}")

    def test_same_labels_taken_from_the_method(self):
        method = re.sub(r"<!-- i18n:inicio -->.*?<!-- i18n:fin -->", "",
                        "\n".join(map(read, SOURCES)), flags=re.S)
        reference = [(key, es) for key, es, _ in rows(build.LANGUAGES[0])]
        self.assertEqual(len(dict(reference)), len(reference))
        for code in build.LANGUAGES:
            self.assertEqual([(key, es) for key, es, _ in rows(code)], reference)
        for key, es in reference:
            with self.subTest(key):
                self.assertIn(es, method)

    def test_no_label_of_the_method_is_missing(self):
        core, philosophical = map(read, SOURCES)
        known = {es for _, es, _ in rows(build.LANGUAGES[0])}

        def section(text, title):
            return text.split(f"\n## {title}\n")[1].split("\n## ")[0]

        bold = r"^(?:-|\d+\.) \*\*(.+?):?\*\*"
        groups = {
            "enfoques": (3, re.findall(bold, section(core, "Selección automática del enfoque"), re.M)),
            "profundidad": (3, re.findall(bold, section(core, "Profundidad e idioma"), re.M)),
            "capas": (6, re.findall(bold, section(philosophical, "Seis capas"), re.M)),
            "solidez": (5, re.findall(bold, section(philosophical, "Solidez"), re.M)),
            "catálogo": (19, re.findall(r"^\d+\. ([^.,:]+)",
                                        section(philosophical, "Diecinueve entradas del catálogo filosófico"), re.M)),
        }
        for name, (count, labels) in groups.items():
            with self.subTest(name):
                self.assertEqual(len(labels), count)
                self.assertEqual(set(labels) - known, set())

    def test_every_adaptation_includes_the_languages(self):
        outputs = build.render()
        for code in build.LANGUAGES:
            text = read(SRC / f"i18n/{code}.md").strip()
            for path in outputs:
                if path.endswith("SKILL.md") and "/skills/" in "/" + path:
                    root = path.removesuffix("SKILL.md")
                    self.assertEqual(outputs[f"{root}references/i18n/{code}.md"].strip(), text)
                    self.assertIn(f"(references/i18n/{code}.md)", outputs[path])
            for path in ("prompts/auditor-filosofico.md", "prompts/auditor-filosofico-le-chat.md",
                         "prompts/auditor-filosofico-perplexity.md"):
                self.assertIn(text, outputs[path])


if __name__ == "__main__":
    unittest.main()
