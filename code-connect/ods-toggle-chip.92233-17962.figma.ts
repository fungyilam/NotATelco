// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=92233-17962
// source=packages/components/src/components/chip/chip.tsx
// component=ods-chip
import figma from 'figma'

const instance = figma.selectedInstance

const selected = instance.getEnum("Selected", {
  "True": true,
  "False": false,
})
const label = instance.getString("Label")

export default {
  example: figma.code`<ods-chip selected="${selected}">${label}</ods-chip>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-chip-toggle",
  metadata: { nestable: true },
}
