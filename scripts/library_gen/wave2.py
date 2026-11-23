from common import emit, story

MPL = "/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */\n"
H = "import { Component, Prop, h, Host } from '@stencil/core';"
HE = "import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';"


def register():
    notice("alert", "OdsAlert", "ods-alert", "Alerts & Notifications", "3360:35501", "notification", "2", dismiss=True)
    notice("support-message", "OdsSupportMessage", "ods-support-message", "Support Message", "4746:18626", "none", "2", dismiss=False)

    overlay("dialog", "OdsDialog", "ods-dialog", "Dialog", "2024:3083", "modal", "2", modal=True)
    overlay("non-modal-dialog", "OdsNonModalDialog", "ods-non-modal-dialog", "Non-modal Dialog", "60728:14622", "none", "2", modal=False)
    overlay("sheet", "OdsSheet", "ods-sheet", "Sheet", "2829:10148", "none", "2", modal=True, sheet=True)

    emit(
        "dim",
        "OdsDim",
        "ods-dim",
        HE,
        """
  @Prop({ reflect: true, mutable: true }) open = false;
  @Event() odsClose: EventEmitter<void>;

  private close = () => {
    this.open = false;
    this.odsClose.emit();
  };

  render() {
    return this.open ? <Host><button class="dim" type="button" aria-label="Dismiss" onClick={this.close} /></Host> : <Host />;
  }
""",
        """
:host { display: contents; }
.dim { position: fixed; inset: 0; border: 0; background: var(--ods-elevation-overlay); cursor: pointer; }
""",
        story("Wave 2/Dim", "ods-dim", '<ods-dim open></ods-dim><p>Page content sits under the dim layer.</p>'),
        {"figma": "Dim", "page": "2834:5451", "tag": "ods-dim", "scale": "none", "wave": "2"},
    )

    emit(
        "tooltip",
        "OdsTooltip",
        "ods-tooltip",
        MPL + "import { Component, Prop, State, h, Host } from '@stencil/core';",
        """
  @Prop() text = "More information";
  @State() open = false;

  render() {
    return (
      <Host onMouseEnter={() => (this.open = true)} onMouseLeave={() => (this.open = false)} onFocusin={() => (this.open = true)} onFocusout={() => (this.open = false)}>
        <slot />
        {this.open ? <span role="tooltip">{this.text}</span> : null}
      </Host>
    );
  }
""",
        """
:host { position: relative; display: inline-flex; }
span {
  position: absolute; left: 50%; bottom: calc(100% + 8px); transform: translateX(-50%);
  background: var(--ods-colours-basic-text); color: var(--ods-colours-basic-background);
  border-radius: var(--ods-radius-extra-small); padding: 4px 8px; white-space: nowrap; font-size: 14px;
}
""",
        story("Wave 2/Tooltip", "ods-tooltip", '<ods-tooltip text="Saved to your account"><ods-button variant="secondary" size="small">Hover</ods-button></ods-tooltip>'),
        {"figma": "Tooltip", "page": "2825:45613", "tag": "ods-tooltip", "scale": "tooltip", "wave": "2"},
    )

    emit(
        "popover",
        "OdsPopover",
        "ods-popover",
        "import { Component, Prop, State, Listen, h, Host } from '@stencil/core';",
        """
  @Prop() heading = "Details";
  @State() open = false;

  @Listen('keydown')
  onKey(event: KeyboardEvent) {
    if (event.key === 'Escape') this.open = false;
  }

  render() {
    return (
      <Host>
        <div onClick={() => (this.open = !this.open)}><slot name="trigger" /></div>
        {this.open ? (
          <div class="panel" role="dialog" aria-label={this.heading}>
            <strong>{this.heading}</strong>
            <slot />
          </div>
        ) : null}
      </Host>
    );
  }
""",
        """
:host { position: relative; display: inline-block; }
.panel {
  position: absolute; z-index: 2; margin-top: 8px; min-width: 220px;
  padding: var(--ods-spacing-component-5); border-radius: var(--ods-radius-small);
  background: var(--ods-colours-basic-background-elevated); box-shadow: var(--ods-elevation-shadow);
  display: grid; gap: var(--ods-spacing-component-3);
}
""",
        story("Wave 2/Popover", "ods-popover", '<ods-popover heading="Data"><ods-button slot="trigger" variant="outline" size="small">Open</ods-button><p>Usage this month is within the plan.</p></ods-popover>'),
        {"figma": "Popover", "page": "27245:5677", "tag": "ods-popover", "scale": "none", "wave": "2"},
    )

    emit(
        "loading-spinner",
        "OdsLoadingSpinner",
        "ods-loading-spinner",
        MPL + H,
        """
  @Prop() label = "Loading";
  @Prop({ reflect: true }) size: 'small' | 'large' = 'large';

  render() {
    return <Host role="status" aria-label={this.label}><span /></Host>;
  }
""",
        """
:host { display: inline-flex; }
span {
  width: 32px; height: 32px; border-radius: var(--ods-radius-full);
  border: 3px solid var(--ods-colours-basic-stroke-subtle); border-top-color: var(--ods-colours-basic-accent);
  animation: ods-spin 0.7s linear infinite;
}
:host([size='small']) span { width: 16px; height: 16px; border-width: 2px; }
@keyframes ods-spin { to { transform: rotate(360deg); } }
""",
        story("Wave 2/Loading Spinner", "ods-loading-spinner", '<ods-loading-spinner></ods-loading-spinner> <ods-loading-spinner size="small"></ods-loading-spinner>'),
        {"figma": "Loading Spinner", "page": "1524:35895", "tag": "ods-loading-spinner", "scale": "loading-spinner", "wave": "2"},
    )

    emit(
        "loading-bar",
        "OdsLoadingBar",
        "ods-loading-bar",
        H,
        """
  @Prop() label = "Loading";
  @Prop() value?: number;

  render() {
    const determinate = typeof this.value === 'number';
    return (
      <Host role="progressbar" aria-label={this.label} aria-valuemin="0" aria-valuemax="100" aria-valuenow={determinate ? this.value : undefined}>
        <span class={{ bar: true, indeterminate: !determinate }} style={determinate ? { width: this.value + '%' } : undefined} />
      </Host>
    );
  }
""",
        """
:host { display: block; height: 4px; background: var(--ods-colours-basic-background-subtle); overflow: hidden; border-radius: var(--ods-radius-full); }
.bar { display: block; height: 100%; background: var(--ods-colours-basic-accent); }
.indeterminate { width: 40%; animation: ods-slide 1.1s ease-in-out infinite; }
@keyframes ods-slide { from { transform: translateX(-120%); } to { transform: translateX(280%); } }
""",
        story("Wave 2/Loading Bar", "ods-loading-bar", '<div style="width:320px;display:grid;gap:16px"><ods-loading-bar></ods-loading-bar><ods-loading-bar value="45"></ods-loading-bar></div>'),
        {"figma": "Loading Bar", "page": "65780:10031", "tag": "ods-loading-bar", "scale": "none", "wave": "2"},
    )

    emit(
        "progress-bar",
        "OdsProgressBar",
        "ods-progress-bar",
        MPL + H,
        """
  @Prop() label = "Progress";
  @Prop() value = 40;
  @Prop() max = 100;

  render() {
    const percent = Math.max(0, Math.min(100, (this.value / this.max) * 100));
    return (
      <Host>
        <div class="row"><span>{this.label}</span><span>{Math.round(percent)}%</span></div>
        <div role="progressbar" aria-valuemin="0" aria-valuemax={this.max} aria-valuenow={this.value} aria-label={this.label}>
          <span style={{ width: percent + '%' }} />
        </div>
      </Host>
    );
  }
""",
        """
.row { display: flex; justify-content: space-between; margin-bottom: 8px; font-size: 14px; }
div[role='progressbar'] { height: 8px; background: var(--ods-colours-basic-background-subtle); border-radius: var(--ods-radius-full); overflow: hidden; }
span[style] { display: block; height: 100%; background: var(--ods-colours-basic-accent); }
""",
        story("Wave 2/Progress Bar", "ods-progress-bar", '<div style="width:320px"><ods-progress-bar value="65"></ods-progress-bar></div>'),
        {"figma": "Progress Bar", "page": "1162:6647", "tag": "ods-progress-bar", "scale": "progress-bar", "wave": "2"},
    )

    emit(
        "skeleton",
        "OdsSkeleton",
        "ods-skeleton",
        H,
        """
  @Prop({ reflect: true }) variant: 'text' | 'rect' | 'circle' = 'text';

  render() {
    return <Host aria-hidden="true" />;
  }
""",
        """
:host { display: block; background: linear-gradient(90deg, var(--ods-colours-basic-background-subtle), var(--ods-colours-shades-neutral-200), var(--ods-colours-basic-background-subtle)); background-size: 200% 100%; animation: ods-shimmer 1.2s ease-in-out infinite; border-radius: var(--ods-radius-extra-small); height: 16px; }
:host([variant='rect']) { height: 96px; border-radius: var(--ods-radius-small); }
:host([variant='circle']) { width: 48px; height: 48px; border-radius: var(--ods-radius-full); }
@keyframes ods-shimmer { from { background-position: 100% 0; } to { background-position: -100% 0; } }
""",
        story("Wave 2/Skeleton Loading", "ods-skeleton", '<div style="width:240px;display:grid;gap:8px"><ods-skeleton variant="circle"></ods-skeleton><ods-skeleton></ods-skeleton><ods-skeleton variant="rect"></ods-skeleton></div>'),
        {"figma": "Skeleton Loading", "page": "47890:8382", "tag": "ods-skeleton", "scale": "none", "wave": "2"},
    )

    emit(
        "floating-action-button",
        "OdsFloatingActionButton",
        "ods-floating-action-button",
        HE,
        """
  @Prop() label = "Create";
  @Event() odsClick: EventEmitter<void>;

  render() {
    return (
      <Host>
        <button type="button" aria-label={this.label} onClick={() => this.odsClick.emit()}>
          <slot><ods-icon name="plus" /></slot>
        </button>
      </Host>
    );
  }
""",
        """
:host { display: inline-flex; }
button {
  width: var(--ods-sizing-component-15); height: var(--ods-sizing-component-15); border: 0; border-radius: var(--ods-radius-full);
  background: var(--ods-colours-basic-accent); color: var(--ods-colours-basic-text-on-accent); cursor: pointer;
  display: inline-flex; align-items: center; justify-content: center;
  box-shadow: var(--ods-elevation-shadow);
}
button:hover { background: var(--ods-colours-basic-accent-hovered); }
""",
        story("Wave 2/Floating Action Button", "ods-floating-action-button", '<ods-floating-action-button label="Create"></ods-floating-action-button>'),
        {"figma": "Floating Action Button", "page": "4378:19149", "tag": "ods-floating-action-button", "scale": "none", "wave": "2"},
    )

    emit(
        "icon-button",
        "OdsIconButton",
        "ods-icon-button",
        H,
        """
  @Prop() label = "Action";
  @Prop({ reflect: true }) variant: 'primary' | 'secondary' | 'outline' | 'ghost' = 'ghost';
  @Prop() disabled = false;
  @Prop() type: 'button' | 'submit' | 'reset' = 'button';

  render() {
    return (
      <Host>
        <button class={this.variant} type={this.type} disabled={this.disabled} aria-label={this.label}>
          <slot><ods-icon name="close" /></slot>
        </button>
      </Host>
    );
  }
""",
        """
button {
  width: var(--ods-sizing-component-8); height: var(--ods-sizing-component-8); border-radius: var(--ods-radius-full);
  border: 1.5px solid transparent; background: transparent; color: inherit; cursor: pointer;
  display: inline-flex; align-items: center; justify-content: center; padding: 0;
}
button.primary { background: var(--ods-colours-basic-accent); color: var(--ods-colours-basic-text-on-accent); }
button.secondary { background: var(--ods-colours-basic-text); color: var(--ods-colours-basic-background); }
button.outline { border-color: var(--ods-colours-basic-stroke); }
button:hover:not(:disabled) { background: var(--ods-colours-basic-background-subtle); }
button.primary:hover:not(:disabled) { background: var(--ods-colours-basic-accent-hovered); }
button:disabled { opacity: 0.45; cursor: not-allowed; }
""",
        story("Wave 2/Icon Button XSmall", "ods-icon-button", '<ods-icon-button label="Close"></ods-icon-button> <ods-icon-button label="Add" variant="primary"><ods-icon name="plus"></ods-icon></ods-icon-button>'),
        {"figma": "Icon Button XSmall", "page": "118775:17266", "tag": "ods-icon-button", "scale": "button", "wave": "2"},
    )

    emit(
        "accordion-item",
        "OdsAccordionItem",
        "ods-accordion-item",
        "import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';",
        """
  @Prop() heading = "Section";
  @Prop({ reflect: true, mutable: true }) open = false;
  @Event() odsToggle: EventEmitter<boolean>;

  private toggle = () => {
    this.open = !this.open;
    this.odsToggle.emit(this.open);
  };

  render() {
    return (
      <Host>
        <h3>
          <button type="button" aria-expanded={this.open ? 'true' : 'false'} onClick={this.toggle}>
            {this.heading}
            <ods-icon name={this.open ? 'chevron-up' : 'chevron-down'} />
          </button>
        </h3>
        {this.open ? <div class="panel"><slot /></div> : null}
      </Host>
    );
  }
""",
        """
:host { display: block; border-bottom: 1px solid var(--ods-colours-basic-stroke-subtle); }
h3 { margin: 0; font-size: inherit; }
button { width: 100%; min-height: var(--ods-sizing-component-12); display: flex; justify-content: space-between; align-items: center; gap: 12px; background: transparent; border: 0; color: inherit; cursor: pointer; text-align: left; font-weight: var(--ods-typography-body-m-bold-weight); padding: 0; }
.panel { padding: 0 0 var(--ods-spacing-component-5); color: var(--ods-colours-basic-text-recessive); }
""",
        story("Wave 2/Accordion Item", "ods-accordion-item", '<ods-accordion-item heading="Part" open>Hidden until opened.</ods-accordion-item>'),
        {"figma": "Accordion item", "page": "part", "tag": "ods-accordion-item", "scale": "accordion", "wave": "2", "internal": True},
    )

    emit(
        "accordion",
        "OdsAccordion",
        "ods-accordion",
        MPL + "import { Component, Prop, Element, Listen, h, Host } from '@stencil/core';",
        """
  @Element() host: HTMLElement;
  @Prop() multiple = false;

  @Listen('odsToggle')
  onToggle(event: CustomEvent<boolean>) {
    if (this.multiple || !event.detail) return;
    const current = event.target as HTMLElement;
    this.host.querySelectorAll('ods-accordion-item').forEach((item) => {
      if (item !== current) item.removeAttribute('open');
    });
  }

  render() {
    return <Host><slot /></Host>;
  }
""",
        ":host { display: block; border-top: 1px solid var(--ods-colours-basic-stroke-subtle); }",
        story("Wave 2/Accordion", "ods-accordion", '<div style="width:420px"><ods-accordion><ods-accordion-item heading="Documents" open>Contracts and invoices.</ods-accordion-item><ods-accordion-item heading="Devices">Phones on this account.</ods-accordion-item></ods-accordion></div>'),
        {"figma": "Accordion", "page": "47890:13177", "tag": "ods-accordion", "scale": "accordion", "wave": "2"},
    )


def notice(folder, class_name, tag, figma, page, scale, wave, dismiss):
    dismiss_prop = """
  @Prop({ reflect: true, mutable: true }) open = true;
  @Event() odsClose: EventEmitter<void>;
  private close = () => { this.open = false; this.odsClose.emit(); };
""" if dismiss else ""
    button = """<button type="button" aria-label="Dismiss" onClick={this.close}><ods-icon name="close" /></button>""" if dismiss else ""
    guard = "if (!this.open) return <Host />;" if dismiss else ""
    body = f"""
  @Prop({{ reflect: true }}) variant: 'info' | 'success' | 'warning' | 'error' = 'info';
  @Prop() heading = "{figma}";
{dismiss_prop}
  render() {{
    {guard}
    return (
      <Host role="status">
        <div class={{this.variant}}>
          <ods-icon name={{this.variant === 'error' ? 'error' : this.variant === 'warning' ? 'warning' : this.variant === 'success' ? 'success' : 'info'}} />
          <div>
            <strong>{{this.heading}}</strong>
            <slot />
          </div>
          {button}
        </div>
      </Host>
    );
  }}
"""
    css = """
div { display: grid; grid-template-columns: auto 1fr auto; gap: var(--ods-spacing-component-4); align-items: start; padding: var(--ods-spacing-component-5); border-radius: var(--ods-radius-small); background: var(--ods-colours-functional-info-subtle); }
strong { display: block; margin-bottom: 4px; }
.info { background: var(--ods-colours-functional-info-subtle); }
.success { background: var(--ods-colours-functional-success-subtle); }
.warning { background: var(--ods-colours-functional-warning-subtle); }
.error { background: var(--ods-colours-functional-error-subtle); }
button { border: 0; background: transparent; color: inherit; cursor: pointer; }
"""
    emit(
        folder, class_name, tag,
        (MPL if scale != "none" else "") + ("import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';" if dismiss else H),
        body, css,
        story(f"Wave {wave}/{figma}", tag, f'<{tag} heading="{figma}" variant="info"><p>Something needs your attention.</p></{tag}>'),
        {"figma": figma, "page": page, "tag": tag, "scale": scale, "wave": wave},
    )


def overlay(folder, class_name, tag, figma, page, scale, wave, modal, sheet=False):
    side = ""
    if sheet:
        side = "  @Prop({ reflect: true }) placement: 'start' | 'end' | 'bottom' = 'end';\n"
    dim = '<button class="dim" type="button" aria-label="Close" onClick={this.close} />' if modal else ""
    panel = "sheet" if sheet else "panel"
    modal_value = "true" if modal else "false"
    body = """
  @Prop({ reflect: true, mutable: true }) open = false;
  @Prop() heading = "%s";
  @Event() odsClose: EventEmitter<void>;
%s
  private close = () => {
    this.open = false;
    this.odsClose.emit();
  };

  private onKey = (event: KeyboardEvent) => {
    if (event.key === 'Escape') this.close();
  };

  render() {
    if (!this.open) return <Host />;
    return (
      <Host>
        <div class="layer" onKeyDown={this.onKey}>
          %s
          <section role="dialog" aria-modal="%s" aria-label={this.heading} class="%s">
            <header>
              <h2>{this.heading}</h2>
              <ods-icon-button label="Close" onClick={this.close}></ods-icon-button>
            </header>
            <div class="body"><slot /></div>
            <footer><slot name="footer" /></footer>
          </section>
        </div>
      </Host>
    );
  }
""" % (figma, side, dim, modal_value, panel)
    css = """
.layer { position: fixed; inset: 0; z-index: 20; display: grid; place-items: center; }
.dim { position: absolute; inset: 0; border: 0; background: var(--ods-elevation-overlay); }
.panel, .sheet { position: relative; z-index: 1; width: min(560px, calc(100% - 32px)); background: var(--ods-colours-basic-background); color: var(--ods-colours-basic-text); border-radius: var(--ods-radius-small); box-shadow: var(--ods-elevation-shadow); padding: var(--ods-spacing-component-7); display: grid; gap: var(--ods-spacing-component-5); }
.sheet { height: 100%; }
header, footer { display: flex; justify-content: space-between; align-items: center; gap: 12px; }
h2 { margin: 0; font-size: var(--ods-typography-title-s-size); }
:host([placement='start']) .layer { justify-content: start; }
:host([placement='end']) .layer { justify-content: end; }
:host([placement='bottom']) .layer { align-items: end; }
:host([placement='bottom']) .sheet { width: 100%; height: auto; border-radius: var(--ods-radius-medium) var(--ods-radius-medium) 0 0; }
"""
    emit(
        folder, class_name, tag,
        (MPL if scale != "none" else "") + "import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';",
        body, css,
        story(f"Wave {wave}/{figma}", tag, f'<{tag} open heading="{figma}"><p>Review the details before you continue.</p><ods-button slot="footer">Confirm</ods-button></{tag}>'),
        {"figma": figma, "page": page, "tag": tag, "scale": scale, "wave": wave},
    )
