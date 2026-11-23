import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-card-promo',
  styleUrl: 'card-promo.css',
  shadow: true,
})
export class OdsCardPromo {

  @Prop() heading = "Card - Promo";
  @Prop() description = "Limited offer";

  render() {

    return (
      <Host>
        <article class="card">
          
          <div class="media"><slot name="media"><ods-icon name="image" /></slot></div>
          <div>
            <h3>{this.heading}</h3>
            <p>{this.description}</p>
            <ods-tag variant="accent">Offer</ods-tag>
            <slot />
          </div>

        </article>
      </Host>
    );
  }
}
