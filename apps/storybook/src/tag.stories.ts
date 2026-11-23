import { html } from 'lit';

const meta = {
  title: 'Wave 1/Tags',
  component: 'ods-tag',
};
export default meta;

export const Example = () => html`
  <ods-tag>Label</ods-tag> <ods-tag variant="accent">Label</ods-tag>
`;
