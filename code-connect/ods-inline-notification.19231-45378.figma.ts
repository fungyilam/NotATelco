// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=19231-45378
// source=packages/components/src/components/alert/alert.tsx
// component=ods-alert
import figma from 'figma'

const instance = figma.selectedInstance

const variant = instance.getEnum("Mode", {
  "Error": "error",
  "Warning": "warning",
  "Success": "success",
  "Informative": "info",
})
const heading = instance.getString("Title")
const text = instance.getString("Text")

export default {
  example: figma.code`<ods-alert open="true" variant="${variant}" heading="${heading}">${text}</ods-alert>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-alert-inline",
}
