import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-sparkline',
  styleUrl: 'sparkline.css',
  shadow: true,
})
export class OdsSparkline {

  @Prop() label = "Sparkline";
  @Prop() data = '[{"label":"Mon","value":40},{"label":"Tue","value":65},{"label":"Wed","value":50},{"label":"Thu","value":80}]';

  private parsed(): Array<{ label: string; value: number }> {
    try { return JSON.parse(this.data); } catch { return []; }
  }

  render() {
    const series = this.parsed();
    const max = Math.max(...series.map((item) => item.value), 1);
    const width = 320;
    const height = 72;
    const points = series.map((item, index) => {
      const x = series.length === 1 ? width / 2 : (index / (series.length - 1)) * (width - 16) + 8;
      const y = height - 12 - (item.value / max) * (height - 24);
      return x + "," + y;
    }).join(" ");
    return (
      <Host>
        <figure>
          
          <svg viewBox={"0 0 " + width + " " + height} role="img" aria-label={this.label}>
            <polyline points={points} />
          </svg>
        </figure>
      </Host>
    );
  }
}
