import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://phantomic12.github.io',
  base: '/gfx906-infohub/',
  compressHTML: true,
  build: {
    inlineStylesheets: 'auto'
  }
});
