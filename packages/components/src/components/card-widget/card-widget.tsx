import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-card-widget',
  styleUrl: 'card-widget.css',
  shadow: true,
})
export class OdsCardWidget {

  @Prop() heading = "Card - Widget";
  @Prop() description = "Data used this month";

  render() {

    return (
      <Host>
        <article class="card">
          
          
          <div>
            <h3>{this.heading}</h3>
            <p>{this.description}</p>
            <strong class="stat">64%</strong>
            <slot />
          </div>

        </article>
      </Host>
    );
  }
}
