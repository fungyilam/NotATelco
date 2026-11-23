// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=83682-1905
// source=packages/components/src/components/switch/switch.tsx
// component=ods-switch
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
  example: figma.code`<ods-switch checked="${checked}" disabled="${disabled}">${label}</ods-switch>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-switch",
  metadata: { nestable: true },
}
