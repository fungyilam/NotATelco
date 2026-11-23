// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=6653-2322
// source=packages/components/src/components/badge/badge.tsx
// component=ods-badge
import figma from 'figma'

const instance = figma.selectedInstance

const variant = instance.getEnum("Variant", {
  "Notification": "accent",
  "Neutral": "neutral",
})
const label = instance.getString("Notification Number")

export default {
  example: figma.code`<ods-badge variant="${variant}">${label}</ods-badge>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-badge-number",
  metadata: { nestable: true },
}
