import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-preferred-content',
  styleUrl: 'preferred-content.css',
  shadow: true,
})
export class OdsPreferredContent {

  @Prop() heading = "Recommended";
  @Prop() description = "A plan picked from your usage.";

  render() {
    return (
      <Host>
        <article>
          <div class="copy"><h3>{this.heading}</h3><p>{this.description}</p><slot name="action" /></div>
          <div class="media"><slot /></div>
        </article>
      </Host>
    );
  }
}
