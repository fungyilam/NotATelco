import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-segmented-button',
  styleUrl: 'segmented-button.css',
  shadow: true,
})
export class OdsSegmentedButton {

  @Prop() label = "View";
  @Prop() options = '[{"label":"Day","value":"day"},{"label":"Week","value":"week"},{"label":"Month","value":"month"}]';
  @Prop({ mutable: true }) value = "day";
  @Event() odsChange: EventEmitter<string>;

  private parsed(): Array<{ label: string; value: string }> {
    try { return JSON.parse(this.options); } catch { return []; }
  }

  render() {
    return (
      <Host>
        <div role="radiogroup" aria-label={this.label}>
          {this.parsed().map((option) => (
            <button type="button" role="radio" aria-checked={option.value === this.value ? 'true' : 'false'} onClick={() => { this.value = option.value; this.odsChange.emit(option.value); }}>{option.label}</button>
          ))}
        </div>
      </Host>
    );
  }
}
