/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Element, State, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-tabs',
  styleUrl: 'tabs.css',
  shadow: true,
})
export class OdsTabs {

  @Element() host: HTMLElement;
  @State() selected = 0;

  private tabs(): HTMLElement[] {
    return Array.from(this.host.querySelectorAll('ods-tab'));
  }

  private panels(): HTMLElement[] {
    return Array.from(this.host.querySelectorAll('ods-tab-panel'));
  }

  componentDidLoad() {
    this.sync();
  }

  private sync() {
    this.tabs().forEach((tab, index) => tab.toggleAttribute('selected', index === this.selected));
    this.panels().forEach((panel, index) => panel.toggleAttribute('hidden', index !== this.selected));
  }

  private pick(index: number) {
    const count = this.tabs().length;
    this.selected = (index + count) % count;
    this.sync();
  }

  private onClick = (event: Event) => {
    const tabs = this.tabs();
    const index = tabs.findIndex((tab) => tab === event.target || tab.contains(event.target as Node));
    if (index >= 0) this.pick(index);
  };

  private onKey = (event: KeyboardEvent) => {
    if (event.key === 'ArrowRight') this.pick(this.selected + 1);
    if (event.key === 'ArrowLeft') this.pick(this.selected - 1);
  };

  render() {
    return (
      <Host>
        <div role="tablist" onClick={this.onClick} onKeyDown={this.onKey}><slot name="tab" /></div>
        <slot />
      </Host>
    );
  }
}
