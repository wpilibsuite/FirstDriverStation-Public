"""Show a Driver Station resource key in every available language."""

import argparse
from pathlib import Path
from xml.etree import ElementTree


def lookup(path, key):
    for entry in ElementTree.parse(path).findall("data"):
        if entry.get("name") == key:
            return entry.findtext("value")
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("key", help="Case-sensitive resource name, e.g. Panel_Settings")
    args = parser.parse_args()

    folder = Path(__file__).resolve().parent
    files = [folder / "Lang.resx", *sorted(folder.glob("Lang.*.resx"))]
    results = []
    for path in files:
        language = "en" if path.name == "Lang.resx" else path.stem.split(".", 1)[1]
        try:
            value = lookup(path, args.key)
        except (OSError, ElementTree.ParseError) as error:
            parser.error(f"Could not read {path.name}: {error}")
        results.append((language, value))

    if all(value is None for _, value in results):
        parser.error(f"Unknown resource key {args.key!r}. Check the spelling and case.")

    width = max(len(language) for language, _ in results)
    for language, value in results:
        print(f"{language:<{width}}  {value if value is not None else '<missing>'}")


if __name__ == "__main__":
    main()
