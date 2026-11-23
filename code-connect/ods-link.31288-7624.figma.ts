// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=31288-7624
// source=packages/components/src/components/link/link.tsx
// component=ods-link
import figma from 'figma'

const instance = figma.selectedInstance

const variant = instance.getEnum("Type", {
  "Primary": "primary",
  "Secondary": "secondary",
})
const label = instance.getString("Label")

export default {
  example: figma.code`<ods-link variant="${variant}">${label}</ods-link>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-link",
  metadata: { nestable: true },
}
