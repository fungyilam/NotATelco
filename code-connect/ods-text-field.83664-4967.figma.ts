// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=83664-4967
// source=packages/components/src/components/text-field/text-field.tsx
// component=ods-text-field
import figma from 'figma'

const instance = figma.selectedInstance

const label = instance.getString("Label Text")
const placeholder = instance.getString("Placeholder Text")
const value = instance.getString("Input Text")
const disabled = instance.getEnum("Disabled", {
  "True": true,
  "False": false,
})
const required = instance.getBoolean("Show Asterisk")

export default {
  example: figma.code`<ods-text-field label="${label}" placeholder="${placeholder}" value="${value}" disabled="${disabled}" required="${required}"></ods-text-field>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-text-field",
}
