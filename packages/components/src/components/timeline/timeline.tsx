import { Component, Prop, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-timeline',
  styleUrl: 'timeline.css',
  shadow: true,
})
export class OdsTimeline {

  @Prop() items = '[{"time":"09:00","title":"Order placed","body":"We received the request."},{"time":"12:30","title":"On the way","body":"The courier picked it up."}]';

  private parsed(): Array<{ time: string; title: string; body: string }> {
    try { return JSON.parse(this.items); } catch { return []; }
  }

  render() {
    return (
      <Host>
        <ol>
          {this.parsed().map((item) => (
            <li><time>{item.time}</time><strong>{item.title}</strong><p>{item.body}</p></li>
          ))}
        </ol>
      </Host>
    );
  }
}
