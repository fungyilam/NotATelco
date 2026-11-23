import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-card-anchored-image',
  styleUrl: 'card-anchored-image.css',
  shadow: true,
})
export class OdsCardAnchoredImage {

  @Prop() heading = "Card - Anchored Image";
  @Prop() description = "The image stays anchored to the card edge.";

  render() {

    return (
      <Host>
        <article class="card">
          
          <div class="media anchored"><slot name="media"><ods-icon name="image" /></slot></div>
          <div>
            <h3>{this.heading}</h3>
            <p>{this.description}</p>
            
            <slot />
          </div>

        </article>
      </Host>
    );
  }
}
