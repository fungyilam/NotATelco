import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-non-modal-dialog',
  styleUrl: 'non-modal-dialog.css',
  shadow: true,
})
export class OdsNonModalDialog {

  @Prop({ reflect: true, mutable: true }) open = false;
  @Prop() heading = "Non-modal Dialog";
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
          
          <section role="dialog" aria-modal="false" aria-label={this.heading} class="panel">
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
