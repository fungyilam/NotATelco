/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-button',
  styleUrl: 'button.css',
  shadow: true,
})
export class OdsButton {

  /** Primary, secondary, outline, subtle, or ghost. */
  @Prop({ reflect: true }) variant: 'primary' | 'secondary' | 'outline' | 'subtle' | 'ghost' = 'primary';
  /** Large is 64px tall. Small is 48px tall. */
  @Prop({ reflect: true }) size: 'large' | 'small' = 'large';
  /** Text Wrap axis from the ODS button set. */
  @Prop({ reflect: true }) textWrap = false;
  /** Standard keeps the label. Icon only is a square control. */
  @Prop({ reflect: true }) buttonType: 'standard' | 'icon-only' = 'standard';
  @Prop({ reflect: true }) loading = false;
  @Prop({ reflect: true }) disabled = false;
  @Prop() type: 'button' | 'submit' | 'reset' = 'button';

  render() {
    return (
      <Host>
        <button
          class={{
            button: true,
            [this.variant]: true,
            [this.size]: true,
            wrap: this.textWrap,
            'icon-only': this.buttonType === 'icon-only',
          }}
          type={this.type}
          disabled={this.disabled || this.loading}
          aria-busy={this.loading ? 'true' : null}
        >
          {this.loading ? <span class="spinner" aria-hidden="true" /> : null}
          <span class="content"><slot /></span>
        </button>
      </Host>
    );
  }
}
