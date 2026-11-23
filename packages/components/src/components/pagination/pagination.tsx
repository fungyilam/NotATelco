/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-pagination',
  styleUrl: 'pagination.css',
  shadow: true,
})
export class OdsPagination {

  @Prop() page = 1;
  @Prop() pages = 5;
  @Prop() label = "Pagination";
  @Event() odsChange: EventEmitter<number>;

  private go = (page: number) => {
    if (page < 1 || page > this.pages || page === this.page) return;
    this.odsChange.emit(page);
  };

  render() {
    const items = Array.from({ length: this.pages }, (_, index) => index + 1);
    return (
      <Host>
        <nav aria-label={this.label}>
          <button type="button" aria-label="Previous page" disabled={this.page <= 1} onClick={() => this.go(this.page - 1)}><ods-icon name="chevron-left" /></button>
          {items.map((item) => (
            <button type="button" aria-current={item === this.page ? 'page' : undefined} onClick={() => this.go(item)}>{item}</button>
          ))}
          <button type="button" aria-label="Next page" disabled={this.page >= this.pages} onClick={() => this.go(this.page + 1)}><ods-icon name="chevron-right" /></button>
        </nav>
      </Host>
    );
  }
}
