// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=18836-11566
// source=packages/components/src/components/rating-stars/rating-stars.tsx
// component=ods-rating-stars
import figma from 'figma'

const instance = figma.selectedInstance

const label = instance.getString("Label")
const value = instance.getEnum("Stars", {
  "1": 1,
  "2": 2,
  "3": 3,
  "4": 4,
  "5": 5,
})

export default {
  example: figma.code`<ods-rating-stars readonly label="${label}" value="${value}"></ods-rating-stars>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-rating-stars-static",
}
