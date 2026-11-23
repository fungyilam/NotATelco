import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-card-action',
  styleUrl: 'card-action.css',
  shadow: true,
})
export class OdsCardAction {

  @Prop() heading = "Card - Action";
  @Prop() description = "Open the details";
  @Prop() href = "#";

  render() {

    return (
      <Host>
        <a class="card" href={this.href || '#'}>
          
          
          <div>
            <h3>{this.heading}</h3>
            <p>{this.description}</p>
            
            <slot />
          </div>

          <ods-icon name="chevron-right" />
        </a>
      </Host>
    );
  }
}
