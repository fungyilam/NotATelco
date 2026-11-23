/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-breadcrumb',
  styleUrl: 'breadcrumb.css',
  shadow: true,
})
export class OdsBreadcrumb {

  @Prop() label = "Breadcrumb";

  render() {
    return (
      <Host>
        <nav aria-label={this.label}><ol><slot /></ol></nav>
      </Host>
    );
  }
}
