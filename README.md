# ODS OneID web components

Web components for the ODS OneID library. The visual and API source of truth is the Figma file [ODS OneID Web Components](https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components). Where [Scale](https://github.com/telekom/scale) already implements the interaction (`@telekom/scale-components` 3.0.0-beta.162), that behavior is the reference and the component is restyled to the Figma variants. Components Scale does not ship are specified only by Figma.

This repository does not vendor Scale and does not depend on `@telekom-ods/*` packages from the public npm registry.

## Packages

- `packages/tokens` — CSS variables. Figma names such as `colours/basic/accent` become `--ods-colours-basic-accent`.
- `packages/icons` — SVG icons used by the components.
- `packages/components` — Stencil custom elements prefixed with `ods-`.
- `apps/storybook` — one story per component, including the button variant matrix.

The component inventory, Scale counterpart, and Figma page id are in [docs/component-map.md](docs/component-map.md).

## License and brand

Code in this repository is under the Mozilla Public License 2.0. See [LICENSE](LICENSE).

Magenta, TeleNeo Var, the logo, the global header, and the footer are Deutsche Telekom brand assets. They are included so this internal library can match the ODS Figma file. They are not licensed here for open-source or commercial use outside Deutsche Telekom. TeleNeo Var is not bundled. The type stack names that family and falls back to a system sans until you add the font files locally.

Set `data-ods-brand="neutral"` on an ancestor to swap the accent for a neutral theme when the Telekom brand must not be shown.

## Scripts

```bash
pnpm install
pnpm build:components
pnpm storybook
```

`pnpm build` builds the components and the static Storybook.

Load the tokens before the components:

```html
<link rel="stylesheet" href="path/to/tokens.css" />
<script type="module">
  import { defineCustomElements } from '@ods/components/loader';
  defineCustomElements();
</script>
<ods-button variant="primary">Button</ods-button>
```

Color schemes: set `data-ods-scheme="light"` or `data-ods-scheme="dark"` on `<html>`. If neither is set, the tokens follow `prefers-color-scheme`.
