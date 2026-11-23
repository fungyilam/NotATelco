import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-tab',
  styleUrl: 'tab.css',
  shadow: true,
})
export class OdsTab {

  @Prop({ reflect: true }) selected = false;
  @Prop() panel = "";

  render() {
    return (
      <Host>
        <button type="button" role="tab" aria-selected={this.selected ? 'true' : 'false'} tabindex={this.selected ? 0 : -1}>
          <slot />
        </button>
      </Host>
    );
  }
}
