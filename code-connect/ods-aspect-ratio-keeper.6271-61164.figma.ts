// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=6271-61164
// source=packages/components/src/components/aspect-ratio-keeper/aspect-ratio-keeper.tsx
// component=ods-aspect-ratio-keeper
import figma from 'figma'

const instance = figma.selectedInstance

const ratio = instance.getEnum("Aspect Ratio", {
  "9:16": "9 / 16",
  "1:2": "1 / 2",
  "2:3": "2 / 3",
  "4:5": "4 / 5",
  "1:1": "1 / 1",
  "5:4": "5 / 4",
  "4:3": "4 / 3",
  "3:2": "3 / 2",
  "16:9": "16 / 9",
  "2:1": "2 / 1",
  "3:1": "3 / 1",
})

export default {
  example: figma.code`<ods-aspect-ratio-keeper ratio="${ratio}"></ods-aspect-ratio-keeper>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-aspect-ratio-keeper",
}
