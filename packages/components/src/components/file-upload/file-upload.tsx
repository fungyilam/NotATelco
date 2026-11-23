import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-file-upload',
  styleUrl: 'file-upload.css',
  shadow: true,
})
export class OdsFileUpload {

  @Prop() label = "Upload a file";
  @Prop() accept = "";
  @State() files: string[] = [];
  @Event() odsChange: EventEmitter<string[]>;

  private add(list: FileList | null) {
    if (!list) return;
    this.files = [...this.files, ...Array.from(list).map((file) => file.name)];
    this.odsChange.emit(this.files);
  }

  render() {
    return (
      <Host>
        <label
          onDragOver={(event) => event.preventDefault()}
          onDrop={(event) => { event.preventDefault(); this.add(event.dataTransfer?.files || null); }}
        >
          <ods-icon name="upload" />
          <span>{this.label}</span>
          <input type="file" accept={this.accept} multiple onChange={(event) => this.add((event.target as HTMLInputElement).files)} />
        </label>
        <ul>
          {this.files.map((name, index) => (
            <li>
              {name}
              <button type="button" aria-label={'Remove ' + name} onClick={() => { this.files = this.files.filter((_, item) => item !== index); this.odsChange.emit(this.files); }}>Remove</button>
            </li>
          ))}
        </ul>
      </Host>
    );
  }
}
