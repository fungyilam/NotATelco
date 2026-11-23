import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-list-row',
  styleUrl: 'list-row.css',
  shadow: true,
})
export class OdsListRow {

  @Prop() heading = "Row";
  @Prop() overline = "";
  @Prop() meta = "";
  @Prop() href = "";

  render() {
    const content = (
      <span class="row">
        <slot name="leading" />
        <span><small>{this.overline}</small><strong>{this.heading}</strong></span>
        <em>{this.meta}</em>
        <slot name="trailing" />
      </span>
    );
    return <Host role="listitem">{this.href ? <a href={this.href}>{content}</a> : content}</Host>;
  }
}
