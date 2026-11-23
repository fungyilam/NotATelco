from common import emit, story

MPL = "/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */\n"
H = "import { Component, Prop, h, Host } from '@stencil/core';"


def register():
    emit(
        "breadcrumb",
        "OdsBreadcrumb",
        "ods-breadcrumb",
        MPL + H,
        """
  @Prop() label = "Breadcrumb";

  render() {
    return (
      <Host>
        <nav aria-label={this.label}><ol><slot /></ol></nav>
      </Host>
    );
  }
""",
        """
ol { display: flex; flex-wrap: wrap; gap: 8px; list-style: none; margin: 0; padding: 0; align-items: center; }
::slotted(a), ::slotted(span) { color: var(--ods-colours-basic-text-recessive); }
::slotted(a) { color: var(--ods-colours-functional-info); }
::slotted(*:not(:last-child))::after { content: "/"; margin-left: 8px; color: var(--ods-colours-basic-text-recessive); }
""",
        story("Wave 3/Breadcrumb", "ods-breadcrumb", '<ods-breadcrumb><a href="#home">Home</a><a href="#account">Account</a><span aria-current="page">Bills</span></ods-breadcrumb>'),
        {"figma": "Breadcrumb", "page": "605:3607", "tag": "ods-breadcrumb", "scale": "breadcrumb", "wave": "3"},
    )

    emit(
        "tab",
        "OdsTab",
        "ods-tab",
        H,
        """
  @Prop({ reflect: true }) selected = false;
  @Prop() panel = "";

  render() {
    return (
      <Host>
        <button type="button" role="tab" aria-selected={this.selected ? 'true' : 'false'} tabindex={this.selected ? 0 : -1}>
          <slot />
        </button>
      </Host>
    );
  }
""",
        """
button { min-height: 48px; padding: 0 16px; border: 0; border-bottom: 2px solid transparent; background: transparent; color: var(--ods-colours-basic-text-recessive); cursor: pointer; font-weight: var(--ods-typography-body-m-bold-weight); }
button[aria-selected='true'] { color: var(--ods-colours-basic-text); border-bottom-color: var(--ods-colours-basic-accent); }
""",
        story("Wave 3/Tab", "ods-tab", '<ods-tab selected>Overview</ods-tab>'),
        {"figma": "Tab", "page": "part", "tag": "ods-tab", "scale": "tab-header", "wave": "3", "internal": True},
    )

    emit(
        "tab-panel",
        "OdsTabPanel",
        "ods-tab-panel",
        H,
        """
  @Prop({ reflect: true }) hidden = false;

  render() {
    return this.hidden ? null : <Host role="tabpanel"><slot /></Host>;
  }
""",
        ":host { display: block; padding: var(--ods-spacing-component-5) 0; }",
        story("Wave 3/Tab panel", "ods-tab-panel", '<ods-tab-panel>Panel</ods-tab-panel>'),
        {"figma": "Tab panel", "page": "part", "tag": "ods-tab-panel", "scale": "tab-panel", "wave": "3", "internal": True},
    )

    emit(
        "tabs",
        "OdsTabs",
        "ods-tabs",
        MPL + "import { Component, Element, State, h, Host } from '@stencil/core';",
        """
  @Element() host: HTMLElement;
  @State() selected = 0;

  private tabs(): HTMLElement[] {
    return Array.from(this.host.querySelectorAll('ods-tab'));
  }

  private panels(): HTMLElement[] {
    return Array.from(this.host.querySelectorAll('ods-tab-panel'));
  }

  componentDidLoad() {
    this.sync();
  }

  private sync() {
    this.tabs().forEach((tab, index) => tab.toggleAttribute('selected', index === this.selected));
    this.panels().forEach((panel, index) => panel.toggleAttribute('hidden', index !== this.selected));
  }

  private pick(index: number) {
    const count = this.tabs().length;
    this.selected = (index + count) % count;
    this.sync();
  }

  private onClick = (event: Event) => {
    const tabs = this.tabs();
    const index = tabs.findIndex((tab) => tab === event.target || tab.contains(event.target as Node));
    if (index >= 0) this.pick(index);
  };

  private onKey = (event: KeyboardEvent) => {
    if (event.key === 'ArrowRight') this.pick(this.selected + 1);
    if (event.key === 'ArrowLeft') this.pick(this.selected - 1);
  };

  render() {
    return (
      <Host>
        <div role="tablist" onClick={this.onClick} onKeyDown={this.onKey}><slot name="tab" /></div>
        <slot />
      </Host>
    );
  }
""",
        """
div { display: flex; gap: 4px; border-bottom: 1px solid var(--ods-colours-basic-stroke-subtle); }
""",
        story("Wave 3/Tabs", "ods-tabs", '<ods-tabs><ods-tab slot="tab">Overview</ods-tab><ods-tab slot="tab">Usage</ods-tab><ods-tab-panel>Account overview</ods-tab-panel><ods-tab-panel>Data usage</ods-tab-panel></ods-tabs>'),
        {"figma": "Tabs", "page": "1058:1804", "tag": "ods-tabs", "scale": "tab-nav", "wave": "3"},
    )

    emit(
        "pagination",
        "OdsPagination",
        "ods-pagination",
        MPL + "import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';",
        """
  @Prop() page = 1;
  @Prop() pages = 5;
  @Prop() label = "Pagination";
  @Event() odsChange: EventEmitter<number>;

  private go = (page: number) => {
    if (page < 1 || page > this.pages || page === this.page) return;
    this.odsChange.emit(page);
  };

  render() {
    const items = Array.from({ length: this.pages }, (_, index) => index + 1);
    return (
      <Host>
        <nav aria-label={this.label}>
          <button type="button" aria-label="Previous page" disabled={this.page <= 1} onClick={() => this.go(this.page - 1)}><ods-icon name="chevron-left" /></button>
          {items.map((item) => (
            <button type="button" aria-current={item === this.page ? 'page' : undefined} onClick={() => this.go(item)}>{item}</button>
          ))}
          <button type="button" aria-label="Next page" disabled={this.page >= this.pages} onClick={() => this.go(this.page + 1)}><ods-icon name="chevron-right" /></button>
        </nav>
      </Host>
    );
  }
""",
        """
nav { display: flex; gap: 4px; align-items: center; }
button { min-width: 40px; height: 40px; border-radius: var(--ods-radius-full); border: 0; background: transparent; color: inherit; cursor: pointer; }
button[aria-current='page'] { background: var(--ods-colours-basic-accent); color: var(--ods-colours-basic-text-on-accent); }
button:disabled { opacity: 0.4; cursor: not-allowed; }
""",
        story("Wave 3/Pagination", "ods-pagination", '<ods-pagination page="2" pages="5"></ods-pagination>'),
        {"figma": "Pagination", "page": "1387:12594", "tag": "ods-pagination", "scale": "pagination", "wave": "3"},
    )

    emit(
        "flyout-menu",
        "OdsFlyoutMenu",
        "ods-flyout-menu",
        MPL + "import { Component, Prop, State, Event, EventEmitter, Listen, h, Host } from '@stencil/core';",
        """
  @Prop() label = "Menu";
  @Prop() items = '[{"label":"Profile","value":"profile"},{"label":"Settings","value":"settings"},{"label":"Sign out","value":"sign-out"}]';
  @State() open = false;
  @Event() odsSelect: EventEmitter<string>;

  private parsed(): Array<{ label: string; value: string }> {
    try { return JSON.parse(this.items); } catch { return []; }
  }

  @Listen('keydown')
  onKey(event: KeyboardEvent) {
    if (event.key === 'Escape') this.open = false;
  }

  render() {
    return (
      <Host>
        <button type="button" aria-haspopup="menu" aria-expanded={this.open ? 'true' : 'false'} onClick={() => (this.open = !this.open)}>
          <slot>{this.label}</slot>
          <ods-icon name="chevron-down" />
        </button>
        {this.open ? (
          <ul role="menu">
            {this.parsed().map((item) => (
              <li role="none"><button type="button" role="menuitem" onClick={() => { this.open = false; this.odsSelect.emit(item.value); }}>{item.label}</button></li>
            ))}
          </ul>
        ) : null}
      </Host>
    );
  }
""",
        """
:host { position: relative; display: inline-block; }
button { min-height: 48px; display: inline-flex; align-items: center; gap: 8px; border-radius: var(--ods-radius-full); border: 1.5px solid var(--ods-colours-basic-stroke); background: transparent; color: inherit; padding: 0 16px; cursor: pointer; }
ul { position: absolute; z-index: 3; min-width: 200px; margin: 8px 0 0; padding: 8px; list-style: none; background: var(--ods-colours-basic-background-elevated); border-radius: var(--ods-radius-small); box-shadow: var(--ods-elevation-shadow); }
li button { width: 100%; border: 0; justify-content: flex-start; background: transparent; }
li button:hover { background: var(--ods-colours-basic-background-subtle); }
""",
        story("Wave 3/Flyout Menu", "ods-flyout-menu", '<ods-flyout-menu label="Account"></ods-flyout-menu>'),
        {"figma": "Flyout Menu", "page": "47943:9609", "tag": "ods-flyout-menu", "scale": "menu-flyout", "wave": "3"},
    )

    emit(
        "side-navigation",
        "OdsSideNavigation",
        "ods-side-navigation",
        MPL + "import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';",
        """
  @Prop() label = "Sections";
  @Prop() items = '[{"label":"Overview","value":"overview"},{"label":"Bills","value":"bills"},{"label":"Devices","value":"devices"}]';
  @Prop({ mutable: true }) value = "overview";
  @State() collapsed = false;
  @Event() odsChange: EventEmitter<string>;

  private parsed(): Array<{ label: string; value: string }> {
    try { return JSON.parse(this.items); } catch { return []; }
  }

  render() {
    return (
      <Host>
        <nav aria-label={this.label} class={{ collapsed: this.collapsed }}>
          <button type="button" class="toggle" aria-label="Collapse navigation" onClick={() => (this.collapsed = !this.collapsed)}><ods-icon name="menu" /></button>
          {this.parsed().map((item) => (
            <button type="button" aria-current={item.value === this.value ? 'page' : undefined} onClick={() => { this.value = item.value; this.odsChange.emit(item.value); }}>{item.label}</button>
          ))}
        </nav>
      </Host>
    );
  }
""",
        """
nav { display: grid; gap: 4px; width: var(--ods-sizing-component-20); padding: 8px; background: var(--ods-colours-basic-background-subtle); border-radius: var(--ods-radius-small); }
nav.collapsed { width: 56px; }
button { min-height: 44px; border: 0; border-radius: var(--ods-radius-full); background: transparent; color: inherit; text-align: left; padding: 0 12px; cursor: pointer; }
button[aria-current='page'] { background: var(--ods-colours-basic-background); font-weight: var(--ods-typography-body-m-bold-weight); }
.collapsed button:not(.toggle) { font-size: 0; }
""",
        story("Wave 3/Side Navigation", "ods-side-navigation", '<ods-side-navigation value="bills"></ods-side-navigation>'),
        {"figma": "Side Navigation", "page": "65780:2030", "tag": "ods-side-navigation", "scale": "sidebar-nav", "wave": "3"},
    )

    emit(
        "list",
        "OdsList",
        "ods-list",
        MPL + H,
        """
  @Prop() label = "";

  render() {
    return <Host role="list" aria-label={this.label || undefined}><slot /></Host>;
  }
""",
        """
:host { display: grid; gap: 0; }
""",
        story("Wave 3/List", "ods-list", '<ods-list><ods-list-row heading="Invoices" overline="March"></ods-list-row><ods-list-row heading="Devices" meta="2"></ods-list-row></ods-list>'),
        {"figma": "List", "page": "1486:7394", "tag": "ods-list", "scale": "list", "wave": "3"},
    )

    emit(
        "list-row",
        "OdsListRow",
        "ods-list-row",
        H,
        """
  @Prop() heading = "Row";
  @Prop() overline = "";
  @Prop() meta = "";
  @Prop() href = "";

  render() {
    const content = (
      <span class="row">
        <slot name="leading" />
        <span><small>{this.overline}</small><strong>{this.heading}</strong></span>
        <em>{this.meta}</em>
        <slot name="trailing" />
      </span>
    );
    return <Host role="listitem">{this.href ? <a href={this.href}>{content}</a> : content}</Host>;
  }
""",
        """
a, .row { display: grid; grid-template-columns: auto 1fr auto auto; gap: 12px; align-items: center; min-height: 64px; padding: 8px 0; color: inherit; text-decoration: none; border-bottom: 1px solid var(--ods-colours-basic-stroke-subtle); }
small, em { color: var(--ods-colours-basic-text-recessive); font-style: normal; }
small { display: block; }
strong { display: block; }
""",
        story("Wave 3/List Row", "ods-list-row", '<ods-list-row overline="Mobile" heading="MagentaMobil" meta="Active" href="#plan"></ods-list-row>'),
        {"figma": "List Row", "page": "26710:5188", "tag": "ods-list-row", "scale": "list-item", "wave": "3"},
    )

    emit(
        "inline-trigger",
        "OdsInlineTrigger",
        "ods-inline-trigger",
        H,
        """
  @Prop() label = "More";
  @Prop() expanded = false;

  render() {
    return (
      <Host>
        <button type="button" aria-expanded={this.expanded ? 'true' : 'false'}>
          <slot>{this.label}</slot>
          <ods-icon name="chevron-down" />
        </button>
      </Host>
    );
  }
""",
        """
button { min-height: 40px; display: inline-flex; align-items: center; gap: 4px; border: 0; background: transparent; color: var(--ods-colours-functional-info); cursor: pointer; font-weight: var(--ods-typography-body-m-bold-weight); padding: 0; }
""",
        story("Wave 3/Inline Trigger", "ods-inline-trigger", '<ods-inline-trigger>Show details</ods-inline-trigger>'),
        {"figma": "Inline Trigger", "page": "118710:8176", "tag": "ods-inline-trigger", "scale": "none", "wave": "3"},
    )

    emit(
        "progress-stepper",
        "OdsProgressStepper",
        "ods-progress-stepper",
        H,
        """
  @Prop() steps = '[{"label":"Plan"},{"label":"Details"},{"label":"Confirm"}]';
  @Prop() current = 1;

  private parsed(): Array<{ label: string }> {
    try { return JSON.parse(this.steps); } catch { return []; }
  }

  render() {
    return (
      <Host>
        <ol>
          {this.parsed().map((step, index) => (
            <li aria-current={index === this.current ? 'step' : undefined} class={{ done: index < this.current }}>{index + 1}. {step.label}</li>
          ))}
        </ol>
      </Host>
    );
  }
""",
        """
ol { display: flex; gap: 16px; list-style: none; margin: 0; padding: 0; }
li { color: var(--ods-colours-basic-text-recessive); }
li.done, li[aria-current='step'] { color: var(--ods-colours-basic-text); font-weight: var(--ods-typography-body-m-bold-weight); }
li[aria-current='step'] { box-shadow: inset 0 -2px 0 var(--ods-colours-basic-accent); }
""",
        story("Wave 3/Progress Stepper", "ods-progress-stepper", '<ods-progress-stepper current="1"></ods-progress-stepper>'),
        {"figma": "Progress Stepper", "page": "52942:568", "tag": "ods-progress-stepper", "scale": "none", "wave": "3"},
    )

    emit(
        "logo",
        "OdsLogo",
        "ods-logo",
        MPL + H,
        """
  @Prop() label = "Telekom";
  @Prop() href = "";

  render() {
    const mark = (
      <span class="mark">
        <svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="8" fill="#e20074" /><text x="24" y="32" text-anchor="middle" font-size="26" font-family="Arial, sans-serif" fill="white">T</text></svg>
        <span class="name">{this.label}</span>
      </span>
    );
    return <Host>{this.href ? <a href={this.href} aria-label={this.label}>{mark}</a> : mark}</Host>;
  }
""",
        """
.mark, a { display: inline-flex; align-items: center; gap: 8px; color: inherit; text-decoration: none; font-weight: var(--ods-typography-body-m-bold-weight); }
svg { width: 32px; height: 32px; display: block; }
""",
        story("Wave 3/Logo", "ods-logo", '<ods-logo href="#home"></ods-logo>'),
        {"figma": "Logo", "page": "957:13559", "tag": "ods-logo", "scale": "telekom-logo", "wave": "3"},
    )

    emit(
        "global-header",
        "OdsGlobalHeader",
        "ods-global-header",
        MPL + "import { Component, Prop, State, h, Host } from '@stencil/core';",
        """
  @Prop() label = "Main";
  @State() open = false;

  render() {
    return (
      <Host>
        <header>
          <slot name="logo"><ods-logo /></slot>
          <button type="button" class="menu" aria-label="Open menu" aria-expanded={this.open ? 'true' : 'false'} onClick={() => (this.open = !this.open)}><ods-icon name="menu" /></button>
          <nav aria-label={this.label} class={{ open: this.open }}><slot /></nav>
          <div class="actions"><slot name="actions" /></div>
        </header>
      </Host>
    );
  }
""",
        """
header { min-height: var(--ods-sizing-component-15); display: flex; align-items: center; gap: var(--ods-spacing-component-5); padding: 0 var(--ods-spacing-component-7); background: var(--ods-colours-basic-background); border-bottom: 1px solid var(--ods-colours-basic-stroke-subtle); }
nav { display: flex; gap: 16px; align-items: center; flex: 1; }
.actions { margin-left: auto; display: flex; gap: 8px; }
.menu { display: none; border: 0; background: transparent; color: inherit; }
@media (max-width: 768px) {
  .menu { display: inline-flex; }
  nav { display: none; position: absolute; top: 64px; left: 0; right: 0; flex-direction: column; padding: 16px; background: var(--ods-colours-basic-background); }
  nav.open { display: flex; }
}
""",
        story("Wave 3/Global Header", "ods-global-header", '<ods-global-header><a href="#plans">Plans</a><a href="#help">Help</a><ods-button slot="actions" size="small">Login</ods-button></ods-global-header>'),
        {"figma": "Global Header", "page": "1472:28266", "tag": "ods-global-header", "scale": "telekom-header", "wave": "3"},
    )

    emit(
        "footer",
        "OdsFooter",
        "ods-footer",
        MPL + H,
        """
  @Prop() legal = "Deutsche Telekom";

  render() {
    return (
      <Host>
        <footer>
          <div class="columns"><slot /></div>
          <small>{this.legal}</small>
        </footer>
      </Host>
    );
  }
""",
        """
footer { background: var(--ods-colours-basic-background-subtle); padding: var(--ods-spacing-component-8); display: grid; gap: var(--ods-spacing-component-5); }
.columns { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 24px; }
small { color: var(--ods-colours-basic-text-recessive); }
""",
        story("Wave 3/Footer", "ods-footer", '<ods-footer legal="Deutsche Telekom"><div><strong>Products</strong><p>Mobile</p><p>Internet</p></div><div><strong>Support</strong><p>Contact</p></div></ods-footer>'),
        {"figma": "Footer", "page": "2755:57797", "tag": "ods-footer", "scale": "telekom-footer", "wave": "3"},
    )
