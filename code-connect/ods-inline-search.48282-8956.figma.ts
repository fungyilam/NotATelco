// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=48282-8956
// source=packages/components/src/components/inline-search/inline-search.tsx
// component=ods-inline-search
import figma from 'figma'

const instance = figma.selectedInstance

const label = instance.getString("Label Text")
const value = instance.getString("Input Text")
const disabled = instance.getEnum("Disabled", {
  "True": true,
  "False": false,
})

export default {
  example: figma.code`<ods-inline-search label="${label}" value="${value}" disabled="${disabled}"></ods-inline-search>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-inline-search",
}
