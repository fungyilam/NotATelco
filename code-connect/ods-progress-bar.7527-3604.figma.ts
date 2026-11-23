// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=7527-3604
// source=packages/components/src/components/progress-bar/progress-bar.tsx
// component=ods-progress-bar
import figma from 'figma'

const instance = figma.selectedInstance

const label = instance.getString("Label Text")

export default {
  example: figma.code`<ods-progress-bar label="${label}"></ods-progress-bar>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-progress-bar",
}
