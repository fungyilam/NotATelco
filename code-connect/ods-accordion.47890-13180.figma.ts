// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=47890-13180
// source=packages/components/src/components/accordion-item/accordion-item.tsx
// component=ods-accordion-item
import figma from 'figma'

const instance = figma.selectedInstance

const heading = instance.getString("Header Text")
const open = instance.getEnum("Expanded", {
  "True": true,
  "False": false,
})
const content = instance.getSlot("Content Slot")

export default {
  example: figma.code`<ods-accordion-item heading="${heading}" open="${open}">${content}</ods-accordion-item>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-accordion-item",
  metadata: { nestable: true },
}
