// url=https://www.figma.com/design/pQcBROu4UWBDifpES5GIPM/--ODS-OneID-Web-Components?node-id=70153-119
// source=packages/components/src/components/ai-prompts/ai-prompts.tsx
// component=ods-ai-prompts
import figma from 'figma'

const instance = figma.selectedInstance

const label = instance.getString("Title")

export default {
  example: figma.code`<ods-ai-prompts label="${label}"></ods-ai-prompts>`,
  imports: ["import { defineCustomElements } from '@ods/components/loader';"],
  id: "ods-ai-prompts",
}
