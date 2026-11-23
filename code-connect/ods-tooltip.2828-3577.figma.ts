// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=2828-3577
// source=packages/components/src/components/tooltip/tooltip.tsx
// component=ods-tooltip
import figma from 'figma'

const instance = figma.selectedInstance

const text = instance.getString("Label")

export default {
  example: figma.code`<ods-tooltip text="${text}"></ods-tooltip>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-tooltip",
  metadata: { nestable: true },
}
