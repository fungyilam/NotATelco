import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-floating-action-button',
  styleUrl: 'floating-action-button.css',
  shadow: true,
})
export class OdsFloatingActionButton {

  @Prop() label = "Create";
  @Event() odsClick: EventEmitter<void>;

  render() {
    return (
      <Host>
        <button type="button" aria-label={this.label} onClick={() => this.odsClick.emit()}>
          <slot><ods-icon name="plus" /></slot>
        </button>
      </Host>
    );
  }
}
