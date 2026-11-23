/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, Event, EventEmitter, AttachInternals, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-search',
  styleUrl: 'search.css',
  shadow: true,
  formAssociated: true,
})
export class OdsSearch {

  @AttachInternals() internals: ElementInternals;
  @Prop() label = 'Search';
  @Prop() placeholder = 'Search';
  @Prop() helperText = "";
  @Prop() errorText = "";
  @Prop({ mutable: true }) value = "";
  @Prop() disabled = false;
  @Prop() required = false;
  @Prop() name = 'search';
  @Event() odsChange: EventEmitter<string>;

  componentWillLoad() {
    this.internals.setFormValue(this.value);
  }

  private onInput = (event: Event) => {
    this.value = (event.target as HTMLInputElement).value;
    this.internals.setFormValue(this.value);
    this.odsChange.emit(this.value);
  };

  render() {
    const invalid = Boolean(this.errorText);
    const described = this.errorText || this.helperText;
    return (
      <Host>
        <label class={{ field: true, inline: false, invalid }}>
          <span>{this.label}</span>
          <span class="control">
            <ods-icon name="search" />
            <input type="search"
              name={this.name}
              placeholder={this.placeholder}
              value={this.value}
              disabled={this.disabled}
              required={this.required}
              aria-invalid={invalid ? 'true' : 'false'}
              aria-describedby={described ? 'hint' : undefined}
              onInput={this.onInput}
            />
          </span>
          {described ? <small id="hint">{this.errorText || this.helperText}</small> : null}
        </label>
      </Host>
    );
  }
}
