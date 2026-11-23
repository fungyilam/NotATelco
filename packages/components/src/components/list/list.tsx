/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-list',
  styleUrl: 'list.css',
  shadow: true,
})
export class OdsList {

  @Prop() label = "";

  render() {
    return <Host role="list" aria-label={this.label || undefined}><slot /></Host>;
  }
}
