// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=65727-10377
// source=packages/components/src/components/checkbox/checkbox.tsx
// component=ods-checkbox
import figma from 'figma'

const instance = figma.selectedInstance

const checked = instance.getEnum("Selected", {
  "Unselected": false,
  "Selected": true,
  "Indeterminate": false,
})
const disabled = instance.getEnum("Disabled", {
  "True": true,
  "False": false,
})

export default {
  example: figma.code`<ods-checkbox checked="${checked}" disabled="${disabled}"></ods-checkbox>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-checkbox-icon",
  metadata: { nestable: true },
}
