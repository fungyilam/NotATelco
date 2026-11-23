import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-ai-prompts',
  styleUrl: 'ai-prompts.css',
  shadow: true,
})
export class OdsAiPrompts {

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
}
