import { html } from 'lit';

const meta = {
  title: 'Wave 1/Radio Button',
  component: 'ods-radio-button',
};
export default meta;

export const Example = () => html`
  <ods-radio-button checked>Selected</ods-radio-button> <ods-radio-button>Unselected</ods-radio-button>
`;
