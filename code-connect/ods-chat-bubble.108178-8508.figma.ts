// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=108178-8508
// source=packages/components/src/components/chat-bubble/chat-bubble.tsx
// component=ods-chat-bubble
import figma from 'figma'

const instance = figma.selectedInstance

const variant = instance.getEnum("Variant", {
  "Incoming": "incoming",
  "Outgoing": "outgoing",
})
const text = instance.getString("Helper Text")

export default {
  example: figma.code`<ods-chat-bubble variant="${variant}">${text}</ods-chat-bubble>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-chat-bubble",
}
