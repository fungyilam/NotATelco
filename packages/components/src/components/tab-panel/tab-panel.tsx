import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-tab-panel',
  styleUrl: 'tab-panel.css',
  shadow: true,
})
export class OdsTabPanel {

  @Prop({ reflect: true }) hidden = false;

  render() {
    return this.hidden ? null : <Host role="tabpanel"><slot /></Host>;
  }
}
