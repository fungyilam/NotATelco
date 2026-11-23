import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-accordion-item',
  styleUrl: 'accordion-item.css',
  shadow: true,
})
export class OdsAccordionItem {

  @Prop() heading = "Section";
  @Prop({ reflect: true, mutable: true }) open = false;
  @Event() odsToggle: EventEmitter<boolean>;

  private toggle = () => {
    this.open = !this.open;
    this.odsToggle.emit(this.open);
  };

  render() {
    return (
      <Host>
        <h3>
          <button type="button" aria-expanded={this.open ? 'true' : 'false'} onClick={this.toggle}>
            {this.heading}
            <ods-icon name={this.open ? 'chevron-up' : 'chevron-down'} />
          </button>
        </h3>
        {this.open ? <div class="panel"><slot /></div> : null}
      </Host>
    );
  }
}
