from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMPONENTS = ROOT / "packages/components/src/components"
STORIES = ROOT / "apps/storybook/src"
DOCS = ROOT / "docs"

COMPONENTS_META = []


def emit(folder, class_name, tag, imports, body, css, story, meta):
    tsx = (
        imports.strip()
        + "\n\n@Component({\n  tag: '"
        + tag
        + "',\n  styleUrl: '"
        + folder
        + ".css',\n  shadow: true,"
        + ("\n  formAssociated: true," if meta.get("form") else "")
        + "\n})\nexport class "
        + class_name
        + " {\n"
        + body.rstrip()
        + "\n}\n"
    )
    folder_path = COMPONENTS / folder
    folder_path.mkdir(parents=True, exist_ok=True)
    (folder_path / f"{folder}.tsx").write_text(tsx)
    stylesheet = '@import "../../styles/base.css";\n' + css.strip() + "\n"
    (folder_path / f"{folder}.css").write_text(stylesheet)
    STORIES.mkdir(parents=True, exist_ok=True)
    (STORIES / f"{folder}.stories.ts").write_text(story)
    COMPONENTS_META.append(meta)


def story(title, tag, body, args=None):
    arg_block = ""
    if args:
        arg_block = args
    return (
        "import { html } from 'lit';\n\n"
        f"const meta = {{\n  title: '{title}',\n  component: '{tag}',\n{arg_block}}};\n"
        "export default meta;\n\n"
        f"export const Example = () => html`\n  {body}\n`;\n"
    )


def write_map():
    DOCS.mkdir(parents=True, exist_ok=True)
    lines = [
        "# ODS component map",
        "",
        "Figma file: `pQcBROu4UWBDifpES5GIPM` (--ODS-OneID-Web-Components).",
        "Scale column is the behavior reference from `@telekom/scale-components` 3.0.0-beta.162. `none` means the component is specified only by Figma.",
        "",
        "| Figma page | Page id | Custom element | Scale counterpart | Wave | Status |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for meta in COMPONENTS_META:
        if meta.get("internal"):
            continue
        lines.append(
            f"| {meta['figma']} | `{meta['page']}` | `{meta['tag']}` | {meta['scale']} | {meta['wave']} | implemented |"
        )
    lines.append("")
    lines.append("Supporting elements: `ods-icon`, `ods-accordion-item`, `ods-tab`, `ods-tab-panel`. They are parts of the components above, not separate Figma pages.")
    lines.append("")
    (DOCS / "component-map.md").write_text("\n".join(lines))
