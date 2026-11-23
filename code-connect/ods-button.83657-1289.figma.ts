// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=83657-1289
// source=packages/components/src/components/button/button.tsx
// component=ods-button
import figma from 'figma'

const instance = figma.selectedInstance

const variant = instance.getEnum("Variant", {
  "Primary": "primary",
  "Secondary": "secondary",
  "Outline": "outline",
  "Subtle": "subtle",
  "Ghost": "ghost",
})
const size = instance.getEnum("Size", {
  "Large": "large",
  "Small": "small",
})
const textWrap = instance.getEnum("Text Wrap", {
  "True": true,
  "False": false,
})
const buttonType = instance.getEnum("Button Type", {
  "Standard": "standard",
  "Icon Only": "icon-only",
})
const loading = instance.getEnum("Loading", {
  "True": true,
  "False": false,
})
const disabled = instance.getEnum("Disabled", {
  "True": true,
  "False": false,
})
const label = instance.getString("Label")

export default {
  example: figma.code`<ods-button variant="${variant}" size="${size}" text-wrap="${textWrap}" button-type="${buttonType}" loading="${loading}" disabled="${disabled}">${label}</ods-button>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-button",
  metadata: { nestable: true },
}
