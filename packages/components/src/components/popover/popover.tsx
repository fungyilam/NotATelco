import { Component, Prop, State, Listen, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-popover',
  styleUrl: 'popover.css',
  shadow: true,
})
export class OdsPopover {

  @Prop() heading = "Details";
  @State() open = false;

  @Listen('keydown')
  onKey(event: KeyboardEvent) {
    if (event.key === 'Escape') this.open = false;
  }

  render() {
    return (
      <Host>
        <div onClick={() => (this.open = !this.open)}><slot name="trigger" /></div>
        {this.open ? (
          <div class="panel" role="dialog" aria-label={this.heading}>
            <strong>{this.heading}</strong>
            <slot />
          </div>
        ) : null}
      </Host>
    );
  }
}
