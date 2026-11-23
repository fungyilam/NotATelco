// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=68546-13740
// source=packages/components/src/components/global-header/global-header.tsx
// component=ods-global-header
import figma from 'figma'

const instance = figma.selectedInstance

const label = instance.getString("Application Name")

export default {
  example: figma.code`<ods-global-header label="${label}"></ods-global-header>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-global-header-standard",
}
