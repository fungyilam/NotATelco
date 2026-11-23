import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-card-carousel',
  styleUrl: 'card-carousel.css',
  shadow: true,
})
export class OdsCardCarousel {

  @Prop() heading = "Card - Carousel";
  @Prop() description = "Scroll related cards.";

  render() {

    return (
      <Host>
        <div class="scroller" aria-label={this.heading}><slot /></div>
      </Host>
    );
  }
}
