import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-carousel-timer',
  styleUrl: 'carousel-timer.css',
  shadow: true,
})
export class OdsCarouselTimer {

  @Prop() duration = 5000;
  @Prop() label = "Next slide";
  @State() progress = 0;
  @Event() odsComplete: EventEmitter<void>;
  private timer = 0;

  componentDidLoad() {
    const started = Date.now();
    this.timer = window.setInterval(() => {
      this.progress = Math.min(100, ((Date.now() - started) / this.duration) * 100);
      if (this.progress >= 100) {
        window.clearInterval(this.timer);
        this.odsComplete.emit();
      }
    }, 50);
  }

  disconnectedCallback() {
    window.clearInterval(this.timer);
  }

  render() {
    return (
      <Host>
        <div role="progressbar" aria-label={this.label} aria-valuemin="0" aria-valuemax="100" aria-valuenow={Math.round(this.progress)}>
          <span style={{ width: this.progress + '%' }} />
        </div>
      </Host>
    );
  }
}
