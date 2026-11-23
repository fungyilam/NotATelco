/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, State, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-tooltip',
  styleUrl: 'tooltip.css',
  shadow: true,
})
export class OdsTooltip {

  @Prop() text = "More information";
  @State() open = false;

  render() {
    return (
      <Host onMouseEnter={() => (this.open = true)} onMouseLeave={() => (this.open = false)} onFocusin={() => (this.open = true)} onFocusout={() => (this.open = false)}>
        <slot />
        {this.open ? <span role="tooltip">{this.text}</span> : null}
      </Host>
    );
  }
}
