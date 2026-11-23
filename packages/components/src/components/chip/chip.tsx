import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-chip',
  styleUrl: 'chip.css',
  shadow: true,
})
export class OdsChip {

  @Prop() variant: 'neutral' | 'accent' | 'success' | 'warning' | 'error' = 'neutral';

  @Prop({ reflect: true, mutable: true }) selected = false;
  private toggle = () => { this.selected = !this.selected; };

  render() {
    return (
      <Host>
        <span class={{ chip: true, [this.variant]: true, selected: this.selected }} onClick={this.toggle}><slot /></span>
      </Host>
    );
  }
}
