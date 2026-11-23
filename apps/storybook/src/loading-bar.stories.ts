import { html } from 'lit';

const meta = {
  title: 'Wave 2/Loading Bar',
  component: 'ods-loading-bar',
};
export default meta;

export const Example = () => html`
  <div style="width:320px;display:grid;gap:16px"><ods-loading-bar></ods-loading-bar><ods-loading-bar value="45"></ods-loading-bar></div>
`;
