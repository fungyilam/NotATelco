import { html } from 'lit';

const meta = {
  title: 'Wave 3/Global Header',
  component: 'ods-global-header',
};
export default meta;

export const Example = () => html`
  <ods-global-header><a href="#plans">Plans</a><a href="#help">Help</a><ods-button slot="actions" size="small">Login</ods-button></ods-global-header>
`;
