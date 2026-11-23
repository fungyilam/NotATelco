/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, Element, Listen, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-accordion',
  styleUrl: 'accordion.css',
  shadow: true,
})
export class OdsAccordion {

  @Element() host: HTMLElement;
  @Prop() multiple = false;

  @Listen('odsToggle')
  onToggle(event: CustomEvent<boolean>) {
    if (this.multiple || !event.detail) return;
    const current = event.target as HTMLElement;
    this.host.querySelectorAll('ods-accordion-item').forEach((item) => {
      if (item !== current) item.removeAttribute('open');
    });
  }

  render() {
    return <Host><slot /></Host>;
  }
}
