import { html } from 'lit';

const meta = {
  title: 'Wave 2/Accordion',
  component: 'ods-accordion',
};
export default meta;

export const Example = () => html`
  <div style="width:420px"><ods-accordion><ods-accordion-item heading="Documents" open>Contracts and invoices.</ods-accordion-item><ods-accordion-item heading="Devices">Phones on this account.</ods-accordion-item></ods-accordion></div>
`;
