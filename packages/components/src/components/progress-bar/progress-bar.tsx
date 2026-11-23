/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-progress-bar',
  styleUrl: 'progress-bar.css',
  shadow: true,
})
export class OdsProgressBar {

  @Prop() label = "Progress";
  @Prop() value = 40;
  @Prop() max = 100;

  render() {
    const percent = Math.max(0, Math.min(100, (this.value / this.max) * 100));
    return (
      <Host>
        <div class="row"><span>{this.label}</span><span>{Math.round(percent)}%</span></div>
        <div role="progressbar" aria-valuemin="0" aria-valuemax={this.max} aria-valuenow={this.value} aria-label={this.label}>
          <span style={{ width: percent + '%' }} />
        </div>
      </Host>
    );
  }
}
