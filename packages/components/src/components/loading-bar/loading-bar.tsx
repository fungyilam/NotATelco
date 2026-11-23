import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-loading-bar',
  styleUrl: 'loading-bar.css',
  shadow: true,
})
export class OdsLoadingBar {

  @Prop() label = "Loading";
  @Prop() value?: number;

  render() {
    const determinate = typeof this.value === 'number';
    return (
      <Host role="progressbar" aria-label={this.label} aria-valuemin="0" aria-valuemax="100" aria-valuenow={determinate ? this.value : undefined}>
        <span class={{ bar: true, indeterminate: !determinate }} style={determinate ? { width: this.value + '%' } : undefined} />
      </Host>
    );
  }
}
