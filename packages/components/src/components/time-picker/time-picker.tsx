import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-time-picker',
  styleUrl: 'time-picker.css',
  shadow: true,
})
export class OdsTimePicker {

  @Prop() label = "Time";
  @Prop({ mutable: true }) value = "09:00";
  @State() open = false;
  @Event() odsChange: EventEmitter<string>;

  private hours = Array.from({ length: 24 }, (_, hour) => String(hour).padStart(2, '0'));
  private minutes = ['00', '15', '30', '45'];

  private current() {
    const [hour = '09', minute = '00'] = (this.value || '09:00').split(':');
    return { hour, minute };
  }

  private set(part: 'hour' | 'minute', next: string) {
    const current = this.current();
    current[part] = next;
    this.value = current.hour + ':' + current.minute;
    this.odsChange.emit(this.value);
  }

  render() {
    const current = this.current();
    return (
      <Host>
        <label>
          <span>{this.label}</span>
          <span class="control">
            <input readonly value={this.value} onClick={() => (this.open = true)} />
            <button type="button" aria-label="Open time picker" onClick={() => (this.open = !this.open)}><ods-icon name="clock" /></button>
          </span>
        </label>
        {this.open ? (
          <div class="panel" role="dialog" aria-label="Choose a time">
            <ul>
              {this.hours.map((hour) => <li><button type="button" aria-pressed={hour === current.hour ? 'true' : 'false'} onClick={() => this.set('hour', hour)}>{hour}</button></li>)}
            </ul>
            <ul>
              {this.minutes.map((minute) => <li><button type="button" aria-pressed={minute === current.minute ? 'true' : 'false'} onClick={() => this.set('minute', minute)}>{minute}</button></li>)}
            </ul>
          </div>
        ) : null}
      </Host>
    );
  }
}
