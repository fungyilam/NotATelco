import { html } from 'lit';

const meta = {
  title: 'Wave 3/Tabs',
  component: 'ods-tabs',
};
export default meta;

export const Example = () => html`
  <ods-tabs><ods-tab slot="tab">Overview</ods-tab><ods-tab slot="tab">Usage</ods-tab><ods-tab-panel>Account overview</ods-tab-panel><ods-tab-panel>Data usage</ods-tab-panel></ods-tabs>
`;
