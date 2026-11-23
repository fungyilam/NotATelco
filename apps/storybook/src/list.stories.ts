import { html } from 'lit';

const meta = {
  title: 'Wave 3/List',
  component: 'ods-list',
};
export default meta;

export const Example = () => html`
  <ods-list><ods-list-row heading="Invoices" overline="March"></ods-list-row><ods-list-row heading="Devices" meta="2"></ods-list-row></ods-list>
`;
