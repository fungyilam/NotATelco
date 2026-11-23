import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-aspect-ratio-keeper',
  styleUrl: 'aspect-ratio-keeper.css',
  shadow: true,
})
export class OdsAspectRatioKeeper {

  @Prop() ratio = "16 / 9";

  render() {
    return <Host style={{ aspectRatio: this.ratio }}><slot /></Host>;
  }
}
