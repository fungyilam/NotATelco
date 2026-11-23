import { html } from 'lit';

const meta = {
  title: 'Wave 1/Link',
  component: 'ods-link',
};
export default meta;

export const Example = () => html`
  <ods-link href="#example">Primary link</ods-link> <ods-link variant="secondary" href="#example">Secondary link</ods-link>
`;
