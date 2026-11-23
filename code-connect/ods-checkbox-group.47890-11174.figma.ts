// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=47890-11174
// source=packages/components/src/components/checkbox-group/checkbox-group.tsx
// component=ods-checkbox-group
import figma from 'figma'

const instance = figma.selectedInstance

const legend = instance.getString("Title Text")

export default {
  example: figma.code`<ods-checkbox-group legend="${legend}"></ods-checkbox-group>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-checkbox-group",
}
