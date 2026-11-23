import { html } from 'lit';

const meta = {
  title: 'Wave 2/Alerts & Notifications',
  component: 'ods-alert',
};
export default meta;

export const Example = () => html`
  <ods-alert heading="Alerts & Notifications" variant="info"><p>Something needs your attention.</p></ods-alert>
`;
