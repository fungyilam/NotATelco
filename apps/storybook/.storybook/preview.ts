import { defineCustomElements } from '../../../packages/components/loader/index.js';
import '../../../packages/tokens/src/tokens.css';
import './preview.css';

defineCustomElements();

const preview = {
  globalTypes: {
    scheme: {
      description: 'Color scheme',
      defaultValue: 'light',
      toolbar: {
        title: 'Scheme',
        icon: 'circlehollow',
        items: [
          { value: 'light', title: 'Light' },
          { value: 'dark', title: 'Dark' },
        ],
        dynamicTitle: true,
      },
    },
  },
  decorators: [
    (story, context) => {
      document.documentElement.dataset.odsScheme = context.globals.scheme || 'light';
      document.body.style.background = 'var(--ods-colours-basic-background)';
      document.body.style.color = 'var(--ods-colours-basic-text)';
      return story();
    },
  ],
  parameters: {
    layout: 'padded',
    backgrounds: { disable: true },
  },
};

export default preview;
