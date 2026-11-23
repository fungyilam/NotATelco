import { html } from 'lit';

const meta = {
  title: 'Wave 2/Popover',
  component: 'ods-popover',
};
export default meta;

export const Example = () => html`
  <ods-popover heading="Data"><ods-button slot="trigger" variant="outline" size="small">Open</ods-button><p>Usage this month is within the plan.</p></ods-popover>
`;
