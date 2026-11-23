import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-tag',
  styleUrl: 'tag.css',
  shadow: true,
})
export class OdsTag {

  @Prop() variant: 'neutral' | 'accent' | 'success' | 'warning' | 'error' = 'neutral';

  render() {
    return (
      <Host>
        <span class={{ chip: true, [this.variant]: true }}><slot /></span>
      </Host>
    );
  }
}
