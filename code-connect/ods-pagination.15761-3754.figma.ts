// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=15761-3754
// source=packages/components/src/components/pagination/pagination.tsx
// component=ods-pagination
import figma from 'figma'

const instance = figma.selectedInstance

const pages = instance.getEnum("Total Pages", {
  "2": 2,
  "3": 3,
  "4": 4,
  "5": 5,
  "6": 6,
  "7+": 7,
})

export default {
  example: figma.code`<ods-pagination pages="${pages}"></ods-pagination>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-pagination",
}
