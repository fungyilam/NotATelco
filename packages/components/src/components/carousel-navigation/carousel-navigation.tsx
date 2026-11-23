import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-carousel-navigation',
  styleUrl: 'carousel-navigation.css',
  shadow: true,
})
export class OdsCarouselNavigation {

  @Prop() count = 4;
  @Prop() index = 0;
  @Prop() label = "Carousel";
  @Event() odsChange: EventEmitter<number>;

  private go(next: number) {
    const count = Math.max(this.count, 1);
    const index = (next + count) % count;
    this.odsChange.emit(index);
  }

  render() {
    return (
      <Host>
        <div role="group" aria-label={this.label}>
          <button type="button" aria-label="Previous" onClick={() => this.go(this.index - 1)}><ods-icon name="chevron-left" /></button>
          {Array.from({ length: this.count }, (_, dot) => (
            <button type="button" aria-label={'Go to item ' + (dot + 1)} aria-current={dot === this.index ? 'true' : undefined} onClick={() => this.go(dot)} />
          ))}
          <button type="button" aria-label="Next" onClick={() => this.go(this.index + 1)}><ods-icon name="chevron-right" /></button>
        </div>
      </Host>
    );
  }
}
