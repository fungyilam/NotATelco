// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=52946-8287
// source=packages/components/src/components/card-anchored-image/card-anchored-image.tsx
// component=ods-card-anchored-image
import figma from 'figma'

const instance = figma.selectedInstance

const heading = instance.getString("Heading")
const description = instance.getString("Label")

export default {
  example: figma.code`<ods-card-anchored-image heading="${heading}" description="${description}"></ods-card-anchored-image>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-card-anchored-image",
}
