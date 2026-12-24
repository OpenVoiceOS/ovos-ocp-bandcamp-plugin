"""Compare the tables and examples in the pages with the source files.

It reads the files as text or as an AST. It does not import the package.
"""
import ast
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "ovos_ocp_bandcamp_plugin"

source = (PACKAGE / "__init__.py").read_text(encoding="utf-8")
config_tree = ast.parse((PACKAGE / "config.py").read_text(encoding="utf-8"))
project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
python_page = (ROOT / "docs" / "python.md").read_text(encoding="utf-8")
extraction_page = (ROOT / "docs" / "stream-extraction.md").read_text(encoding="utf-8")
readme = (ROOT / "README.md").read_text(encoding="utf-8")

errors = []


def compare(what, documented, actual):
    print(f"{what}: pages {documented!r}, source {actual!r}")
    if documented != actual:
        errors.append(what)


def row(member):
    match = re.search(rf"^\| `{re.escape(member)}` \| (.*) \|$", python_page, re.M)
    return match.group(1) if match else None


cls = next(n for n in ast.parse(source).body
           if isinstance(n, ast.ClassDef) and n.name == "OCPBandcampExtractor")
methods = {n.name: n for n in cls.body if isinstance(n, ast.FunctionDef)}

signatures = {}
for name, node in methods.items():
    if name == "__init__":
        continue
    if name == "supported_seis":
        signatures[name] = name
        continue
    args = [a.arg for a in node.args.args if a.arg not in ("self", "cls")]
    defaults = [ast.literal_eval(d) for d in node.args.defaults]
    for offset, default in enumerate(defaults, start=len(args) - len(defaults)):
        args[offset] = f"{args[offset]}={default!r}"
    signatures[name] = f"{name}({', '.join(args)})"
documented_members = re.findall(r"^\| `(\w+(?:\([^`]*\))?)` \|", python_page, re.M)
compare("class members", sorted(documented_members), sorted(signatures.values()))

seis = next(ast.literal_eval(n.value) for n in ast.walk(methods["supported_seis"])
            if isinstance(n, ast.Return))
compare("supported_seis", row("supported_seis"), f"`{str(seis).replace(chr(39), chr(34))}`")

domain = next(n.left.value for n in ast.walk(methods["is_bandcamp"])
              if isinstance(n, ast.Compare))
compare("domain in validate_uri row", re.findall(r"`([^`]+)`", row("validate_uri(uri)"))[1:],
        [*seis, domain])
compare("domain in is_bandcamp row", re.findall(r"`([^`]+)`", row("is_bandcamp(url)")),
        ["True", domain, "False"])

renames = re.findall(r'data\["(\w+)"\] = data\.pop\("(\w+)"\)', source)
compare("renamed key", re.findall(r"renames its `(\w+)` key to `(\w+)`", extraction_page),
        [(old, new) for new, old in renames])

reads = re.findall(r"self\.settings(?:\[|\.)", source)
compare("reads of self.settings", [], reads)

config = next(ast.literal_eval(n.value) for n in config_tree.body if isinstance(n, ast.Assign))
documented_config = re.search(r"`OCPBandcampExtractorConfig` is `(.*)`", python_page).group(1)
compare("config value", documented_config, str(config).replace("'", '"'))

actual_entry_points = sorted(
    (group, name, target.split(":")[1])
    for group, entries in project["entry-points"].items()
    for name, target in entries.items())
documented_entry_points = sorted(
    re.findall(r"^\| `(opm\.[\w.]+)` \| `([\w.-]+)` \| `(\w+)` \|$", python_page, re.M))
compare("entry points", documented_entry_points, actual_entry_points)

compare("install name", re.findall(r"uv pip install --prerelease=allow (\S+)", readme),
        [project["name"]])

tests = ast.parse((ROOT / "test" / "test_extractor.py").read_text(encoding="utf-8"))
asserted = {}
for node in ast.walk(tests):
    if (isinstance(node, ast.Call) and getattr(node.func, "attr", "") in ("assertTrue", "assertFalse")
            and isinstance(node.args[0], ast.Call) and node.args[0].func.attr == "validate_uri"):
        asserted[node.args[0].args[0].value] = str(node.func.attr == "assertTrue")
examples = re.findall(r'validate_uri\("([^"]+)"\)\)  # (True|False)', readme + python_page)
compare("validate_uri examples", examples, [(uri, asserted.get(uri)) for uri, _ in examples])

if errors:
    print("differences:", ", ".join(errors))
    sys.exit(1)
print("no differences")
