/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, h, Host, Event, EventEmitter } from '@stencil/core';

@Component({
  tag: 'ods-slider',
  styleUrl: 'slider.css',
  shadow: true,
})
export class OdsSlider {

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
}
