import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-card-basic-image',
  styleUrl: 'card-basic-image.css',
  shadow: true,
})
export class OdsCardBasicImage {

  @Prop() heading = "Card - Basic - Image";
  @Prop() description = "Image with a short description.";

  render() {

    return (
      <Host>
        <article class="card">
          
          <div class="media"><slot name="media"><ods-icon name="image" /></slot></div>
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
