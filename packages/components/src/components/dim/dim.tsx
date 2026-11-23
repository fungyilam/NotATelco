import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-dim',
  styleUrl: 'dim.css',
  shadow: true,
})
export class OdsDim {

  @Prop({ reflect: true, mutable: true }) open = false;
  @Event() odsClose: EventEmitter<void>;

  private close = () => {
    this.open = false;
    this.odsClose.emit();
  };

  render() {
    return this.open ? <Host><button class="dim" type="button" aria-label="Dismiss" onClick={this.close} /></Host> : <Host />;
  }
}
