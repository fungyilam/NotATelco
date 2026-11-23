import { html } from 'lit';

const meta = {
  title: 'Wave 4/Carousel Timer',
  component: 'ods-carousel-timer',
};
export default meta;

export const Example = () => html`
  <div style="width:240px"><ods-carousel-timer duration="4000"></ods-carousel-timer></div>
`;
