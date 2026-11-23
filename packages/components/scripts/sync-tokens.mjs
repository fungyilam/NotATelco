import { copyFileSync, mkdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const target = resolve(here, '../src/global/tokens.css');
mkdirSync(dirname(target), { recursive: true });
copyFileSync(resolve(here, '../../tokens/src/tokens.css'), target);
copyFileSync(resolve(here, '../../icons/src/index.js'), resolve(here, '../src/icons.js'));
