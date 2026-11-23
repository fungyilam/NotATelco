import { html } from 'lit';

const meta = {
  title: 'Wave 1/Text Area',
  component: 'ods-text-area',
};
export default meta;

export const Example = () => html`
  <ods-text-area label="Text Area" placeholder="Write a message" helper-text="Helper text"></ods-text-area>
`;
