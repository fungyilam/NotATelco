// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=74825-10254
// source=packages/components/src/components/file-upload/file-upload.tsx
// component=ods-file-upload
import figma from 'figma'

const instance = figma.selectedInstance

const label = instance.getString("Title")

export default {
  example: figma.code`<ods-file-upload label="${label}"></ods-file-upload>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-file-upload-box",
}
