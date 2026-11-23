import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-card-choice',
  styleUrl: 'card-choice.css',
  shadow: true,
})
export class OdsCardChoice {

  @Prop() heading = "Card - Choice";
  @Prop() description = "Select this option";

  @Prop({ mutable: true, reflect: true }) selected = false;
  private toggle = () => { this.selected = !this.selected; };

  render() {

    return (
      <Host>
        <button type="button" class={{ card: true, selected: this.selected }} aria-pressed={this.selected ? 'true' : 'false'} onClick={this.toggle}>
          
          
          <div>
            <h3>{this.heading}</h3>
            <p>{this.description}</p>
            
            <slot />
          </div>

        </button>
      </Host>
    );
  }
}
