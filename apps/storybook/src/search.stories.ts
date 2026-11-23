import { html } from 'lit';

const meta = {
  title: 'Wave 3/Search',
  component: 'ods-search',
};
export default meta;

export const Example = () => html`
  <ods-search label="Search" placeholder="Search" helper-text="Helper text"></ods-search>
`;
