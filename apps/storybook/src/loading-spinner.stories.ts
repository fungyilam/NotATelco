import { html } from 'lit';

const meta = {
  title: 'Wave 2/Loading Spinner',
  component: 'ods-loading-spinner',
};
export default meta;

export const Example = () => html`
  <ods-loading-spinner></ods-loading-spinner> <ods-loading-spinner size="small"></ods-loading-spinner>
`;
