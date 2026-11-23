import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-skeleton',
  styleUrl: 'skeleton.css',
  shadow: true,
})
export class OdsSkeleton {

  @Prop({ reflect: true }) variant: 'text' | 'rect' | 'circle' = 'text';

  render() {
    return <Host aria-hidden="true" />;
  }
}
