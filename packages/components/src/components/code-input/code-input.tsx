import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-code-input',
  styleUrl: 'code-input.css',
  shadow: true,
})
export class OdsCodeInput {

  @Prop() label = "Security code";
  @Prop() length = 6;
  @State() digits: string[] = [];
  @Event() odsComplete: EventEmitter<string>;

  componentWillLoad() {
    this.digits = Array.from({ length: this.length }, () => '');
  }

  private write(index: number, raw: string, inputs: HTMLInputElement[]) {
    const chars = raw.replace(/\s/g, '').split('');
    const next = this.digits.slice();
    chars.forEach((char, offset) => {
      if (index + offset < next.length) next[index + offset] = char.slice(-1);
    });
    this.digits = next;
    const focusAt = Math.min(index + chars.length, inputs.length - 1);
    inputs[focusAt]?.focus();
    if (next.every((digit) => digit)) this.odsComplete.emit(next.join(''));
  }

  render() {
    return (
      <Host>
        <fieldset>
          <legend>{this.label}</legend>
          <div>
            {this.digits.map((digit, index) => (
              <input
                inputmode="numeric"
                maxlength={1}
                aria-label={'Digit ' + (index + 1)}
                value={digit}
                onInput={(event) => {
                  const field = event.target as HTMLInputElement;
                  const inputs = Array.from((field.parentElement as HTMLElement).querySelectorAll('input'));
                  this.write(index, field.value, inputs);
                }}
                onKeyDown={(event) => {
                  if (event.key !== 'Backspace' || digit) return;
                  const field = event.target as HTMLInputElement;
                  const inputs = Array.from((field.parentElement as HTMLElement).querySelectorAll('input'));
                  inputs[index - 1]?.focus();
                }}
              />
            ))}
          </div>
        </fieldset>
      </Host>
    );
  }
}
