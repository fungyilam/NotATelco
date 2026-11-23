import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-input-stepper',
  styleUrl: 'input-stepper.css',
  shadow: true,
})
export class OdsInputStepper {

  @Prop() label = "Quantity";
  @Prop() min = 0;
  @Prop() max = 99;
  @Prop() step = 1;
  @Prop({ mutable: true }) value = 1;
  @Event() odsChange: EventEmitter<number>;

  private set(next: number) {
    this.value = Math.min(this.max, Math.max(this.min, next));
    this.odsChange.emit(this.value);
  }

  render() {
    return (
      <Host>
        <div>
          <span id="step-label">{this.label}</span>
          <button type="button" aria-label="Decrease" onClick={() => this.set(this.value - this.step)}><ods-icon name="minus" /></button>
          <input aria-labelledby="step-label" value={this.value} onInput={(event) => this.set(Number((event.target as HTMLInputElement).value) || 0)} />
          <button type="button" aria-label="Increase" onClick={() => this.set(this.value + this.step)}><ods-icon name="plus" /></button>
        </div>
      </Host>
    );
  }
}
