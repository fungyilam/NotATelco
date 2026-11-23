import { html } from 'lit';

const meta = {
  title: 'Wave 2/Skeleton Loading',
  component: 'ods-skeleton',
};
export default meta;

export const Example = () => html`
  <div style="width:240px;display:grid;gap:8px"><ods-skeleton variant="circle"></ods-skeleton><ods-skeleton></ods-skeleton><ods-skeleton variant="rect"></ods-skeleton></div>
`;
