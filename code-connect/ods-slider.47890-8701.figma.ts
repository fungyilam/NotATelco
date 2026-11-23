// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=47890-8701
// source=packages/components/src/components/slider/slider.tsx
// component=ods-slider
import figma from 'figma'

const instance = figma.selectedInstance

const min = instance.getString("Min")
const max = instance.getString("Max")

export default {
  example: figma.code`<ods-slider min="${min}" max="${max}"></ods-slider>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-slider",
}
