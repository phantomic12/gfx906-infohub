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
gfx906-wiki/
├── src/
│   ├── layouts/
│   │   ├── BaseLayout.astro      # Base HTML layout
│   │   └── DefaultLayout.astro   # Main layout with navbar & styles
│   └── pages/
│       └── index.astro           # Homepage with all content
├── public/                        # Static assets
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
cd gfx906-wiki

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

The site can be deployed to any static hosting service:

- **Netlify**: Connect your repo and deploy
- **Vercel**: Import project and deploy
- **GitHub Pages**: Build and push to gh-pages branch
- **Cloudflare Pages**: Direct deployment from Git

After building (`npm run build`), the static files will be in the `dist/` directory.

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
