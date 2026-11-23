import { html } from 'lit';

const meta = {
  title: 'Wave 1/Radio Group',
  component: 'ods-radio-group',
};
export default meta;

export const Example = () => html`
  <ods-radio-group legend="Plan" name="plan"><ods-radio-button value="s">Small</ods-radio-button><ods-radio-button value="l" checked>Large</ods-radio-button></ods-radio-group>
`;
