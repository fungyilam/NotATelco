// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=49292-45602
// source=packages/components/src/components/carousel-navigation/carousel-navigation.tsx
// component=ods-carousel-navigation
import figma from 'figma'

const instance = figma.selectedInstance

const count = instance.getEnum("Dots", {
  "3": 3,
  "4": 4,
  "5": 5,
  "6": 6,
  "7": 7,
})

export default {
  example: figma.code`<ods-carousel-navigation count="${count}"></ods-carousel-navigation>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-carousel-navigation",
}
