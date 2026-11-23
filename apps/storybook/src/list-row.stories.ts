import { html } from 'lit';

const meta = {
  title: 'Wave 3/List Row',
  component: 'ods-list-row',
};
export default meta;

export const Example = () => html`
  <ods-list-row overline="Mobile" heading="MagentaMobil" meta="Active" href="#plan"></ods-list-row>
`;
