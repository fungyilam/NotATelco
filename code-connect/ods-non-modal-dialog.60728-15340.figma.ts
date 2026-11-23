// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=60728-15340
// source=packages/components/src/components/non-modal-dialog/non-modal-dialog.tsx
// component=ods-non-modal-dialog
import figma from 'figma'

const instance = figma.selectedInstance

const heading = instance.getString("Header Text")
const text = instance.getString("Body Text")

export default {
  example: figma.code`<ods-non-modal-dialog open="true" heading="${heading}">${text}</ods-non-modal-dialog>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-non-modal-dialog",
}
