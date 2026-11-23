import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-rating-stars',
  styleUrl: 'rating-stars.css',
  shadow: true,
})
export class OdsRatingStars {

  @Prop() label = "Rating";
  @Prop() max = 5;
  @Prop({ mutable: true }) value = 0;
  @Prop() readonly = false;
  @Event() odsChange: EventEmitter<number>;

  private set(value: number) {
    if (this.readonly) return;
    this.value = value;
    this.odsChange.emit(value);
  }

  render() {
    const stars = Array.from({ length: this.max }, (_, index) => index + 1);
    return (
      <Host>
        <div role="radiogroup" aria-label={this.label}>
          {stars.map((star) => (
            <button type="button" class={{ on: star <= this.value }} role="radio" aria-checked={star === this.value ? 'true' : 'false'} aria-label={star + ' stars'} disabled={this.readonly} onClick={() => this.set(star)}>
              <ods-icon name="star" />
            </button>
          ))}
        </div>
      </Host>
    );
  }
}
