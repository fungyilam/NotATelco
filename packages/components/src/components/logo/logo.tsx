/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-logo',
  styleUrl: 'logo.css',
  shadow: true,
})
export class OdsLogo {

  @Prop() label = "Telekom";
  @Prop() href = "";

  render() {
    const mark = (
      <span class="mark">
        <svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="8" fill="#e20074" /><text x="24" y="32" text-anchor="middle" font-size="26" font-family="Arial, sans-serif" fill="white">T</text></svg>
        <span class="name">{this.label}</span>
      </span>
    );
    return <Host>{this.href ? <a href={this.href} aria-label={this.label}>{mark}</a> : mark}</Host>;
  }
}
