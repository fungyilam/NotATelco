/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-alert',
  styleUrl: 'alert.css',
  shadow: true,
})
export class OdsAlert {

  @Prop({ reflect: true }) variant: 'info' | 'success' | 'warning' | 'error' = 'info';
  @Prop() heading = "Alerts & Notifications";

  @Prop({ reflect: true, mutable: true }) open = true;
  @Event() odsClose: EventEmitter<void>;
  private close = () => { this.open = false; this.odsClose.emit(); };

  render() {
    if (!this.open) return <Host />;
    return (
      <Host role="status">
        <div class={this.variant}>
          <ods-icon name={this.variant === 'error' ? 'error' : this.variant === 'warning' ? 'warning' : this.variant === 'success' ? 'success' : 'info'} />
          <div>
            <strong>{this.heading}</strong>
            <slot />
          </div>
          <button type="button" aria-label="Dismiss" onClick={this.close}><ods-icon name="close" /></button>
        </div>
      </Host>
    );
  }
}
