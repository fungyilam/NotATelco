// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=118996-19021
// source=packages/components/src/components/card-container/card-container.tsx
// component=ods-card-container
import figma from 'figma'

const instance = figma.selectedInstance

const content = instance.getSlot("Content Slot")

export default {
  example: figma.code`<ods-card-container>${content}</ods-card-container>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-card-container",
}
