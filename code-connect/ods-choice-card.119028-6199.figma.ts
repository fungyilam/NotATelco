// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=119028-6199
// source=packages/components/src/components/card-choice/card-choice.tsx
// component=ods-card-choice
import figma from 'figma'

const instance = figma.selectedInstance

const selected = instance.getEnum("Selected", {
  "True": true,
  "False": false,
})
const content = instance.getSlot("Slot")

export default {
  example: figma.code`<ods-card-choice selected="${selected}">${content}</ods-card-choice>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-card-choice",
}
