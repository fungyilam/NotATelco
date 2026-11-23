/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-side-navigation',
  styleUrl: 'side-navigation.css',
  shadow: true,
})
export class OdsSideNavigation {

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
}
