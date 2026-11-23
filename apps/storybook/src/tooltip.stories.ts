import { html } from 'lit';

const meta = {
  title: 'Wave 2/Tooltip',
  component: 'ods-tooltip',
};
export default meta;

export const Example = () => html`
  <ods-tooltip text="Saved to your account"><ods-button variant="secondary" size="small">Hover</ods-button></ods-tooltip>
`;
