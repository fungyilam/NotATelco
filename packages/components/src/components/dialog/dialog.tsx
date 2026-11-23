/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-dialog',
  styleUrl: 'dialog.css',
  shadow: true,
})
export class OdsDialog {

  @Prop({ reflect: true, mutable: true }) open = false;
  @Prop() heading = "Dialog";
  @Event() odsClose: EventEmitter<void>;

  private close = () => {
    this.open = false;
    this.odsClose.emit();
  };

  private onKey = (event: KeyboardEvent) => {
    if (event.key === 'Escape') this.close();
  };

  render() {
    if (!this.open) return <Host />;
    return (
      <Host>
        <div class="layer" onKeyDown={this.onKey}>
          <button class="dim" type="button" aria-label="Close" onClick={this.close} />
          <section role="dialog" aria-modal="true" aria-label={this.heading} class="panel">
            <header>
              <h2>{this.heading}</h2>
              <ods-icon-button label="Close" onClick={this.close}></ods-icon-button>
            </header>
            <div class="body"><slot /></div>
            <footer><slot name="footer" /></footer>
          </section>
        </div>
      </Host>
    );
  }
}
