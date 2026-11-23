/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-link',
  styleUrl: 'link.css',
  shadow: true,
})
export class OdsLink {

  @Prop() href = '#';
  @Prop({ reflect: true }) variant: 'primary' | 'secondary' = 'primary';
  @Prop() external = false;

  render() {
    return (
      <Host>
        <a href={this.href} class={this.variant} target={this.external ? '_blank' : undefined} rel={this.external ? 'noreferrer' : undefined}>
          <slot />
        </a>
      </Host>
    );
  }
}
