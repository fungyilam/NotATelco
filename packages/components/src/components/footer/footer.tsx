/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-footer',
  styleUrl: 'footer.css',
  shadow: true,
})
export class OdsFooter {

  @Prop() legal = "Deutsche Telekom";

  render() {
    return (
      <Host>
        <footer>
          <div class="columns"><slot /></div>
          <small>{this.legal}</small>
        </footer>
      </Host>
    );
  }
}
