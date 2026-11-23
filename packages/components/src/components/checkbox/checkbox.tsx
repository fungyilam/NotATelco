/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, Event, EventEmitter, AttachInternals, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-checkbox',
  styleUrl: 'checkbox.css',
  shadow: true,
  formAssociated: true,
})
export class OdsCheckbox {

  @AttachInternals() internals: ElementInternals;
  @Prop({ mutable: true, reflect: true }) checked = false;
  @Prop() disabled = false;
  @Prop() name = "";
  @Prop() value = "checkbox";
  @Event() odsChange: EventEmitter<boolean>;

  componentWillLoad() {
    this.internals.setFormValue(this.checked ? this.value : null);
  }

  private onChange = (event: Event) => {
    this.checked = (event.target as HTMLInputElement).checked;
    this.internals.setFormValue(this.checked ? this.value : null);
    this.odsChange.emit(this.checked);
  };

  render() {
    return (
      <Host>
        <label>
          <input type="checkbox" name={this.name} value={this.value} checked={this.checked} disabled={this.disabled} onChange={this.onChange} />
          <span class="box" aria-hidden="true" />
          <span><slot /></span>
        </label>
      </Host>
    );
  }
}
