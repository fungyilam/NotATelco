// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=47894-6398
// source=packages/components/src/components/popover/popover.tsx
// component=ods-popover
import figma from 'figma'

const instance = figma.selectedInstance

const heading = instance.getString("Label")
const text = instance.getString("Text")

export default {
  example: figma.code`<ods-popover heading="${heading}">${text}</ods-popover>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-popover",
}
