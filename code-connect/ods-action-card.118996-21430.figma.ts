// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=118996-21430
// source=packages/components/src/components/card-action/card-action.tsx
// component=ods-card-action
import figma from 'figma'

const instance = figma.selectedInstance

const content = instance.getSlot("Content Slot")

export default {
  example: figma.code`<ods-card-action>${content}</ods-card-action>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-card-action",
}
