/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, State, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-global-header',
  styleUrl: 'global-header.css',
  shadow: true,
})
export class OdsGlobalHeader {

  @Prop() label = "Main";
  @State() open = false;

  render() {
    return (
      <Host>
        <header>
          <slot name="logo"><ods-logo /></slot>
          <button type="button" class="menu" aria-label="Open menu" aria-expanded={this.open ? 'true' : 'false'} onClick={() => (this.open = !this.open)}><ods-icon name="menu" /></button>
          <nav aria-label={this.label} class={{ open: this.open }}><slot /></nav>
          <div class="actions"><slot name="actions" /></div>
        </header>
      </Host>
    );
  }
}
