import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-avatar',
  styleUrl: 'avatar.css',
  shadow: true,
})
export class OdsAvatar {

  @Prop() name = "A N";
  @Prop() src = "";
  @Prop({ reflect: true }) size: 'small' | 'medium' | 'large' = 'medium';

  private initials() {
    return this.name.split(' ').map((part) => part.charAt(0)).join('').slice(0, 2).toUpperCase();
  }

  render() {
    return <Host>{this.src ? <img src={this.src} alt={this.name} /> : <span>{this.initials()}</span>}</Host>;
  }
}
