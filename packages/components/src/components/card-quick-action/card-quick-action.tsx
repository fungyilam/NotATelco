import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-card-quick-action',
  styleUrl: 'card-quick-action.css',
  shadow: true,
})
export class OdsCardQuickAction {

  @Prop() heading = "Card - Quick Action";
  @Prop() description = "Pay a bill";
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
