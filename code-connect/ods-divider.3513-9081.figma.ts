// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=3513-9081
// source=packages/components/src/components/divider/divider.tsx
// component=ods-divider
import figma from 'figma'

const instance = figma.selectedInstance

const orientation = instance.getEnum("Variant", {
  "Horizontal": "horizontal",
  "Vertical": "vertical",
})

export default {
  example: figma.code`<ods-divider orientation="${orientation}"></ods-divider>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-divider",
  metadata: { nestable: true },
}
