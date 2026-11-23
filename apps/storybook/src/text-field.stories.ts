import { html } from 'lit';

const meta = {
  title: 'Wave 1/Text Field',
  component: 'ods-text-field',
};
export default meta;

export const Example = () => html`
  <ods-text-field label="Text Field" placeholder="Enter text" helper-text="Helper text"></ods-text-field>
`;
