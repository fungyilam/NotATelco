/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-checkbox-group',
  styleUrl: 'checkbox-group.css',
  shadow: true,
})
export class OdsCheckboxGroup {

  @Prop() legend = 'Options';

  render() {
    return (
      <Host>
        <fieldset>
          <legend>{this.legend}</legend>
          <slot />
        </fieldset>
      </Host>
    );
  }
}
