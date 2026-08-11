import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://gfx906.wiki',
  compressHTML: true,
  build: {
    inlineStylesheets: 'auto'
  }
});
