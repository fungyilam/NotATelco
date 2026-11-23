// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=79372-134
// source=packages/components/src/components/loading-spinner/loading-spinner.tsx
// component=ods-loading-spinner
import figma from 'figma'

const instance = figma.selectedInstance

const label = instance.getString("Label Text")

export default {
  example: figma.code`<ods-loading-spinner label="${label}"></ods-loading-spinner>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-loading-spinner",
  metadata: { nestable: true },
}
