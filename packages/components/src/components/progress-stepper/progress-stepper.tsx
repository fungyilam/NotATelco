import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-progress-stepper',
  styleUrl: 'progress-stepper.css',
  shadow: true,
})
export class OdsProgressStepper {

  @Prop() steps = '[{"label":"Plan"},{"label":"Details"},{"label":"Confirm"}]';
  @Prop() current = 1;

  private parsed(): Array<{ label: string }> {
    try { return JSON.parse(this.steps); } catch { return []; }
  }

  render() {
    return (
      <Host>
        <ol>
          {this.parsed().map((step, index) => (
            <li aria-current={index === this.current ? 'step' : undefined} class={{ done: index < this.current }}>{index + 1}. {step.label}</li>
          ))}
        </ol>
      </Host>
    );
  }
}
