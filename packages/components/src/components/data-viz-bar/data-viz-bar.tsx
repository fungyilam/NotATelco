import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-data-viz-bar',
  styleUrl: 'data-viz-bar.css',
  shadow: true,
})
export class OdsDataVizBar {

  @Prop() label = "Data Viz - Bar Chart";
  @Prop() data = '[{"label":"Mon","value":40},{"label":"Tue","value":65},{"label":"Wed","value":50},{"label":"Thu","value":80}]';

  private parsed(): Array<{ label: string; value: number }> {
    try { return JSON.parse(this.data); } catch { return []; }
  }

  render() {
    const series = this.parsed();
    const max = Math.max(...series.map((item) => item.value), 1);
    const width = 320;
    const height = 160;
    const gap = 12;
    const barWidth = (width - gap * (series.length + 1)) / Math.max(series.length, 1);
    return (
      <Host>
        <figure>
          <figcaption>{this.label}</figcaption>
          <svg viewBox={"0 0 " + width + " " + height} role="img" aria-label={this.label}>
            {series.map((item, index) => {
              const barHeight = (item.value / max) * (height - 28);
              const x = gap + index * (barWidth + gap);
              const y = height - 20 - barHeight;
              return <rect x={x} y={y} width={barWidth} height={barHeight} rx="6" />;
            })}
          </svg>
        </figure>
      </Host>
    );
  }
}
