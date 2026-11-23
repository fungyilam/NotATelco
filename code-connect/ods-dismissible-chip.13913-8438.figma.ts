// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=13913-8438
// source=packages/components/src/components/chip/chip.tsx
// component=ods-chip
import figma from 'figma'

const instance = figma.selectedInstance

const label = instance.getString("Label")

export default {
  example: figma.code`<ods-chip>${label}</ods-chip>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-chip-dismissible",
  metadata: { nestable: true },
}
