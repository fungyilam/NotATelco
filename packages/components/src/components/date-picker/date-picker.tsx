/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-date-picker',
  styleUrl: 'date-picker.css',
  shadow: true,
})
export class OdsDatePicker {

  @Prop() label = "Date";
  @Prop({ mutable: true }) value = "";
  @State() open = false;
  @State() cursor = new Date();
  @Event() odsChange: EventEmitter<string>;

  private monthLabel() {
    return new Intl.DateTimeFormat('en', { month: 'long', year: 'numeric' }).format(this.cursor);
  }

  private cells() {
    const year = this.cursor.getFullYear();
    const month = this.cursor.getMonth();
    const first = new Date(year, month, 1);
    const start = (first.getDay() + 6) % 7;
    const days = new Date(year, month + 1, 0).getDate();
    const cells: Array<Date | null> = Array.from({ length: start }, () => null);
    for (let day = 1; day <= days; day += 1) cells.push(new Date(year, month, day));
    return cells;
  }

  private iso(date: Date) {
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return date.getFullYear() + '-' + month + '-' + day;
  }

  private pick(date: Date) {
    this.value = this.iso(date);
    this.open = false;
    this.odsChange.emit(this.value);
  }

  private move(delta: number) {
    this.cursor = new Date(this.cursor.getFullYear(), this.cursor.getMonth() + delta, 1);
  }

  render() {
    return (
      <Host>
        <label>
          <span>{this.label}</span>
          <span class="control">
            <input readonly value={this.value} placeholder="YYYY-MM-DD" onClick={() => (this.open = true)} aria-haspopup="dialog" />
            <button type="button" aria-label="Open calendar" onClick={() => (this.open = !this.open)}><ods-icon name="calendar" /></button>
          </span>
        </label>
        {this.open ? (
          <div role="dialog" aria-label={this.monthLabel()} class="calendar">
            <header>
              <button type="button" aria-label="Previous month" onClick={() => this.move(-1)}><ods-icon name="chevron-left" /></button>
              <strong>{this.monthLabel()}</strong>
              <button type="button" aria-label="Next month" onClick={() => this.move(1)}><ods-icon name="chevron-right" /></button>
            </header>
            <div class="grid">
              {['Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su'].map((day) => <span class="dow">{day}</span>)}
              {this.cells().map((date) => date ? (
                <button type="button" aria-pressed={this.value === this.iso(date) ? 'true' : 'false'} onClick={() => this.pick(date)}>{date.getDate()}</button>
              ) : <span />)}
            </div>
          </div>
        ) : null}
      </Host>
    );
  }
}
