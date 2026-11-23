// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=18018-69005
// source=packages/components/src/components/floating-action-button/floating-action-button.tsx
// component=ods-floating-action-button
import figma from 'figma'

const instance = figma.selectedInstance

const label = instance.getString("Label")

export default {
  example: figma.code`<ods-floating-action-button label="${label}"></ods-floating-action-button>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-floating-action-button",
}
