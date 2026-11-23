import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-data-viz-speedometer',
  styleUrl: 'data-viz-speedometer.css',
  shadow: true,
})
export class OdsDataVizSpeedometer {

  @Prop() label = "Data Viz - Speedometer";
  @Prop() value = 64;

  render() {
    const amount = Math.max(0, Math.min(100, this.value));
    const radius = 52;
    const circumference = 2 * Math.PI * radius;
    const dash = (amount / 100) * circumference * 0.75;
    return (
      <Host>
        <figure>
          <figcaption>{this.label}</figcaption>
          <svg viewBox="0 0 160 120" role="img" aria-label={this.label}>
            <circle cx="80" cy="78" r={radius} class="track" />
            <circle cx="80" cy="78" r={radius} class="value" stroke-dasharray={dash + " " + circumference} />
            <text x="80" y="84" text-anchor="middle">{amount}%</text>
          </svg>
        </figure>
      </Host>
    );
  }
}
