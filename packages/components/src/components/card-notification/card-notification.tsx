import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-card-notification',
  styleUrl: 'card-notification.css',
  shadow: true,
})
export class OdsCardNotification {

  @Prop() heading = "Card - Notification";
  @Prop() description = "A bill is ready.";

  render() {

    return (
      <Host>
        <article class="card">
          
          <ods-icon name="info" />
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
