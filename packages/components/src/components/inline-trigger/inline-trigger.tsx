import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-inline-trigger',
  styleUrl: 'inline-trigger.css',
  shadow: true,
})
export class OdsInlineTrigger {

  @Prop() label = "More";
  @Prop() expanded = false;

  render() {
    return (
      <Host>
        <button type="button" aria-expanded={this.expanded ? 'true' : 'false'}>
          <slot>{this.label}</slot>
          <ods-icon name="chevron-down" />
        </button>
      </Host>
    );
  }
}
