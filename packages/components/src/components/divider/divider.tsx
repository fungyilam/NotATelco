/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-divider',
  styleUrl: 'divider.css',
  shadow: true,
})
export class OdsDivider {

  @Prop({ reflect: true }) orientation: 'horizontal' | 'vertical' = 'horizontal';

  render() {
    return <Host role="separator" aria-orientation={this.orientation} />;
  }
}
