import { Component, Prop, h, Host } from '@stencil/core';
import { icon } from '../../icons.js';

@Component({
  tag: 'ods-icon',
  styleUrl: 'icon.css',
  shadow: true,
})
export class OdsIcon {

  @Prop({ reflect: true }) name = 'info';
  @Prop() label?: string;

  render() {
    return (
      <Host role={this.label ? 'img' : undefined} aria-label={this.label} aria-hidden={this.label ? null : 'true'}>
        <span class="glyph" innerHTML={icon(this.name)} />
      </Host>
    );
  }
}
