/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-loading-spinner',
  styleUrl: 'loading-spinner.css',
  shadow: true,
})
export class OdsLoadingSpinner {

  @Prop() label = "Loading";
  @Prop({ reflect: true }) size: 'small' | 'large' = 'large';

  render() {
    return <Host role="status" aria-label={this.label}><span /></Host>;
  }
}
