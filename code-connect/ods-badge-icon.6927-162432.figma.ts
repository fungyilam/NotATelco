// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=6927-162432
// source=packages/components/src/components/badge/badge.tsx
// component=ods-badge
import figma from 'figma'

const instance = figma.selectedInstance

const variant = instance.getEnum("Mode", {
  "Success": "success",
  "Error": "error",
})

export default {
  example: figma.code`<ods-badge variant="${variant}"></ods-badge>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-badge-icon",
  metadata: { nestable: true },
}
