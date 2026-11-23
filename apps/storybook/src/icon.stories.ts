import { html } from 'lit';

const meta = {
  title: 'Foundations/Icon',
  component: 'ods-icon',
};
export default meta;

export const Example = () => html`
  <ods-icon name="check" label="Check"></ods-icon> <ods-icon name="search" label="Search"></ods-icon> <ods-icon name="sparkle" label="Sparkle"></ods-icon>
`;
