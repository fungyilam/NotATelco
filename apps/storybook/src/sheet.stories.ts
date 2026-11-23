import { html } from 'lit';

const meta = {
  title: 'Wave 2/Sheet',
  component: 'ods-sheet',
};
export default meta;

export const Example = () => html`
  <ods-sheet open heading="Sheet"><p>Review the details before you continue.</p><ods-button slot="footer">Confirm</ods-button></ods-sheet>
`;
