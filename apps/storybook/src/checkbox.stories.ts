import { html } from 'lit';

const meta = {
  title: 'Wave 1/Checkbox',
  component: 'ods-checkbox',
};
export default meta;

export const Example = () => html`
  <ods-checkbox checked>Selected</ods-checkbox> <ods-checkbox>Unselected</ods-checkbox>
`;
