import { html } from 'lit';

const meta = {
  title: 'Wave 1/Badge',
  component: 'ods-badge',
};
export default meta;

export const Example = () => html`
  <ods-badge>3</ods-badge> <ods-badge variant="accent">3</ods-badge>
`;
