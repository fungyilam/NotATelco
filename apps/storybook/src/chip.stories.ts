import { html } from 'lit';

const meta = {
  title: 'Wave 1/Chips',
  component: 'ods-chip',
};
export default meta;

export const Example = () => html`
  <ods-chip>Filter</ods-chip> <ods-chip variant="accent">Filter</ods-chip>
`;
