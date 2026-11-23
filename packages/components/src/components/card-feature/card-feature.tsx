import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-card-feature',
  styleUrl: 'card-feature.css',
  shadow: true,
})
export class OdsCardFeature {

  @Prop() heading = "Card - Feature";
  @Prop() description = "Highlight a product feature.";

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
