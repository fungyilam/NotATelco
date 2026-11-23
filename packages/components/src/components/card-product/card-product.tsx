import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-card-product',
  styleUrl: 'card-product.css',
  shadow: true,
})
export class OdsCardProduct {

  @Prop() heading = "Card - Product";
  @Prop() description = "From €29.95 monthly.";

  render() {

    return (
      <Host>
        <article class="card">
          
          <div class="media"><slot name="media"><ods-icon name="image" /></slot></div>
          <div>
            <h3>{this.heading}</h3>
            <p>{this.description}</p>
            <strong class="price">€29.95</strong>
            <slot />
          </div>

        </article>
      </Host>
    );
  }
}
