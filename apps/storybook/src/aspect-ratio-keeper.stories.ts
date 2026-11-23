import { html } from 'lit';

const meta = {
  title: 'Wave 4/Aspect Ratio Keeper',
  component: 'ods-aspect-ratio-keeper',
};
export default meta;

export const Example = () => html`
  <div style="width:320px"><ods-aspect-ratio-keeper ratio="16 / 9"></ods-aspect-ratio-keeper></div>
`;
