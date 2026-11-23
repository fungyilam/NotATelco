import { html } from 'lit';

export default {
  title: 'Wave 1/Button',
  component: 'ods-button',
  args: {
    variant: 'primary',
    size: 'large',
    textWrap: false,
    buttonType: 'standard',
    loading: false,
    disabled: false,
    label: 'Button',
  },
  argTypes: {
    variant: { control: 'select', options: ['primary', 'secondary', 'outline', 'subtle', 'ghost'] },
    size: { control: 'inline-radio', options: ['large', 'small'] },
    buttonType: { control: 'inline-radio', options: ['standard', 'icon-only'] },
  },
};

export const Playground = (args) => html`
  <ods-button
    variant=${args.variant}
    size=${args.size}
    button-type=${args.buttonType}
    ?text-wrap=${args.textWrap}
    ?loading=${args.loading}
    ?disabled=${args.disabled}
  >${args.buttonType === 'icon-only' ? html`<ods-icon name="plus"></ods-icon>` : args.label}</ods-button>
`;

const variants = ['primary', 'secondary', 'outline', 'subtle', 'ghost'];
const sizes = ['large', 'small'];

export const Matrix = () => html`
  <div class="sb-matrix">
    ${sizes.map((size) => html`
      <section>
        <h3>${size}</h3>
        ${variants.map((variant) => html`
          <p>
            <ods-button variant=${variant} size=${size}>${variant}</ods-button>
            <ods-button variant=${variant} size=${size} loading>Loading</ods-button>
            <ods-button variant=${variant} size=${size} disabled>Disabled</ods-button>
            <ods-button variant=${variant} size=${size} button-type="icon-only" aria-label=${variant}><ods-icon name="plus"></ods-icon></ods-button>
          </p>
        `)}
      </section>
    `)}
    <ods-button text-wrap style="max-width:508px">A wrapping label stays inside the 508px text-wrap measure from the button set.</ods-button>
  </div>
`;
