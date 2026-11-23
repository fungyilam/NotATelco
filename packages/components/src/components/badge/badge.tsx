import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-badge',
  styleUrl: 'badge.css',
  shadow: true,
})
export class OdsBadge {

  @Prop() variant: 'neutral' | 'accent' | 'success' | 'warning' | 'error' = 'accent';

  render() {
    return (
      <Host role="status">
        <span class={{ chip: true, [this.variant]: true }}><slot /></span>
      </Host>
    );
  }
}
