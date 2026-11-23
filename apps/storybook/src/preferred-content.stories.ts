import { html } from 'lit';

const meta = {
  title: 'Wave 4/Preferred Content',
  component: 'ods-preferred-content',
};
export default meta;

export const Example = () => html`
  <ods-preferred-content><ods-button slot="action" size="small">See offer</ods-button></ods-preferred-content>
`;
