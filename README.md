# GFX906 Wiki - Astro Site

A modern, aesthetically pleasing wiki for AMD GFX906 (Vega 20) GPU runtime information, built with Astro.

## Features

- 🎨 **Modern Dark Theme** - Sleek gradient backgrounds and smooth animations
- 📱 **Responsive Design** - Works on desktop and mobile
- 🔗 **Project Links** - 174+ GitHub projects parsed from Discord exports
- 📊 **Parsed Data** - 36K+ messages analyzed from 10 Discord channels
- ⚡ **Fast & Lightweight** - Built with Astro for optimal performance

## Structure

```
.
├── src/
│   ├── layouts/
│   │   ├── BaseLayout.astro      # Base HTML layout
│   │   └── DefaultLayout.astro   # Main layout with navbar & styles
│   └── pages/
│       └── index.astro           # Homepage with all content
├── public/
│   └── CNAME                     # Custom domain (gfx906.wiki)
├── .github/workflows/
│   └── deploy.yml                # GitHub Pages deployment
├── astro.config.mjs              # Astro configuration
└── package.json                  # Dependencies
```

## Parsed Content

The site includes information parsed from Discord HTML exports:

- **Projects**: ML-gfx906, llama.cpp, vllm-gfx906, triton-gfx906, TheRock, Llaminar, and more
- **Hardware Info**: Radeon VII, MI50, MI60 specifications
- **Cooling Solutions**: Fan controllers, 3D printed shrouds, thermal management
- **FAQs**: Common questions about ROCm, LLMs, and hardware
- **Resources**: Links to official documentation and community forums

## Installation

```bash
# Install dependencies
npm install

# Development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

## Requirements

- Node.js 18+ 
- npm or pnpm

## Deployment

This site is automatically built and deployed to **GitHub Pages** via the
[`.github/workflows/deploy.yml`](.github/workflows/deploy.yml) GitHub Actions workflow
whenever changes are pushed to the `main` branch. The published site uses the
custom domain **[gfx906.wiki](https://gfx906.wiki)** (configured via `public/CNAME`).

To build and preview locally:

```bash
npm run build      # output in dist/
npm run preview    # preview the production build
```

You can also deploy to Netlify, Vercel, or Cloudflare Pages by pointing them at
the `dist/` output directory.

## Content Sources

Content was parsed from 10 Discord channel HTML exports:
- Information channels (welcome, faq, announcements, roles)
- Engineering channels (general, kernels, llama-cpp, vllm)
- Text channels (general, cooling)

Total: 36,562+ messages analyzed, 174 unique GitHub projects identified.

## License

Community-driven resource for AMD GFX906 users.

---

Built with [Astro](https://astro.build/) 🚀
