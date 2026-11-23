import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-icon-button',
  styleUrl: 'icon-button.css',
  shadow: true,
})
export class OdsIconButton {

  @Prop() label = "Action";
  @Prop({ reflect: true }) variant: 'primary' | 'secondary' | 'outline' | 'ghost' = 'ghost';
  @Prop() disabled = false;
  @Prop() type: 'button' | 'submit' | 'reset' = 'button';

  render() {
    return (
      <Host>
        <button class={this.variant} type={this.type} disabled={this.disabled} aria-label={this.label}>
          <slot><ods-icon name="close" /></slot>
        </button>
      </Host>
    );
  }
}
