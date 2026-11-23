import { html } from 'lit';

const meta = {
  title: 'Wave 2/Icon Button XSmall',
  component: 'ods-icon-button',
};
export default meta;

export const Example = () => html`
  <ods-icon-button label="Close"></ods-icon-button> <ods-icon-button label="Add" variant="primary"><ods-icon name="plus"></ods-icon></ods-icon-button>
`;
