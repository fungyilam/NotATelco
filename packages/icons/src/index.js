const svg = (body) =>
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${body}</svg>`;

export const icons = {
  check: svg('<path d="M5 12.5 9.2 17 19 7"/>'),
  close: svg('<path d="M6 6l12 12M18 6 6 18"/>'),
  "chevron-down": svg('<path d="M6 9l6 6 6-6"/>'),
  "chevron-up": svg('<path d="M6 15l6-6 6 6"/>'),
  "chevron-left": svg('<path d="M14 6l-6 6 6 6"/>'),
  "chevron-right": svg('<path d="M10 6l6 6-6 6"/>'),
  search: svg('<circle cx="11" cy="11" r="6"/><path d="M16 16l4 4"/>'),
  info: svg('<circle cx="12" cy="12" r="8"/><path d="M12 11v5M12 8h.01"/>'),
  success: svg('<circle cx="12" cy="12" r="8"/><path d="M8.5 12.5 11 15l4.5-5.5"/>'),
  warning: svg('<path d="M12 4.5 21 19H3L12 4.5z"/><path d="M12 10v4M12 16.5h.01"/>'),
  error: svg('<circle cx="12" cy="12" r="8"/><path d="M12 8v5M12 16h.01"/>'),
  plus: svg('<path d="M12 6v12M6 12h12"/>'),
  minus: svg('<path d="M6 12h12"/>'),
  star: svg('<path d="M12 3.8 14.3 9l5.7.5-4.3 3.7 1.3 5.5L12 16.2 7 18.7l1.3-5.5L4 9.5 9.7 9 12 3.8z"/>'),
  play: svg('<path d="M9 7.5v9l8-4.5-8-4.5z"/>'),
  pause: svg('<path d="M9 7v10M15 7v10"/>'),
  upload: svg('<path d="M12 16V6M8 9l4-4 4 4M5 19h14"/>'),
  calendar: svg('<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M8 3.5V7M16 3.5V7M4 10h16"/>'),
  clock: svg('<circle cx="12" cy="12" r="8"/><path d="M12 8v4.5l3 2"/>'),
  menu: svg('<path d="M4 7h16M4 12h16M4 17h16"/>'),
  user: svg('<circle cx="12" cy="9" r="3.2"/><path d="M5.5 19.2c1.4-2.6 3.6-3.7 6.5-3.7s5.1 1.1 6.5 3.7"/>'),
  sparkle: svg('<path d="M12 3l1.4 4.6L18 9l-4.6 1.4L12 15l-1.4-4.6L6 9l4.6-1.4L12 3zM18 14l.7 2.3L21 17l-2.3.7L18 20l-.7-2.3L15 17l2.3-.7L18 14z"/>'),
  image: svg('<rect x="4" y="5" width="16" height="14" rx="2"/><path d="M8 15l2.5-3 2 2.2L16 10l4 5"/>'),
  volume: svg('<path d="M5 10h3l4-3v10l-4-3H5v-4zM16 9.5a4 4 0 0 1 0 5"/>'),
};

export function icon(name) {
  return icons[name] ?? icons.info;
}
