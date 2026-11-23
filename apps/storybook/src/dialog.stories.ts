import { html } from 'lit';

const meta = {
  title: 'Wave 2/Dialog',
  component: 'ods-dialog',
};
export default meta;

export const Example = () => html`
  <ods-dialog open heading="Dialog"><p>Review the details before you continue.</p><ods-button slot="footer">Confirm</ods-button></ods-dialog>
`;
