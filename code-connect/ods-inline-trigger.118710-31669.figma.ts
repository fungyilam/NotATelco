// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=118710-31669
// source=packages/components/src/components/inline-trigger/inline-trigger.tsx
// component=ods-inline-trigger
import figma from 'figma'

const instance = figma.selectedInstance

const label = instance.getString("Label")

export default {
  example: figma.code`<ods-inline-trigger label="${label}"></ods-inline-trigger>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-inline-trigger",
}
