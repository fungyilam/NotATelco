// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=47892-1834
// source=packages/components/src/components/code-input/code-input.tsx
// component=ods-code-input
import figma from 'figma'

const instance = figma.selectedInstance

const length = instance.getEnum("Number of Inputs", {
  "4": 4,
  "5": 5,
  "6": 6,
})

export default {
  example: figma.code`<ods-code-input length="${length}"></ods-code-input>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-code-input",
}
