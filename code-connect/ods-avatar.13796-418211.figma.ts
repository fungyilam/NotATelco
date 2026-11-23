// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=13796-418211
// source=packages/components/src/components/avatar/avatar.tsx
// component=ods-avatar
import figma from 'figma'

const instance = figma.selectedInstance

const size = instance.getEnum("Size", {
  "Large": "large",
  "Medium": "medium",
  "Small": "small",
})

export default {
  example: figma.code`<ods-avatar size="${size}"></ods-avatar>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-avatar",
  metadata: { nestable: true },
}
