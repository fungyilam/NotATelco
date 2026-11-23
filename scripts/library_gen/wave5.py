from common import emit, story

MPL = "/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */\n"
H = "import { Component, Prop, h, Host } from '@stencil/core';"


def register():
    emit(
        "table", "OdsTable", "ods-table",
        MPL + "import { Component, Prop, State, h, Host } from '@stencil/core';",
        """
  @Prop() caption = "Results";
  @Prop() columns = '[{"key":"name","label":"Name"},{"key":"status","label":"Status"},{"key":"owner","label":"Owner"}]';
  @Prop() rows = '[{"name":"MagentaMobil","status":"Active","owner":"Ada"},{"name":"Home Internet","status":"Pending","owner":"Kai"},{"name":"TV","status":"Paused","owner":"Noa"}]';
  @State() sortKey = "";
  @State() sortDir: 'asc' | 'desc' = 'asc';

  private parsedColumns(): Array<{ key: string; label: string }> {
    try { return JSON.parse(this.columns); } catch { return []; }
  }

  private parsedRows(): Array<Record<string, string>> {
    try { return JSON.parse(this.rows); } catch { return []; }
  }

  private sorted() {
    const rows = this.parsedRows().slice();
    if (!this.sortKey) return rows;
    const dir = this.sortDir === 'asc' ? 1 : -1;
    return rows.sort((a, b) => String(a[this.sortKey] ?? '').localeCompare(String(b[this.sortKey] ?? '')) * dir);
  }

  private sort(key: string) {
    this.sortDir = this.sortKey === key && this.sortDir === 'asc' ? 'desc' : 'asc';
    this.sortKey = key;
  }

  render() {
    const columns = this.parsedColumns();
    return (
      <Host>
        <table>
          <caption>{this.caption}</caption>
          <thead>
            <tr>
              {columns.map((column) => (
                <th aria-sort={this.sortKey === column.key ? (this.sortDir === 'asc' ? 'ascending' : 'descending') : 'none'}>
                  <button type="button" onClick={() => this.sort(column.key)}>{column.label}</button>
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {this.sorted().map((row) => (
              <tr>{columns.map((column) => <td>{row[column.key]}</td>)}</tr>
            ))}
          </tbody>
        </table>
      </Host>
    );
  }
""",
        """
table { width: 100%; border-collapse: collapse; }
caption { text-align: left; font-weight: var(--ods-typography-body-m-bold-weight); margin-bottom: 8px; }
th, td { text-align: left; padding: 12px 8px; border-bottom: 1px solid var(--ods-colours-basic-stroke-subtle); }
th button { border: 0; background: transparent; color: inherit; font: inherit; font-weight: var(--ods-typography-body-m-bold-weight); cursor: pointer; padding: 0; }
""",
        story("Wave 5/Table", "ods-table", '<ods-table></ods-table>'),
        {"figma": "Table", "page": "2635:84518", "tag": "ods-table", "scale": "table", "wave": "5"},
    )

    emit(
        "date-picker", "OdsDatePicker", "ods-date-picker",
        MPL + "import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';",
        """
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
""",
        """
:host { position: relative; display: inline-block; }
label { display: grid; gap: 8px; }
.control { display: flex; align-items: center; min-height: 48px; border: 1.5px solid var(--ods-colours-basic-stroke-subtle); border-radius: var(--ods-radius-small); padding: 0 8px 0 16px; }
input { border: 0; background: transparent; color: inherit; font: inherit; width: 140px; }
button { border: 0; background: transparent; color: inherit; cursor: pointer; }
.calendar { position: absolute; z-index: 4; margin-top: 8px; padding: 12px; width: 280px; border-radius: var(--ods-radius-small); background: var(--ods-colours-basic-background-elevated); box-shadow: var(--ods-elevation-shadow); }
header { display: flex; justify-content: space-between; align-items: center; }
.grid { display: grid; grid-template-columns: repeat(7, 1fr); gap: 4px; margin-top: 8px; }
.grid button, .dow { height: 32px; border-radius: var(--ods-radius-full); }
.grid button[aria-pressed='true'] { background: var(--ods-colours-basic-accent); color: var(--ods-colours-basic-text-on-accent); }
.dow { display: grid; place-items: center; color: var(--ods-colours-basic-text-recessive); font-size: 12px; }
""",
        story("Wave 5/Date Picker", "ods-date-picker", '<ods-date-picker></ods-date-picker>'),
        {"figma": "Date Picker", "page": "52939:12559", "tag": "ods-date-picker", "scale": "date-picker", "wave": "5"},
    )

    emit(
        "time-picker", "OdsTimePicker", "ods-time-picker",
        "import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';",
        """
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
""",
        """
:host { position: relative; display: inline-block; }
label { display: grid; gap: 8px; }
.control { display: flex; align-items: center; min-height: 48px; border: 1.5px solid var(--ods-colours-basic-stroke-subtle); border-radius: var(--ods-radius-small); padding: 0 8px 0 16px; }
input { border: 0; background: transparent; color: inherit; width: 80px; font: inherit; }
.panel { position: absolute; z-index: 4; display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 8px; padding: 8px; height: 220px; background: var(--ods-colours-basic-background-elevated); border-radius: var(--ods-radius-small); box-shadow: var(--ods-elevation-shadow); }
ul { list-style: none; margin: 0; padding: 0; overflow: auto; }
button { border: 0; background: transparent; color: inherit; cursor: pointer; min-width: 48px; min-height: 32px; border-radius: var(--ods-radius-full); }
button[aria-pressed='true'] { background: var(--ods-colours-basic-accent); color: var(--ods-colours-basic-text-on-accent); }
""",
        story("Wave 5/Time Picker", "ods-time-picker", '<ods-time-picker value="09:30"></ods-time-picker>'),
        {"figma": "Time Picker", "page": "60470:11557", "tag": "ods-time-picker", "scale": "none", "wave": "5"},
    )

    chart("data-viz-bar", "OdsDataVizBar", "ods-data-viz-bar", "Data Viz - Bar Chart", "83687:2224", "bar")
    chart("data-viz-line", "OdsDataVizLine", "ods-data-viz-line", "Data Viz - Line Chart", "83685:141", "line")
    chart("data-viz-donut", "OdsDataVizDonut", "ods-data-viz-donut", "Data Viz - Donut Chart", "96712:2258", "donut")
    chart("data-viz-speedometer", "OdsDataVizSpeedometer", "ods-data-viz-speedometer", "Data Viz - Speedometer", "96963:33772", "speedometer")
    chart("sparkline", "OdsSparkline", "ods-sparkline", "Sparkline", "19181:47941", "sparkline")

    emit(
        "ai-prompts", "OdsAiPrompts", "ods-ai-prompts",
        "import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';",
        """
  @Prop() label = "Ask";
  @Prop() suggestions = '["Summarise my bill","Compare tariffs","Explain roaming"]';
  @State() text = "";
  @Event() odsSubmit: EventEmitter<string>;

  private parsed(): string[] {
    try { return JSON.parse(this.suggestions); } catch { return []; }
  }

  private send(value: string) {
    const next = value.trim();
    if (!next) return;
    this.text = "";
    this.odsSubmit.emit(next);
  }

  render() {
    return (
      <Host>
        <div class="suggestions">
          {this.parsed().map((item) => <button type="button" onClick={() => this.send(item)}>{item}</button>)}
        </div>
        <form onSubmit={(event) => { event.preventDefault(); this.send(this.text); }}>
          <label>
            <span class="sr">{this.label}</span>
            <textarea rows={2} value={this.text} placeholder="Ask a question" onInput={(event) => (this.text = (event.target as HTMLTextAreaElement).value)} />
          </label>
          <ods-button type="submit" size="small"><ods-icon name="sparkle" /> Send</ods-button>
        </form>
      </Host>
    );
  }
""",
        """
:host { display: grid; gap: 12px; }
.suggestions, form { display: flex; flex-wrap: wrap; gap: 8px; align-items: end; }
.suggestions button { min-height: 40px; border-radius: var(--ods-radius-full); border: 1px solid var(--ods-colours-basic-stroke-subtle); background: var(--ods-colours-basic-background); color: inherit; padding: 0 12px; cursor: pointer; }
textarea { min-width: 240px; border-radius: var(--ods-radius-small); border: 1.5px solid var(--ods-colours-basic-stroke-subtle); background: transparent; color: inherit; font: inherit; padding: 8px 12px; }
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
""",
        story("Wave 5/AI Prompts", "ods-ai-prompts", '<div style="width:560px"><ods-ai-prompts></ods-ai-prompts></div>'),
        {"figma": "AI Prompts", "page": "70153:108", "tag": "ods-ai-prompts", "scale": "none", "wave": "5"},
    )

    emit(
        "video-player", "OdsVideoPlayer", "ods-video-player",
        "import { Component, Prop, State, h, Host } from '@stencil/core';",
        """
  @Prop() src = "";
  @Prop() poster = "";
  @Prop() label = "Video";
  @State() playing = false;
  @State() progress = 0;
  private media?: HTMLVideoElement;

  private toggle = () => {
    if (!this.media) return;
    if (this.media.paused) {
      void this.media.play();
      this.playing = true;
    } else {
      this.media.pause();
      this.playing = false;
    }
  };

  private onTime = () => {
    if (!this.media || !this.media.duration) return;
    this.progress = (this.media.currentTime / this.media.duration) * 100;
  };

  private seek = (event: Event) => {
    if (!this.media || !this.media.duration) return;
    const next = Number((event.target as HTMLInputElement).value);
    this.media.currentTime = (next / 100) * this.media.duration;
    this.progress = next;
  };

  render() {
    return (
      <Host>
        <figure>
          <video ref={(element) => (this.media = element)} poster={this.poster} aria-label={this.label} onTimeUpdate={this.onTime} onPlay={() => (this.playing = true)} onPause={() => (this.playing = false)}>
            {this.src ? <source src={this.src} /> : null}
          </video>
          <div class="controls">
            <button type="button" aria-label={this.playing ? 'Pause' : 'Play'} onClick={this.toggle}><ods-icon name={this.playing ? 'pause' : 'play'} /></button>
            <input type="range" min="0" max="100" value={this.progress} aria-label="Seek" onInput={this.seek} />
          </div>
        </figure>
      </Host>
    );
  }
""",
        """
figure { margin: 0; background: #000; border-radius: var(--ods-radius-small); overflow: hidden; }
video { display: block; width: 100%; max-height: 360px; background: #111; }
.controls { display: flex; gap: 8px; align-items: center; padding: 8px; color: white; }
button { width: 40px; height: 40px; border: 0; border-radius: var(--ods-radius-full); background: transparent; color: inherit; cursor: pointer; }
input { flex: 1; }
""",
        story("Wave 5/Video Player", "ods-video-player", '<div style="width:480px"><ods-video-player label="Product film"></ods-video-player></div>'),
        {"figma": "Video Player", "page": "70144:8585", "tag": "ods-video-player", "scale": "none", "wave": "5"},
    )


def chart(folder, class_name, tag, figma, page, kind):
    if kind == "bar":
        body = '''
  @Prop() label = "%s";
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
''' % figma
    elif kind in ("line", "sparkline"):
        caption = "" if kind == "sparkline" else "<figcaption>{this.label}</figcaption>"
        height = 72 if kind == "sparkline" else 160
        body = '''
  @Prop() label = "%s";
  @Prop() data = '[{"label":"Mon","value":40},{"label":"Tue","value":65},{"label":"Wed","value":50},{"label":"Thu","value":80}]';

  private parsed(): Array<{ label: string; value: number }> {
    try { return JSON.parse(this.data); } catch { return []; }
  }

  render() {
    const series = this.parsed();
    const max = Math.max(...series.map((item) => item.value), 1);
    const width = 320;
    const height = %d;
    const points = series.map((item, index) => {
      const x = series.length === 1 ? width / 2 : (index / (series.length - 1)) * (width - 16) + 8;
      const y = height - 12 - (item.value / max) * (height - 24);
      return x + "," + y;
    }).join(" ");
    return (
      <Host>
        <figure>
          %s
          <svg viewBox={"0 0 " + width + " " + height} role="img" aria-label={this.label}>
            <polyline points={points} />
          </svg>
        </figure>
      </Host>
    );
  }
''' % (figma, height, caption)
    else:
        sweep = "circumference * 0.75" if kind == "speedometer" else "circumference"
        body = '''
  @Prop() label = "%s";
  @Prop() value = 64;

  render() {
    const amount = Math.max(0, Math.min(100, this.value));
    const radius = 52;
    const circumference = 2 * Math.PI * radius;
    const dash = (amount / 100) * %s;
    return (
      <Host>
        <figure>
          <figcaption>{this.label}</figcaption>
          <svg viewBox="0 0 160 120" role="img" aria-label={this.label}>
            <circle cx="80" cy="78" r={radius} class="track" />
            <circle cx="80" cy="78" r={radius} class="value" stroke-dasharray={dash + " " + circumference} />
            <text x="80" y="84" text-anchor="middle">{amount}%%</text>
          </svg>
        </figure>
      </Host>
    );
  }
''' % (figma, sweep)
    css = """
figure { margin: 0; display: grid; gap: 8px; }
svg { width: 100%; height: auto; }
rect, polyline, .value { stroke: var(--ods-colours-basic-accent); fill: var(--ods-colours-basic-accent); }
polyline, .value, .track { fill: none; stroke-width: 4; }
.track { stroke: var(--ods-colours-basic-background-subtle); }
text { fill: var(--ods-colours-basic-text); font-size: 18px; font-weight: 700; }
"""
    if kind == "speedometer":
        css += ".value, .track { transform-origin: 80px 78px; transform: rotate(135deg); }\n"
    emit(
        folder, class_name, tag, H, body, css,
        story("Wave 5/" + figma, tag, "<%s></%s>" % (tag, tag)),
        {"figma": figma, "page": page, "tag": tag, "scale": "none", "wave": "5"},
    )
