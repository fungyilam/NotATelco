/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-combobox',
  styleUrl: 'combobox.css',
  shadow: true,
})
export class OdsCombobox {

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
}
