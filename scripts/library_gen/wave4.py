from common import emit, story

H = "import { Component, Prop, h, Host } from '@stencil/core';"
HE = "import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';"
CARD_CSS = """
.card {
  display: grid; gap: var(--ods-spacing-component-4);
  padding: var(--ods-spacing-component-5);
  border-radius: var(--ods-radius-small);
  background: var(--ods-colours-basic-background-elevated);
  border: 1px solid var(--ods-colours-basic-stroke-subtle);
  color: inherit; text-decoration: none;
}
.media { min-height: 120px; border-radius: var(--ods-radius-extra-small); background: var(--ods-colours-basic-background-subtle); display: grid; place-items: center; }
h3, p { margin: 0; }
p, small { color: var(--ods-colours-basic-text-recessive); }
.selected { outline: 2px solid var(--ods-colours-basic-accent); }
button.card, a.card { width: 100%; text-align: left; cursor: pointer; font: inherit; }
.row { display: flex; justify-content: space-between; align-items: center; gap: 12px; }
"""


def register():
    card("card-container", "OdsCardContainer", "ods-card-container", "Card - Container", "118996:17389", "card", "4", "A slot for any card content.")
    card("card-action", "OdsCardAction", "ods-card-action", "Card - Action", "118996:21295", "none", "4", "Open the details", action=True)
    card("card-choice", "OdsCardChoice", "ods-card-choice", "Card - Choice", "119028:4876", "none", "4", "Select this option", choice=True)
    card("card-carousel", "OdsCardCarousel", "ods-card-carousel", "Card - Carousel", "26121:4121", "carousel", "4", "Scroll related cards.", carousel=True)
    card("card-notification", "OdsCardNotification", "ods-card-notification", "Card - Notification", "11831:21708", "notification", "4", "A bill is ready.", notification=True)
    card("card-basic-image", "OdsCardBasicImage", "ods-card-basic-image", "Card - Basic - Image", "5605:2", "none", "4", "Image with a short description.", image=True)
    card("card-anchored-image", "OdsCardAnchoredImage", "ods-card-anchored-image", "Card - Anchored Image", "51280:3568", "none", "4", "The image stays anchored to the card edge.", image=True, anchored=True)
    card("card-feature", "OdsCardFeature", "ods-card-feature", "Card - Feature", "79454:25415", "none", "4", "Highlight a product feature.", image=True)
    card("card-product", "OdsCardProduct", "ods-card-product", "Card - Product", "65778:7269", "none", "4", "From €29.95 monthly.", image=True, price=True)
    card("card-promo", "OdsCardPromo", "ods-card-promo", "Card - Promo", "70154:2801", "none", "4", "Limited offer", image=True, promo=True)
    card("card-quick-action", "OdsCardQuickAction", "ods-card-quick-action", "Card - Quick Action", "12653:9762", "none", "4", "Pay a bill", action=True)
    card("card-widget", "OdsCardWidget", "ods-card-widget", "Card - Widget", "25973:43088", "none", "4", "Data used this month", widget=True)

    emit(
        "avatar", "OdsAvatar", "ods-avatar", H,
        """
  @Prop() name = "A N";
  @Prop() src = "";
  @Prop({ reflect: true }) size: 'small' | 'medium' | 'large' = 'medium';

  private initials() {
    return this.name.split(' ').map((part) => part.charAt(0)).join('').slice(0, 2).toUpperCase();
  }

  render() {
    return <Host>{this.src ? <img src={this.src} alt={this.name} /> : <span>{this.initials()}</span>}</Host>;
  }
""",
        """
:host { display: inline-grid; place-items: center; width: 48px; height: 48px; border-radius: var(--ods-radius-full); background: var(--ods-colours-basic-accent); color: var(--ods-colours-basic-text-on-accent); overflow: hidden; font-weight: var(--ods-typography-body-m-bold-weight); }
:host([size='small']) { width: 32px; height: 32px; font-size: 12px; }
:host([size='large']) { width: 64px; height: 64px; }
img { width: 100%; height: 100%; object-fit: cover; }
""",
        story("Wave 4/Avatar", "ods-avatar", '<ods-avatar name="Ada Novak"></ods-avatar> <ods-avatar name="Kai" size="small"></ods-avatar>'),
        {"figma": "Avatar", "page": "3142:57554", "tag": "ods-avatar", "scale": "none", "wave": "4"},
    )

    emit(
        "aspect-ratio-keeper", "OdsAspectRatioKeeper", "ods-aspect-ratio-keeper", H,
        """
  @Prop() ratio = "16 / 9";

  render() {
    return <Host style={{ aspectRatio: this.ratio }}><slot /></Host>;
  }
""",
        ":host { display: block; width: 100%; overflow: hidden; background: var(--ods-colours-basic-background-subtle); border-radius: var(--ods-radius-small); } ::slotted(img), ::slotted(video) { width: 100%; height: 100%; object-fit: cover; }",
        story("Wave 4/Aspect Ratio Keeper", "ods-aspect-ratio-keeper", '<div style="width:320px"><ods-aspect-ratio-keeper ratio="16 / 9"></ods-aspect-ratio-keeper></div>'),
        {"figma": "Aspect Ratio Keeper", "page": "41279:866", "tag": "ods-aspect-ratio-keeper", "scale": "none", "wave": "4"},
    )

    emit(
        "preferred-content", "OdsPreferredContent", "ods-preferred-content", H,
        """
  @Prop() heading = "Recommended";
  @Prop() description = "A plan picked from your usage.";

  render() {
    return (
      <Host>
        <article>
          <div class="copy"><h3>{this.heading}</h3><p>{this.description}</p><slot name="action" /></div>
          <div class="media"><slot /></div>
        </article>
      </Host>
    );
  }
""",
        """
article { display: grid; grid-template-columns: 1.4fr 1fr; gap: 16px; padding: 16px; border-radius: var(--ods-radius-small); background: var(--ods-colours-basic-background-subtle); }
h3, p { margin: 0 0 8px; }
.media { min-height: 120px; border-radius: var(--ods-radius-extra-small); background: var(--ods-colours-basic-background); }
@media (max-width: 768px) { article { grid-template-columns: 1fr; } }
""",
        story("Wave 4/Preferred Content", "ods-preferred-content", '<ods-preferred-content><ods-button slot="action" size="small">See offer</ods-button></ods-preferred-content>'),
        {"figma": "Preferred Content", "page": "48002:2213", "tag": "ods-preferred-content", "scale": "none", "wave": "4"},
    )

    emit(
        "timeline", "OdsTimeline", "ods-timeline", H,
        """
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
""",
        """
ol { list-style: none; margin: 0; padding: 0; display: grid; gap: 16px; }
li { display: grid; grid-template-columns: 72px 1fr; column-gap: 12px; border-left: 2px solid var(--ods-colours-basic-accent); padding-left: 12px; }
time { grid-row: 1 / span 2; color: var(--ods-colours-basic-text-recessive); }
p { margin: 4px 0 0; grid-column: 2; }
""",
        story("Wave 4/Timeline", "ods-timeline", '<ods-timeline></ods-timeline>'),
        {"figma": "Timeline", "page": "118775:18829", "tag": "ods-timeline", "scale": "none", "wave": "4"},
    )

    emit(
        "chat-bubble", "OdsChatBubble", "ods-chat-bubble", H,
        """
  @Prop({ reflect: true }) variant: 'incoming' | 'outgoing' = 'incoming';
  @Prop() author = "";
  @Prop() time = "";

  render() {
    return (
      <Host>
        <article>
          {this.author ? <strong>{this.author}</strong> : null}
          <p><slot /></p>
          {this.time ? <time>{this.time}</time> : null}
        </article>
      </Host>
    );
  }
""",
        """
article { max-width: 420px; padding: 12px 16px; border-radius: var(--ods-radius-small); background: var(--ods-colours-basic-background-subtle); }
:host([variant='outgoing']) article { margin-left: auto; background: var(--ods-colours-basic-accent); color: var(--ods-colours-basic-text-on-accent); }
p { margin: 4px 0; }
time { font-size: 12px; opacity: 0.8; }
""",
        story("Wave 4/Chat Bubble", "ods-chat-bubble", '<div style="display:grid;gap:8px;width:480px"><ods-chat-bubble author="Support" time="09:41">How can we help?</ods-chat-bubble><ods-chat-bubble variant="outgoing" time="09:42">I need a new SIM.</ods-chat-bubble></div>'),
        {"figma": "Chat Bubble", "page": "74811:4167", "tag": "ods-chat-bubble", "scale": "none", "wave": "4"},
    )

    emit(
        "code-input", "OdsCodeInput", "ods-code-input",
        "import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';",
        """
  @Prop() label = "Security code";
  @Prop() length = 6;
  @State() digits: string[] = [];
  @Event() odsComplete: EventEmitter<string>;

  componentWillLoad() {
    this.digits = Array.from({ length: this.length }, () => '');
  }

  private write(index: number, raw: string, inputs: HTMLInputElement[]) {
    const chars = raw.replace(/\\s/g, '').split('');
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
""",
        """
fieldset { border: 0; margin: 0; padding: 0; }
legend { margin-bottom: 8px; font-weight: var(--ods-typography-body-m-bold-weight); }
div { display: flex; gap: 8px; }
input { width: 48px; height: 56px; text-align: center; font-size: 20px; border-radius: var(--ods-radius-small); border: 1.5px solid var(--ods-colours-basic-stroke-subtle); background: var(--ods-colours-basic-background); color: inherit; }
""",
        story("Wave 4/Code Input", "ods-code-input", '<ods-code-input length="6"></ods-code-input>'),
        {"figma": "Code Input", "page": "24760:5102", "tag": "ods-code-input", "scale": "none", "wave": "4"},
    )

    emit(
        "input-stepper", "OdsInputStepper", "ods-input-stepper", HE,
        """
  @Prop() label = "Quantity";
  @Prop() min = 0;
  @Prop() max = 99;
  @Prop() step = 1;
  @Prop({ mutable: true }) value = 1;
  @Event() odsChange: EventEmitter<number>;

  private set(next: number) {
    this.value = Math.min(this.max, Math.max(this.min, next));
    this.odsChange.emit(this.value);
  }

  render() {
    return (
      <Host>
        <div>
          <span id="step-label">{this.label}</span>
          <button type="button" aria-label="Decrease" onClick={() => this.set(this.value - this.step)}><ods-icon name="minus" /></button>
          <input aria-labelledby="step-label" value={this.value} onInput={(event) => this.set(Number((event.target as HTMLInputElement).value) || 0)} />
          <button type="button" aria-label="Increase" onClick={() => this.set(this.value + this.step)}><ods-icon name="plus" /></button>
        </div>
      </Host>
    );
  }
""",
        """
div { display: inline-grid; grid-template-columns: auto auto 64px auto; gap: 8px; align-items: center; }
button, input { height: 48px; border-radius: var(--ods-radius-full); border: 1.5px solid var(--ods-colours-basic-stroke); background: transparent; color: inherit; }
input { text-align: center; border-radius: var(--ods-radius-small); }
button { width: 48px; }
""",
        story("Wave 4/Input Stepper", "ods-input-stepper", '<ods-input-stepper value="2"></ods-input-stepper>'),
        {"figma": "Input Stepper", "page": "65666:1880", "tag": "ods-input-stepper", "scale": "none", "wave": "4"},
    )

    emit(
        "file-upload", "OdsFileUpload", "ods-file-upload",
        "import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';",
        """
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
""",
        """
label { min-height: 140px; border: 1.5px dashed var(--ods-colours-basic-stroke-subtle); border-radius: var(--ods-radius-small); display: grid; place-items: center; gap: 8px; cursor: pointer; }
input { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
ul { list-style: none; margin: 12px 0 0; padding: 0; display: grid; gap: 8px; }
li { display: flex; justify-content: space-between; gap: 12px; }
button { border: 0; background: transparent; color: var(--ods-colours-functional-info); cursor: pointer; }
""",
        story("Wave 4/File Upload", "ods-file-upload", '<div style="width:360px"><ods-file-upload></ods-file-upload></div>'),
        {"figma": "File Upload", "page": "74825:9783", "tag": "ods-file-upload", "scale": "none", "wave": "4"},
    )

    emit(
        "rating-stars", "OdsRatingStars", "ods-rating-stars",
        "import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';",
        """
  @Prop() label = "Rating";
  @Prop() max = 5;
  @Prop({ mutable: true }) value = 0;
  @Prop() readonly = false;
  @Event() odsChange: EventEmitter<number>;

  private set(value: number) {
    if (this.readonly) return;
    this.value = value;
    this.odsChange.emit(value);
  }

  render() {
    const stars = Array.from({ length: this.max }, (_, index) => index + 1);
    return (
      <Host>
        <div role="radiogroup" aria-label={this.label}>
          {stars.map((star) => (
            <button type="button" class={{ on: star <= this.value }} role="radio" aria-checked={star === this.value ? 'true' : 'false'} aria-label={star + ' stars'} disabled={this.readonly} onClick={() => this.set(star)}>
              <ods-icon name="star" />
            </button>
          ))}
        </div>
      </Host>
    );
  }
""",
        """
div { display: inline-flex; gap: 4px; }
button { width: 40px; height: 40px; border: 0; background: transparent; color: var(--ods-colours-basic-stroke-subtle); cursor: pointer; }
button.on { color: var(--ods-colours-basic-accent); }
""",
        story("Wave 4/Rating Stars", "ods-rating-stars", '<ods-rating-stars value="4"></ods-rating-stars>'),
        {"figma": "Rating Stars", "page": "1845:3198", "tag": "ods-rating-stars", "scale": "rating-stars", "wave": "4"},
    )

    emit(
        "segmented-button", "OdsSegmentedButton", "ods-segmented-button",
        "import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';",
        """
  @Prop() label = "View";
  @Prop() options = '[{"label":"Day","value":"day"},{"label":"Week","value":"week"},{"label":"Month","value":"month"}]';
  @Prop({ mutable: true }) value = "day";
  @Event() odsChange: EventEmitter<string>;

  private parsed(): Array<{ label: string; value: string }> {
    try { return JSON.parse(this.options); } catch { return []; }
  }

  render() {
    return (
      <Host>
        <div role="radiogroup" aria-label={this.label}>
          {this.parsed().map((option) => (
            <button type="button" role="radio" aria-checked={option.value === this.value ? 'true' : 'false'} onClick={() => { this.value = option.value; this.odsChange.emit(option.value); }}>{option.label}</button>
          ))}
        </div>
      </Host>
    );
  }
""",
        """
div { display: inline-flex; padding: 4px; gap: 4px; border-radius: var(--ods-radius-full); background: var(--ods-colours-basic-background-subtle); }
button { min-height: 40px; padding: 0 16px; border: 0; border-radius: var(--ods-radius-full); background: transparent; color: inherit; cursor: pointer; }
button[aria-checked='true'] { background: var(--ods-colours-basic-background); box-shadow: var(--ods-elevation-shadow); }
""",
        story("Wave 4/Segmented Button", "ods-segmented-button", '<ods-segmented-button value="week"></ods-segmented-button>'),
        {"figma": "Segmented Button", "page": "26834:128151", "tag": "ods-segmented-button", "scale": "segmented-button", "wave": "4"},
    )

    emit(
        "carousel-navigation", "OdsCarouselNavigation", "ods-carousel-navigation",
        "import { Component, Prop, Event, EventEmitter, h, Host } from '@stencil/core';",
        """
  @Prop() count = 4;
  @Prop() index = 0;
  @Prop() label = "Carousel";
  @Event() odsChange: EventEmitter<number>;

  private go(next: number) {
    const count = Math.max(this.count, 1);
    const index = (next + count) % count;
    this.odsChange.emit(index);
  }

  render() {
    return (
      <Host>
        <div role="group" aria-label={this.label}>
          <button type="button" aria-label="Previous" onClick={() => this.go(this.index - 1)}><ods-icon name="chevron-left" /></button>
          {Array.from({ length: this.count }, (_, dot) => (
            <button type="button" aria-label={'Go to item ' + (dot + 1)} aria-current={dot === this.index ? 'true' : undefined} onClick={() => this.go(dot)} />
          ))}
          <button type="button" aria-label="Next" onClick={() => this.go(this.index + 1)}><ods-icon name="chevron-right" /></button>
        </div>
      </Host>
    );
  }
""",
        """
div { display: inline-flex; align-items: center; gap: 8px; }
button { width: 40px; height: 40px; border-radius: var(--ods-radius-full); border: 0; background: transparent; color: inherit; cursor: pointer; }
button[aria-current='true'] { background: var(--ods-colours-basic-accent); color: var(--ods-colours-basic-text-on-accent); }
""",
        story("Wave 4/Carousel Navigation", "ods-carousel-navigation", '<ods-carousel-navigation index="1"></ods-carousel-navigation>'),
        {"figma": "Carousel Navigation", "page": "49292:45101", "tag": "ods-carousel-navigation", "scale": "carousel", "wave": "4"},
    )

    emit(
        "carousel-timer", "OdsCarouselTimer", "ods-carousel-timer",
        "import { Component, Prop, State, Event, EventEmitter, h, Host } from '@stencil/core';",
        """
  @Prop() duration = 5000;
  @Prop() label = "Next slide";
  @State() progress = 0;
  @Event() odsComplete: EventEmitter<void>;
  private timer = 0;

  componentDidLoad() {
    const started = Date.now();
    this.timer = window.setInterval(() => {
      this.progress = Math.min(100, ((Date.now() - started) / this.duration) * 100);
      if (this.progress >= 100) {
        window.clearInterval(this.timer);
        this.odsComplete.emit();
      }
    }, 50);
  }

  disconnectedCallback() {
    window.clearInterval(this.timer);
  }

  render() {
    return (
      <Host>
        <div role="progressbar" aria-label={this.label} aria-valuemin="0" aria-valuemax="100" aria-valuenow={Math.round(this.progress)}>
          <span style={{ width: this.progress + '%' }} />
        </div>
      </Host>
    );
  }
""",
        """
div { height: 4px; background: var(--ods-colours-basic-background-subtle); border-radius: var(--ods-radius-full); overflow: hidden; }
span { display: block; height: 100%; background: var(--ods-colours-basic-accent); }
""",
        story("Wave 4/Carousel Timer", "ods-carousel-timer", '<div style="width:240px"><ods-carousel-timer duration="4000"></ods-carousel-timer></div>'),
        {"figma": "Carousel Timer", "page": "1396:18010", "tag": "ods-carousel-timer", "scale": "none", "wave": "4"},
    )


def card(folder, class_name, tag, figma, page, scale, wave, description, action=False, choice=False, carousel=False, notification=False, image=False, anchored=False, price=False, promo=False, widget=False):
    media = '<div class="media"><slot name="media"><ods-icon name="image" /></slot></div>' if image or anchored else ""
    if anchored:
        media = '<div class="media anchored"><slot name="media"><ods-icon name="image" /></slot></div>'
    extra = ""
    if price:
        extra = '<strong class="price">€29.95</strong>'
    if promo:
        extra = '<ods-tag variant="accent">Offer</ods-tag>'
    if widget:
        extra = '<strong class="stat">64%</strong>'
    if notification:
        media = '<ods-icon name="info" />'
    body_inner = """
          %s
          <div>
            <h3>{this.heading}</h3>
            <p>{this.description}</p>
            %s
            <slot />
          </div>
""" % (media, extra)
    if carousel:
        render = """
    return (
      <Host>
        <div class="scroller" aria-label={this.heading}><slot /></div>
      </Host>
    );"""
    elif choice:
        render = """
    return (
      <Host>
        <button type="button" class={{ card: true, selected: this.selected }} aria-pressed={this.selected ? 'true' : 'false'} onClick={this.toggle}>
          %s
        </button>
      </Host>
    );""" % body_inner
    elif action:
        render = """
    return (
      <Host>
        <a class="card" href={this.href || '#'}>
          %s
          <ods-icon name="chevron-right" />
        </a>
      </Host>
    );""" % body_inner
    else:
        render = """
    return (
      <Host>
        <article class="card">
          %s
        </article>
      </Host>
    );""" % body_inner
    choice_props = """
  @Prop({ mutable: true, reflect: true }) selected = false;
  private toggle = () => { this.selected = !this.selected; };
""" if choice else ""
    href_prop = '  @Prop() href = "#";\n' if action else ""
    body = """
  @Prop() heading = "%s";
  @Prop() description = "%s";
%s%s
  render() {
%s
  }
""" % (figma, description.replace('"', "'"), choice_props, href_prop, render)
    css = CARD_CSS + (".scroller { display: flex; gap: 12px; overflow-x: auto; scroll-snap-type: x mandatory; }\n" if carousel else "")
    if anchored:
        css += ".anchored { margin: -16px -16px 0; border-radius: var(--ods-radius-small) var(--ods-radius-small) 0 0; }\n"
    if widget:
        css += ".stat { font-size: var(--ods-typography-title-m-size); }\n"
    emit(
        folder, class_name, tag, H, body, css,
        story("Wave 4/" + figma, tag, '<%s heading="%s"></%s>' % (tag, figma, tag)),
        {"figma": figma, "page": page, "tag": tag, "scale": scale, "wave": wave},
    )
