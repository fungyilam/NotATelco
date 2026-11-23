import { html } from 'lit';

const meta = {
  title: 'Wave 2/Support Message',
  component: 'ods-support-message',
};
export default meta;

export const Example = () => html`
  <ods-support-message heading="Support Message" variant="info"><p>Something needs your attention.</p></ods-support-message>
`;
