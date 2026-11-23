import { html } from 'lit';

const meta = {
  title: 'Wave 2/Accordion Item',
  component: 'ods-accordion-item',
};
export default meta;

export const Example = () => html`
  <ods-accordion-item heading="Part" open>Hidden until opened.</ods-accordion-item>
`;
