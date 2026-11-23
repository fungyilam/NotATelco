import { html } from 'lit';

const meta = {
  title: 'Wave 2/Non-modal Dialog',
  component: 'ods-non-modal-dialog',
};
export default meta;

export const Example = () => html`
  <ods-non-modal-dialog open heading="Non-modal Dialog"><p>Review the details before you continue.</p><ods-button slot="footer">Confirm</ods-button></ods-non-modal-dialog>
`;
