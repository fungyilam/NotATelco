// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=60543-23957
// source=packages/components/src/components/dropdown-select/dropdown-select.tsx
// component=ods-dropdown-select
import figma from 'figma'

const instance = figma.selectedInstance

const label = instance.getString("Label")
const value = instance.getString("Selected Value")
const disabled = instance.getEnum("Disabled", {
  "True": true,
  "False": false,
})

export default {
  example: figma.code`<ods-dropdown-select label="${label}" value="${value}" disabled="${disabled}"></ods-dropdown-select>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-dropdown-select",
}
