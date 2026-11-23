// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=60635-6420
// source=packages/components/src/components/search/search.tsx
// component=ods-search
import figma from 'figma'

const instance = figma.selectedInstance

const disabled = instance.getEnum("Disabled", {
  "True": true,
  "False": false,
})

export default {
  example: figma.code`<ods-search disabled="${disabled}"></ods-search>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-search",
}
