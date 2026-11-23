// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=40702-5331
// source=packages/components/src/components/dialog/dialog.tsx
// component=ods-dialog
import figma from 'figma'

const instance = figma.selectedInstance

const heading = instance.getString("Header Text")
const text = instance.getString("Body Text")

export default {
  example: figma.code`<ods-dialog open="true" heading="${heading}">${text}</ods-dialog>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-dialog",
}
