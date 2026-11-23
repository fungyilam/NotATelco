/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, State, Event, EventEmitter, Listen, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-flyout-menu',
  styleUrl: 'flyout-menu.css',
  shadow: true,
})
export class OdsFlyoutMenu {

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
}
