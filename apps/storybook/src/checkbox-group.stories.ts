import { html } from 'lit';

const meta = {
  title: 'Wave 1/Checkbox Group',
  component: 'ods-checkbox-group',
};
export default meta;

export const Example = () => html`
  <ods-checkbox-group legend="Topics"><ods-checkbox>Design</ods-checkbox><ods-checkbox checked>Code</ods-checkbox></ods-checkbox-group>
`;
