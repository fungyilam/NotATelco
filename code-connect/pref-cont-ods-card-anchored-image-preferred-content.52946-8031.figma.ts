// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=52946-8031
// source=packages/components/src/components/preferred-content/preferred-content.tsx
// component=ods-preferred-content
import figma from 'figma'

const instance = figma.selectedInstance

const heading = instance.getString("Data Label")
const description = instance.getString("Usage Label")

export default {
  example: figma.code`<ods-preferred-content heading="${heading}" description="${description}"></ods-preferred-content>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-preferred-content-card",
}
