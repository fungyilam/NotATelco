import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-chat-bubble',
  styleUrl: 'chat-bubble.css',
  shadow: true,
})
export class OdsChatBubble {

  @Prop({ reflect: true }) variant: 'incoming' | 'outgoing' = 'incoming';
  @Prop() author = "";
  @Prop() time = "";

  render() {
    return (
      <Host>
        <article>
          {this.author ? <strong>{this.author}</strong> : null}
          <p><slot /></p>
          {this.time ? <time>{this.time}</time> : null}
        </article>
      </Host>
    );
  }
}
