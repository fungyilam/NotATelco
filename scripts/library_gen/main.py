import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from common import ROOT, write_map
from wave1 import register as wave1
from wave2 import register as wave2
from wave3 import register as wave3
from wave4 import register as wave4
from wave5 import register as wave5

GALLERY = """<!DOCTYPE html>
<html lang="en" data-ods-scheme="light">
  <head>
    <meta charset="utf-8" />
    <title>ODS OneID</title>
    <link rel="stylesheet" href="/build/ods.css" />
    <script type="module" src="/build/ods.esm.js"></script>
  </head>
  <body>
    <main>
      <h1>ODS OneID</h1>
      <p>Primary button, large, standard. Accent #e20074, height 64, pill radius.</p>
      <p>
        <ods-button>Button</ods-button>
        <ods-button variant="secondary">Secondary</ods-button>
        <ods-button variant="outline">Outline</ods-button>
        <ods-button variant="subtle">Subtle</ods-button>
        <ods-button variant="ghost">Ghost</ods-button>
      </p>
      <p>
        <ods-button size="small">Small</ods-button>
        <ods-button loading>Loading</ods-button>
        <ods-button disabled>Disabled</ods-button>
        <ods-button button-type="icon-only" aria-label="Add"><ods-icon name="plus"></ods-icon></ods-button>
      </p>
      <ods-text-field label="Text field" placeholder="Enter text" helper-text="Helper text"></ods-text-field>
    </main>
  </body>
</html>
"""


def main():
    wave1()
    wave2()
    wave3()
    wave4()
    wave5()
    write_map()
    index = ROOT / "packages/components/src/index.html"
    index.write_text(GALLERY)
    print("generated", "components")


if __name__ == "__main__":
    main()
