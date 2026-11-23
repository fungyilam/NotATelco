from common import emit, story

MPL = "/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */\n"

FOCUSABLE = """
button, a, input, textarea, select, [role="switch"], [role="slider"] {
  font: inherit;
}
"""


def register():
    emit(
        "button",
        "OdsButton",
        "ods-button",
        MPL + "import { Component, Prop, h, Host } from '@stencil/core';",
        """
  /** Primary, secondary, outline, subtle, or ghost. */
  @Prop({ reflect: true }) variant: 'primary' | 'secondary' | 'outline' | 'subtle' | 'ghost' = 'primary';
  /** Large is 64px tall. Small is 48px tall. */
  @Prop({ reflect: true }) size: 'large' | 'small' = 'large';
  /** Text Wrap axis from the ODS button set. */
  @Prop({ reflect: true }) textWrap = false;
  /** Standard keeps the label. Icon only is a square control. */
  @Prop({ reflect: true }) buttonType: 'standard' | 'icon-only' = 'standard';
  @Prop({ reflect: true }) loading = false;
  @Prop({ reflect: true }) disabled = false;
  @Prop() type: 'button' | 'submit' | 'reset' = 'button';

  render() {
    return (
      <Host>
        <button
          class={{
            button: true,
            [this.variant]: true,
            [this.size]: true,
            wrap: this.textWrap,
            'icon-only': this.buttonType === 'icon-only',
          }}
          type={this.type}
          disabled={this.disabled || this.loading}
          aria-busy={this.loading ? 'true' : null}
        >
          {this.loading ? <span class="spinner" aria-hidden="true" /> : null}
          <span class="content"><slot /></span>
        </button>
      </Host>
    );
  }
""",
        """
:host { display: inline-flex; max-width: 100%; }
.button {
  appearance: none;
  border: 1.5px solid transparent;
  background: transparent;
  color: var(--ods-colours-basic-text);
  font-family: var(--ods-typography-font-family);
  font-size: var(--ods-typography-body-l-size);
  font-weight: var(--ods-typography-body-l-weight);
  line-height: var(--ods-typography-body-l-line-height);
  letter-spacing: var(--ods-typography-body-l-letter-spacing);
  min-height: var(--ods-sizing-component-15);
  padding: 0 var(--ods-spacing-component-8);
  border-radius: var(--ods-radius-full);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--ods-spacing-component-3);
  cursor: pointer;
  max-width: 100%;
}
.button.small {
  min-height: var(--ods-sizing-component-12);
  padding-inline: var(--ods-spacing-component-5);
  font-size: var(--ods-typography-body-m-size);
  line-height: var(--ods-typography-body-m-line-height);
  font-weight: var(--ods-typography-body-m-bold-weight);
}
.button.icon-only { width: var(--ods-sizing-component-15); padding: 0; }
.button.icon-only.small { width: var(--ods-sizing-component-12); }
.button.wrap {
  max-width: 508px;
  white-space: normal;
  text-align: center;
  padding-block: var(--ods-spacing-component-4);
}
.button.primary { background: var(--ods-colours-basic-accent); color: var(--ods-colours-basic-text-on-accent); }
.button.primary:hover:not(:disabled) { background: var(--ods-colours-basic-accent-hovered); }
.button.primary:active:not(:disabled) { background: var(--ods-colours-basic-accent-pressed); }
.button.secondary { background: var(--ods-colours-basic-text); color: var(--ods-colours-basic-background); }
.button.secondary:hover:not(:disabled) { opacity: 0.86; }
.button.secondary:active:not(:disabled) { opacity: 0.72; }
.button.outline { border-color: var(--ods-colours-basic-stroke); }
.button.outline:hover:not(:disabled),
.button.subtle:hover:not(:disabled),
.button.ghost:hover:not(:disabled) { background: var(--ods-colours-basic-background-subtle); }
.button.subtle { background: var(--ods-colours-basic-background-subtle); }
.button:disabled { cursor: not-allowed; opacity: 0.45; }
.content { display: inline-flex; align-items: center; gap: var(--ods-spacing-component-2); }
.spinner {
  width: 1em; height: 1em;
  border: 2px solid currentColor; border-right-color: transparent;
  border-radius: var(--ods-radius-full);
  animation: ods-spin 0.7s linear infinite;
}
@keyframes ods-spin { to { transform: rotate(360deg); } }
""",
        """import { html } from 'lit';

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
""",
        {"figma": "Button", "page": "2180:36622", "tag": "ods-button", "scale": "button", "wave": "1"},
    )

    emit(
        "icon",
        "OdsIcon",
        "ods-icon",
        "import { Component, Prop, h, Host } from '@stencil/core';\nimport { icon } from '../../icons.js';",
        """
  @Prop({ reflect: true }) name = 'info';
  @Prop() label?: string;

  render() {
    return (
      <Host role={this.label ? 'img' : undefined} aria-label={this.label} aria-hidden={this.label ? null : 'true'}>
        <span class="glyph" innerHTML={icon(this.name)} />
      </Host>
    );
  }
""",
        """
:host { display: inline-flex; width: 1.25em; height: 1.25em; align-items: center; justify-content: center; }
.glyph, .glyph svg { width: 100%; height: 100%; display: block; }
""",
        story("Foundations/Icon", "ods-icon", '<ods-icon name="check" label="Check"></ods-icon> <ods-icon name="search" label="Search"></ods-icon> <ods-icon name="sparkle" label="Sparkle"></ods-icon>'),
        {"figma": "Icon", "page": "supporting", "tag": "ods-icon", "scale": "icon", "wave": "1", "internal": True},
    )

    emit(
        "link",
        "OdsLink",
        "ods-link",
        MPL + "import { Component, Prop, h, Host } from '@stencil/core';",
        """
  @Prop() href = '#';
  @Prop({ reflect: true }) variant: 'primary' | 'secondary' = 'primary';
  @Prop() external = false;

  render() {
    return (
      <Host>
        <a href={this.href} class={this.variant} target={this.external ? '_blank' : undefined} rel={this.external ? 'noreferrer' : undefined}>
          <slot />
        </a>
      </Host>
    );
  }
""",
        """
a { color: var(--ods-colours-functional-info); font-weight: var(--ods-typography-body-m-bold-weight); text-underline-offset: 3px; }
a.secondary { color: var(--ods-colours-basic-text); }
a:hover { color: var(--ods-colours-basic-accent); }
""",
        story("Wave 1/Link", "ods-link", '<ods-link href="#example">Primary link</ods-link> <ods-link variant="secondary" href="#example">Secondary link</ods-link>'),
        {"figma": "Link", "page": "440:2643", "tag": "ods-link", "scale": "link", "wave": "1"},
    )

    emit(
        "divider",
        "OdsDivider",
        "ods-divider",
        MPL + "import { Component, Prop, h, Host } from '@stencil/core';",
        """
  @Prop({ reflect: true }) orientation: 'horizontal' | 'vertical' = 'horizontal';

  render() {
    return <Host role="separator" aria-orientation={this.orientation} />;
  }
""",
        """
:host { display: block; background: var(--ods-colours-basic-stroke-subtle); border: 0; }
:host([orientation='horizontal']) { height: 1px; width: 100%; margin: var(--ods-spacing-component-5) 0; }
:host([orientation='vertical']) { width: 1px; height: 100%; min-height: var(--ods-sizing-component-8); display: inline-block; }
""",
        story("Wave 1/Divider", "ods-divider", '<div style="width:320px"><ods-divider></ods-divider></div>'),
        {"figma": "Divider", "page": "901:5914", "tag": "ods-divider", "scale": "divider", "wave": "1"},
    )

    field("text-field", "OdsTextField", "ods-text-field", "Text Field", "353:11917", "text-field", "text", "Enter text")
    field("text-area", "OdsTextArea", "ods-text-area", "Text Area", "796:3123", "textarea", "textarea", "Write a message", multiline=True)
    field("search", "OdsSearch", "ods-search", "Search", "60635:5856", "none", "search", "Search", icon_name="search")
    field("inline-search", "OdsInlineSearch", "ods-inline-search", "Inline Search", "1248:7116", "none", "search", "Search", icon_name="search", inline=True)

    choice("checkbox", "OdsCheckbox", "ods-checkbox", "Checkbox", "686:4481", "checkbox", "checkbox")
    choice("radio-button", "OdsRadioButton", "ods-radio-button", "Radio Button", "1:16", "radio-button", "radio")
    choice("switch", "OdsSwitch", "ods-switch", "Switch", "612:743", "switch", "switch")

    emit(
        "checkbox-group",
        "OdsCheckboxGroup",
        "ods-checkbox-group",
        MPL + "import { Component, Prop, h, Host } from '@stencil/core';",
        """
  @Prop() legend = 'Options';

  render() {
    return (
      <Host>
        <fieldset>
          <legend>{this.legend}</legend>
          <slot />
        </fieldset>
      </Host>
    );
  }
""",
        """
fieldset { border: 0; margin: 0; padding: 0; display: grid; gap: var(--ods-spacing-component-3); }
legend { font-weight: var(--ods-typography-body-m-bold-weight); margin-bottom: var(--ods-spacing-component-2); }
""",
        story("Wave 1/Checkbox Group", "ods-checkbox-group", '<ods-checkbox-group legend="Topics"><ods-checkbox>Design</ods-checkbox><ods-checkbox checked>Code</ods-checkbox></ods-checkbox-group>'),
        {"figma": "Checkbox Group", "page": "47890:10655", "tag": "ods-checkbox-group", "scale": "checkbox-group", "wave": "1"},
    )

    emit(
        "radio-group",
        "OdsRadioGroup",
        "ods-radio-group",
        MPL + "import { Component, Prop, h, Host, Element, Event, EventEmitter } from '@stencil/core';",
        """
  @Element() host: HTMLElement;
  @Prop() legend = 'Choose one';
  @Prop() name = 'ods-radio';
  @Prop({ mutable: true }) value = '';
  @Event() odsChange: EventEmitter<string>;

  private onChange = (event: Event) => {
    const target = event.target as HTMLInputElement | null;
    if (!target || target.type !== 'radio') return;
    this.value = target.value;
    this.odsChange.emit(this.value);
  };

  componentDidRender() {
    this.host.querySelectorAll('ods-radio-button').forEach((node) => {
      node.setAttribute('name', this.name);
    });
  }

  render() {
    return (
      <Host onChange={this.onChange}>
        <fieldset>
          <legend>{this.legend}</legend>
          <div role="radiogroup" aria-label={this.legend}><slot /></div>
        </fieldset>
      </Host>
    );
  }
""",
        """
fieldset { border: 0; margin: 0; padding: 0; }
legend { font-weight: var(--ods-typography-body-m-bold-weight); margin-bottom: var(--ods-spacing-component-3); }
div { display: grid; gap: var(--ods-spacing-component-3); }
""",
        story("Wave 1/Radio Group", "ods-radio-group", '<ods-radio-group legend="Plan" name="plan"><ods-radio-button value="s">Small</ods-radio-button><ods-radio-button value="l" checked>Large</ods-radio-button></ods-radio-group>'),
        {"figma": "Radio Group", "page": "47890:9384", "tag": "ods-radio-group", "scale": "radio-button-group", "wave": "1"},
    )

    emit(
        "slider",
        "OdsSlider",
        "ods-slider",
        MPL + "import { Component, Prop, h, Host, Event, EventEmitter } from '@stencil/core';",
        """
  @Prop() label = 'Value';
  @Prop() min = 0;
  @Prop() max = 100;
  @Prop() step = 1;
  @Prop({ mutable: true }) value = 40;
  @Prop() disabled = false;
  @Event() odsChange: EventEmitter<number>;

  private onInput = (event: Event) => {
    this.value = Number((event.target as HTMLInputElement).value);
    this.odsChange.emit(this.value);
  };

  render() {
    return (
      <Host>
        <label>
          <span>{this.label}</span>
          <strong>{this.value}</strong>
          <input type="range" min={this.min} max={this.max} step={this.step} value={this.value} disabled={this.disabled} onInput={this.onInput} aria-valuemin={this.min} aria-valuemax={this.max} aria-valuenow={this.value} />
        </label>
      </Host>
    );
  }
""",
        """
label { display: grid; grid-template-columns: 1fr auto; gap: var(--ods-spacing-component-2) var(--ods-spacing-component-5); align-items: center; }
input { grid-column: 1 / -1; width: 100%; accent-color: var(--ods-colours-basic-accent); }
""",
        story("Wave 1/Slider", "ods-slider", '<div style="width:320px"><ods-slider label="Volume" value="40"></ods-slider></div>'),
        {"figma": "Slider", "page": "1357:2234", "tag": "ods-slider", "scale": "slider", "wave": "1"},
    )

    chip_like("tag", "OdsTag", "ods-tag", "Tags", "1124:15438", "tag", "Label")
    chip_like("badge", "OdsBadge", "ods-badge", "Badge", "3899:21256", "badge", "3", badge=True)
    chip_like("chip", "OdsChip", "ods-chip", "Chips", "823:7698", "chip", "Filter", selectable=True)

    emit(
        "dropdown-select",
        "OdsDropdownSelect",
        "ods-dropdown-select",
        MPL + "import { Component, Prop, State, Event, EventEmitter, h, Host, Listen } from '@stencil/core';",
        """
  @Prop() label = 'Label';
  @Prop() options = '[{"label":"Option A","value":"a"},{"label":"Option B","value":"b"},{"label":"Option C","value":"c"}]';
  @Prop({ mutable: true }) value = '';
  @Prop() disabled = false;
  @State() open = false;
  @Event() odsChange: EventEmitter<string>;

  private parsed(): Array<{ label: string; value: string }> {
    try { return JSON.parse(this.options); } catch { return []; }
  }

  private current() {
    return this.parsed().find((item) => item.value === this.value);
  }

  private choose = (value: string) => {
    this.value = value;
    this.open = false;
    this.odsChange.emit(value);
  };

  @Listen('keydown')
  onKey(event: KeyboardEvent) {
    if (event.key === 'Escape') this.open = false;
    if (event.key === 'ArrowDown') this.open = true;
  }

  render() {
    const selected = this.current();
    return (
      <Host>
        <div class="field">
          <span id="label">{this.label}</span>
          <button type="button" disabled={this.disabled} aria-haspopup="listbox" aria-expanded={this.open ? 'true' : 'false'} onClick={() => (this.open = !this.open)}>
            {selected ? selected.label : 'Select'}
          </button>
          {this.open ? (
            <ul role="listbox" aria-labelledby="label">
              {this.parsed().map((item) => (
                <li>
                  <button type="button" role="option" aria-selected={item.value === this.value ? 'true' : 'false'} onClick={() => this.choose(item.value)}>{item.label}</button>
                </li>
              ))}
            </ul>
          ) : null}
        </div>
      </Host>
    );
  }
""",
        FIELD_MENU_CSS,
        story("Wave 1/Dropdown Select", "ods-dropdown-select", '<ods-dropdown-select label="Country"></ods-dropdown-select>'),
        {"figma": "Dropdown Select", "page": "769:10995", "tag": "ods-dropdown-select", "scale": "dropdown-select", "wave": "1"},
    )

    emit(
        "combobox",
        "OdsCombobox",
        "ods-combobox",
        MPL + "import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';",
        """
  @Prop() label = 'Label';
  @Prop() options = '[{"label":"Berlin","value":"berlin"},{"label":"Bonn","value":"bonn"},{"label":"Hamburg","value":"hamburg"}]';
  @Prop({ mutable: true }) value = '';
  @Prop() disabled = false;
  @State() query = '';
  @State() open = false;
  @State() active = 0;
  @Event() odsChange: EventEmitter<string>;

  private parsed(): Array<{ label: string; value: string }> {
    try { return JSON.parse(this.options); } catch { return []; }
  }

  private filtered() {
    const query = this.query.toLowerCase();
    return this.parsed().filter((item) => item.label.toLowerCase().includes(query));
  }

  private commit(item: { label: string; value: string }) {
    this.value = item.value;
    this.query = item.label;
    this.open = false;
    this.odsChange.emit(item.value);
  }

  private onKey = (event: KeyboardEvent) => {
    const items = this.filtered();
    if (event.key === 'ArrowDown') {
      event.preventDefault();
      this.open = true;
      this.active = Math.min(this.active + 1, Math.max(items.length - 1, 0));
    } else if (event.key === 'ArrowUp') {
      event.preventDefault();
      this.active = Math.max(this.active - 1, 0);
    } else if (event.key === 'Enter' && this.open && items[this.active]) {
      event.preventDefault();
      this.commit(items[this.active]);
    } else if (event.key === 'Escape') {
      this.open = false;
    }
  };

  render() {
    const items = this.filtered();
    return (
      <Host>
        <label>
          <span>{this.label}</span>
          <input
            role="combobox"
            aria-autocomplete="list"
            aria-expanded={this.open ? 'true' : 'false'}
            disabled={this.disabled}
            value={this.query}
            onInput={(event) => {
              this.query = (event.target as HTMLInputElement).value;
              this.open = true;
              this.active = 0;
            }}
            onFocus={() => (this.open = true)}
            onKeyDown={this.onKey}
          />
        </label>
        {this.open && items.length ? (
          <ul role="listbox">
            {items.map((item, index) => (
              <li>
                <button type="button" role="option" aria-selected={index === this.active ? 'true' : 'false'} onMouseDown={(event) => event.preventDefault()} onClick={() => this.commit(item)}>{item.label}</button>
              </li>
            ))}
          </ul>
        ) : null}
      </Host>
    );
  }
""",
        FIELD_MENU_CSS,
        story("Wave 1/Combobox", "ods-combobox", '<ods-combobox label="City"></ods-combobox>'),
        {"figma": "Combobox", "page": "52939:445", "tag": "ods-combobox", "scale": "combobox", "wave": "1"},
    )


FIELD_MENU_CSS = """
.field, label { display: grid; gap: var(--ods-spacing-component-2); position: relative; }
button, input {
  min-height: var(--ods-sizing-component-12);
  border-radius: var(--ods-radius-small);
  border: 1.5px solid var(--ods-colours-basic-stroke-subtle);
  background: var(--ods-colours-basic-background);
  color: inherit;
  padding: 0 var(--ods-spacing-component-5);
  text-align: left;
}
ul {
  list-style: none; margin: var(--ods-spacing-component-2) 0 0; padding: var(--ods-spacing-component-2);
  border: 1.5px solid var(--ods-colours-basic-stroke-subtle);
  border-radius: var(--ods-radius-small);
  background: var(--ods-colours-basic-background-elevated);
  box-shadow: var(--ods-elevation-shadow);
}
li button { width: 100%; border: 0; background: transparent; }
li button[aria-selected='true'], li button:hover { background: var(--ods-colours-basic-accent-subtle); }
"""


def field(folder, class_name, tag, figma, page, scale, kind, placeholder, multiline=False, icon_name="", inline=False):
    control = "textarea" if multiline else "input"
    extra_type = "" if multiline else f' type="{kind}"'
    icon_render = f'<ods-icon name="{icon_name}" />' if icon_name else ""
    body = """
  @AttachInternals() internals: ElementInternals;
  @Prop() label = %r;
  @Prop() placeholder = %r;
  @Prop() helperText = "";
  @Prop() errorText = "";
  @Prop({ mutable: true }) value = "";
  @Prop() disabled = false;
  @Prop() required = false;
  @Prop() name = %r;
  @Event() odsChange: EventEmitter<string>;

  componentWillLoad() {
    this.internals.setFormValue(this.value);
  }

  private onInput = (event: Event) => {
    this.value = (event.target as %s).value;
    this.internals.setFormValue(this.value);
    this.odsChange.emit(this.value);
  };

  render() {
    const invalid = Boolean(this.errorText);
    const described = this.errorText || this.helperText;
    return (
      <Host>
        <label class={{ field: true, inline: %s, invalid }}>
          <span>{this.label}</span>
          <span class="control">
            %s
            <%s%s
              name={this.name}
              placeholder={this.placeholder}
              value={this.value}
              disabled={this.disabled}
              required={this.required}
              aria-invalid={invalid ? 'true' : 'false'}
              aria-describedby={described ? 'hint' : undefined}
              onInput={this.onInput}
            />
          </span>
          {described ? <small id="hint">{this.errorText || this.helperText}</small> : null}
        </label>
      </Host>
    );
  }
""" % (
        figma,
        placeholder,
        folder,
        "HTMLTextAreaElement" if multiline else "HTMLInputElement",
        "true" if inline else "false",
        icon_render,
        control,
        extra_type,
    )
    css = """
label { display: grid; gap: var(--ods-spacing-component-2); }
label.inline { grid-template-columns: auto 1fr; align-items: center; }
.control { display: flex; align-items: center; gap: var(--ods-spacing-component-3); min-height: var(--ods-sizing-component-12); padding: 0 var(--ods-spacing-component-5); border: 1.5px solid var(--ods-colours-basic-stroke-subtle); border-radius: var(--ods-radius-small); background: var(--ods-colours-basic-background); }
label.invalid .control { border-color: var(--ods-colours-functional-error); }
input, textarea { flex: 1; border: 0; background: transparent; color: inherit; font: inherit; min-height: 40px; resize: vertical; padding: var(--ods-spacing-component-3) 0; }
small { color: var(--ods-colours-basic-text-recessive); }
label.invalid small { color: var(--ods-colours-functional-error); }
"""
    example = f'<{tag} label="{figma}" placeholder="{placeholder}" helper-text="Helper text"></{tag}>'
    emit(
        folder,
        class_name,
        tag,
        MPL + "import { Component, Prop, Event, EventEmitter, AttachInternals, h, Host } from '@stencil/core';",
        body,
        css,
        story(f"Wave 1/{figma}" if folder != "inline-search" and folder != "search" else f"Wave 3/{figma}", tag, example),
        {"figma": figma, "page": page, "tag": tag, "scale": scale, "wave": "3" if folder in ("search", "inline-search") else "1", "form": True},
    )


def choice(folder, class_name, tag, figma, page, scale, kind):
    input_type = "checkbox" if kind != "radio" else "radio"
    role = ' role="switch"' if kind == "switch" else ""
    body = """
  @AttachInternals() internals: ElementInternals;
  @Prop({ mutable: true, reflect: true }) checked = false;
  @Prop() disabled = false;
  @Prop() name = "";
  @Prop() value = "%s";
  @Event() odsChange: EventEmitter<boolean>;

  componentWillLoad() {
    this.internals.setFormValue(this.checked ? this.value : null);
  }

  private onChange = (event: Event) => {
    this.checked = (event.target as HTMLInputElement).checked;
    this.internals.setFormValue(this.checked ? this.value : null);
    this.odsChange.emit(this.checked);
  };

  render() {
    return (
      <Host>
        <label>
          <input type="%s" name={this.name} value={this.value} checked={this.checked} disabled={this.disabled}%s onChange={this.onChange} />
          <span class="box" aria-hidden="true" />
          <span><slot /></span>
        </label>
      </Host>
    );
  }
""" % (folder, input_type, role)
    css = """
label { display: inline-flex; align-items: center; gap: var(--ods-spacing-component-3); cursor: pointer; }
input { position: absolute; opacity: 0; }
.box { width: 24px; height: 24px; border: 1.5px solid var(--ods-colours-basic-stroke); border-radius: %s; display: inline-flex; align-items: center; justify-content: center; }
input:checked + .box { background: var(--ods-colours-basic-accent); border-color: var(--ods-colours-basic-accent); }
input:checked + .box::after { content: ""; %s }
input:focus-visible + .box { outline: 2px solid var(--ods-colours-basic-focus); outline-offset: 3px; }
input:disabled + .box { opacity: 0.45; }
""" % (
        "999px" if kind == "switch" else ("999px" if kind == "radio" else "4px"),
        "width: 12px; height: 12px; border-radius: 999px; background: white;" if kind != "checkbox" else 'width: 12px; height: 7px; border-left: 2px solid white; border-bottom: 2px solid white; transform: translateY(-1px) rotate(-45deg);',
    )
    if kind == "switch":
        css += """
.box { width: 44px; height: 24px; padding: 2px; justify-content: flex-start; }
input:checked + .box { justify-content: flex-end; }
input:checked + .box::after, .box::after { width: 18px; height: 18px; border-radius: 999px; background: white; border: 0; transform: none; }
.box::after { content: ""; background: var(--ods-colours-basic-text); }
input:checked + .box::after { background: white; }
"""
    emit(
        folder,
        class_name,
        tag,
        MPL + "import { Component, Prop, Event, EventEmitter, AttachInternals, h, Host } from '@stencil/core';",
        body,
        css,
        story(f"Wave 1/{figma}", tag, f'<{tag} checked>Selected</{tag}> <{tag}>Unselected</{tag}>'),
        {"figma": figma, "page": page, "tag": tag, "scale": scale, "wave": "1", "form": True},
    )


def chip_like(folder, class_name, tag, figma, page, scale, label, badge=False, selectable=False):
    selected = """
  @Prop({ reflect: true, mutable: true }) selected = false;
  private toggle = () => { this.selected = !this.selected; };
""" if selectable else ""
    click = " onClick={this.toggle}" if selectable else ""
    role = ' role="status"' if badge else ""
    body = f"""
  @Prop() variant: 'neutral' | 'accent' | 'success' | 'warning' | 'error' = 'neutral';
{selected}
  render() {{
    return (
      <Host{role}>
        <span class={{{{ chip: true, [this.variant]: true, selected: this.selected }}}}{click}><slot /></span>
      </Host>
    );
  }}
"""
    if not selectable:
        body = f"""
  @Prop() variant: 'neutral' | 'accent' | 'success' | 'warning' | 'error' = '{'accent' if badge else 'neutral'}';

  render() {{
    return (
      <Host{role}>
        <span class={{{{ chip: true, [this.variant]: true }}}}><slot /></span>
      </Host>
    );
  }}
"""
    css = """
.chip {
  display: inline-flex; align-items: center; min-height: 32px;
  padding: 0 var(--ods-spacing-component-4);
  border-radius: var(--ods-radius-full);
  background: var(--ods-colours-basic-background-subtle);
  font-weight: var(--ods-typography-body-m-bold-weight);
}
.chip.accent { background: var(--ods-colours-basic-accent); color: var(--ods-colours-basic-text-on-accent); }
.chip.success { background: var(--ods-colours-functional-success-subtle); color: var(--ods-colours-functional-success); }
.chip.warning { background: var(--ods-colours-functional-warning-subtle); color: var(--ods-colours-functional-warning); }
.chip.error { background: var(--ods-colours-functional-error-subtle); color: var(--ods-colours-functional-error); }
.chip.selected { outline: 2px solid var(--ods-colours-basic-accent); }
"""
    if badge:
        css += ".chip { min-width: 24px; min-height: 24px; justify-content: center; padding: 0 8px; font-size: 12px; }\n"
    if selectable:
        css += ".chip { cursor: pointer; }\n"
    emit(
        folder,
        class_name,
        tag,
        "import { Component, Prop, h, Host } from '@stencil/core';",
        body,
        css,
        story(f"Wave 1/{figma}", tag, f"<{tag}>{label}</{tag}> <{tag} variant=\"accent\">{label}</{tag}>"),
        {"figma": figma, "page": page, "tag": tag, "scale": scale, "wave": "1"},
    )
