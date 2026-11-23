/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, h, Host, Element, Event, EventEmitter } from '@stencil/core';

@Component({
  tag: 'ods-radio-group',
  styleUrl: 'radio-group.css',
  shadow: true,
})
export class OdsRadioGroup {

  @Element() host: HTMLElement;
  @Prop() legend = 'Choose one';
  @Prop() name = 'ods-radio';
  @Prop({ mutable: true }) value = '';
  @Event() odsChange: EventEmitter<string>;

  private onChange = (event: Event) => {
    const target = event.target as HTMLInputElement | null;
    if (!target || target.type !== 'radio') return;
    this.value = target.value;
    this.odsChange.emit(this.value);
  };

  componentDidRender() {
    this.host.querySelectorAll('ods-radio-button').forEach((node) => {
      node.setAttribute('name', this.name);
    });
  }

  render() {
    return (
      <Host onChange={this.onChange}>
        <fieldset>
          <legend>{this.legend}</legend>
          <div role="radiogroup" aria-label={this.legend}><slot /></div>
        </fieldset>
      </Host>
    );
  }
}
