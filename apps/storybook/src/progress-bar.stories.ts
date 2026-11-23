import { html } from 'lit';

const meta = {
  title: 'Wave 2/Progress Bar',
  component: 'ods-progress-bar',
};
export default meta;

export const Example = () => html`
  <div style="width:320px"><ods-progress-bar value="65"></ods-progress-bar></div>
`;
