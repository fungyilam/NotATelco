import { Component, Prop, State, h, Host } from '@stencil/core';

@Component({
  tag: 'ods-video-player',
  styleUrl: 'video-player.css',
  shadow: true,
})
export class OdsVideoPlayer {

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
}
