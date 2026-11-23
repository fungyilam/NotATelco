// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=53416-419
// source=packages/components/src/components/list-row/list-row.tsx
// component=ods-list-row
import figma from 'figma'

const instance = figma.selectedInstance

const heading = instance.getString("Label Title")
const meta = instance.getString("Label Text")

export default {
  example: figma.code`<ods-list-row heading="${heading}" meta="${meta}"></ods-list-row>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-list-row-controls",
  metadata: { nestable: true },
}
