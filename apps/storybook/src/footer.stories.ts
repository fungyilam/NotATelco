import { html } from 'lit';

const meta = {
  title: 'Wave 3/Footer',
  component: 'ods-footer',
};
export default meta;

export const Example = () => html`
  <ods-footer legal="Deutsche Telekom"><div><strong>Products</strong><p>Mobile</p><p>Internet</p></div><div><strong>Support</strong><p>Contact</p></div></ods-footer>
`;
