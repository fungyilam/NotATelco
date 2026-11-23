// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=60631-10232
// source=packages/components/src/components/combobox/combobox.tsx
// component=ods-combobox
import figma from 'figma'

const instance = figma.selectedInstance

const label = instance.getString("Label")
const value = instance.getString("Input Text")
const disabled = instance.getEnum("Disabled", {
  "True": true,
  "False": false,
})

export default {
  example: figma.code`<ods-combobox label="${label}" value="${value}" disabled="${disabled}"></ods-combobox>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-combobox",
}
