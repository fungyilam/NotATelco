// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=65727-6100
// source=packages/components/src/components/radio-button/radio-button.tsx
// component=ods-radio-button
import figma from 'figma'

const instance = figma.selectedInstance

const checked = instance.getEnum("Selected", {
  "True": true,
  "False": false,
})
const disabled = instance.getEnum("Disabled", {
  "True": true,
  "False": false,
})
const label = instance.getString("Label")

export default {
  example: figma.code`<ods-radio-button checked="${checked}" disabled="${disabled}">${label}</ods-radio-button>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-radio-button",
  metadata: { nestable: true },
}
