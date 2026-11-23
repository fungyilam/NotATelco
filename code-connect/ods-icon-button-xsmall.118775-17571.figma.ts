// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=118775-17571
// source=packages/components/src/components/icon-button/icon-button.tsx
// component=ods-icon-button
import figma from 'figma'

const instance = figma.selectedInstance

const disabled = instance.getEnum("Disabled", {
  "True": true,
  "False": false,
})

export default {
  example: figma.code`<ods-icon-button disabled="${disabled}"></ods-icon-button>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-icon-button",
  metadata: { nestable: true },
}
