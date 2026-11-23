// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=17568-19467
// source=packages/components/src/components/rating-stars/rating-stars.tsx
// component=ods-rating-stars
import figma from 'figma'

const instance = figma.selectedInstance

const label = instance.getString("Rating Label")
const readonly = instance.getEnum("Read Only", {
  "True": true,
  "False": false,
})

export default {
  example: figma.code`<ods-rating-stars label="${label}" readonly="${readonly}"></ods-rating-stars>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-rating-stars-interactive",
}
