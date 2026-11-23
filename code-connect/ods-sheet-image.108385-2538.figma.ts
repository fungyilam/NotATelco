// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=108385-2538
// source=packages/components/src/components/sheet/sheet.tsx
// component=ods-sheet
import figma from 'figma'

const instance = figma.selectedInstance

const content = instance.getSlot("Content Slot")

export default {
  example: figma.code`<ods-sheet open="true">${content}</ods-sheet>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-sheet-image",
}
