// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=47892-5553
// source=packages/components/src/components/text-area/text-area.tsx
// component=ods-text-area
import figma from 'figma'

const instance = figma.selectedInstance

const label = instance.getString("Label Text")
const value = instance.getString("Input Text")
const disabled = instance.getEnum("Disabled", {
  "True": true,
  "False": false,
})
const required = instance.getBoolean("Show Asterisk")

export default {
  example: figma.code`<ods-text-area label="${label}" value="${value}" disabled="${disabled}" required="${required}"></ods-text-area>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-text-area",
}
