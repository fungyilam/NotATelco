import { html } from 'lit';

const meta = {
  title: 'Wave 1/Slider',
  component: 'ods-slider',
};
export default meta;

export const Example = () => html`
  <div style="width:320px"><ods-slider label="Volume" value="40"></ods-slider></div>
`;
