/* Adapted interaction model from Telekom Scale (MPL-2.0). Visual spec: ODS OneID. */
import { Component, Prop, State, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-table',
  styleUrl: 'table.css',
  shadow: true,
})
export class OdsTable {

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
}
