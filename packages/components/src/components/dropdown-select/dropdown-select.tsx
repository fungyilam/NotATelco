/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, State, Event, EventEmitter, h, Host, Listen } from '@stencil/core';

@Component({
  tag: 'ods-dropdown-select',
  styleUrl: 'dropdown-select.css',
  shadow: true,
})
export class OdsDropdownSelect {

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
}
