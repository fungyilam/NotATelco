import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-support-message',
  styleUrl: 'support-message.css',
  shadow: true,
})
export class OdsSupportMessage {

  @Prop({ reflect: true }) variant: 'info' | 'success' | 'warning' | 'error' = 'info';
  @Prop() heading = "Support Message";

  render() {
    
    return (
      <Host role="status">
        <div class={this.variant}>
          <ods-icon name={this.variant === 'error' ? 'error' : this.variant === 'warning' ? 'warning' : this.variant === 'success' ? 'success' : 'info'} />
          <div>
            <strong>{this.heading}</strong>
            <slot />
          </div>
          
        </div>
      </Host>
    );
  }
}
