// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=47890-9815
// source=packages/components/src/components/radio-group/radio-group.tsx
// component=ods-radio-group
import figma from 'figma'

const instance = figma.selectedInstance

const legend = instance.getString("Title Text")

export default {
  example: figma.code`<ods-radio-group legend="${legend}"></ods-radio-group>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-radio-group",
}
