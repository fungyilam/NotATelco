// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=6220-150582
// source=packages/components/src/components/support-message/support-message.tsx
// component=ods-support-message
import figma from 'figma'

const instance = figma.selectedInstance

const variant = instance.getEnum("Mode", {
  "Informative": "info",
  "Error": "error",
  "Success": "success",
})
const heading = instance.getString("Helper Text")

export default {
  example: figma.code`<ods-support-message variant="${variant}" heading="${heading}"></ods-support-message>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-support-message",
  metadata: { nestable: true },
}
