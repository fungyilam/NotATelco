// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=65666-2033
// source=packages/components/src/components/input-stepper/input-stepper.tsx
// component=ods-input-stepper
import figma from 'figma'

const instance = figma.selectedInstance

const value = instance.getString("Value")
const disabled = instance.getEnum("Disabled", {
  "True": true,
  "False": false,
})

export default {
  example: figma.code`<ods-input-stepper value="${value}" disabled="${disabled}"></ods-input-stepper>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-input-stepper",
}
