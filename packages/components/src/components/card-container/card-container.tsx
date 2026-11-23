import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-card-container',
  styleUrl: 'card-container.css',
  shadow: true,
})
export class OdsCardContainer {

  @Prop() heading = "Card - Container";
  @Prop() description = "A slot for any card content.";

  render() {

    return (
      <Host>
        <article class="card">
          
          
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
