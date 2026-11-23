import { html } from 'lit';

const meta = {
  title: 'Wave 1/Switch',
  component: 'ods-switch',
};
export default meta;

export const Example = () => html`
  <ods-switch checked>Selected</ods-switch> <ods-switch>Unselected</ods-switch>
`;
