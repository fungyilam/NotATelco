import { html } from 'lit';

const meta = {
  title: 'Wave 3/Inline Search',
  component: 'ods-inline-search',
};
export default meta;

export const Example = () => html`
  <ods-inline-search label="Inline Search" placeholder="Search" helper-text="Helper text"></ods-inline-search>
`;
