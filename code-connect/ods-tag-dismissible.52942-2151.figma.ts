// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=52942-2151
// source=packages/components/src/components/tag/tag.tsx
// component=ods-tag
import figma from 'figma'

const instance = figma.selectedInstance

const variant = instance.getEnum("Type", {
  "Basic": "neutral",
  "Subtle": "neutral",
  "Strong": "accent",
})
const label = instance.getString("Label")

export default {
  example: figma.code`<ods-tag variant="${variant}">${label}</ods-tag>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-tag-dismissible",
  metadata: { nestable: true },
}
