import { html } from 'lit';

const meta = {
  title: 'Wave 3/Breadcrumb',
  component: 'ods-breadcrumb',
};
export default meta;

export const Example = () => html`
  <ods-breadcrumb><a href="#home">Home</a><a href="#account">Account</a><span aria-current="page">Bills</span></ods-breadcrumb>
`;
