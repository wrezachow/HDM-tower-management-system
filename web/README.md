# HDM Tower Management System - Web/PWA Frontend

A modern, mobile-first Progressive Web App (PWA) for property management.

## Features

- 📱 Fully responsive design (mobile, tablet, desktop)
- 🔐 Secure JWT authentication
- 🎨 Clean, modern UI with Tailwind CSS
- ⚡ Fast performance with Vite
- 📲 Installable as native-like app on Android/iOS
- 🌐 Progressive Web App with offline support
- 🎯 Intuitive navigation and dashboard
- 📊 Real-time data updates

## Prerequisites

- Node.js 16+ and npm
- Access to running backend API (http://localhost:8000)

## Installation

### 1. Install Dependencies

```bash
cd web
npm install
```

### 2. Configure Environment

Copy `.env.example` to `.env` and configure:

```bash
cp .env.example .env
```

Update `.env` with your API URL:

```env
VITE_API_URL=http://localhost:8000
```

## Development

### Start Development Server

```bash
npm run dev
```

The app will open at: `http://localhost:3000`

### Hot Module Replacement

Changes are automatically reflected in the browser - no page reload needed!

## Building for Production

```bash
npm run build
```

Build output will be in the `dist/` directory.

## Project Structure

```
web/
├── src/
│   ├── pages/              # Page components
│   │   ├── LoginPage.jsx
│   │   ├── Dashboard.jsx
│   │   ├── TenantsPage.jsx
│   │   ├── UnitsPage.jsx
│   │   └── ChargesPage.jsx
│   ├── components/         # Reusable components
│   │   ├── Navbar.jsx
│   │   ├── ProtectedRoute.jsx
│   │   └── ...
│   ├── services/           # API clients
│   │   └── api.js
│   ├── store/              # State management (Zustand)
│   │   └── authStore.js
│   ├── styles/             # CSS files
│   │   └── index.css
│   ├── App.jsx             # Main component
│   └── main.jsx            # Entry point
├── public/                 # Static assets
│   ├── manifest.json       # PWA manifest
│   └── sw.js               # Service Worker
├── index.html              # HTML template
├── vite.config.js          # Vite configuration
├── tailwind.config.js      # Tailwind CSS config
├── postcss.config.js       # PostCSS config
└── package.json            # Dependencies
```

## Key Technologies

- **React 18** - UI framework
- **React Router** - Client-side routing
- **Zustand** - State management
- **Axios** - HTTP client
- **Tailwind CSS** - Styling
- **Vite** - Build tool and dev server

## API Integration

The app communicates with the FastAPI backend at configured API URL. All requests automatically include JWT token from authentication.

### Authentication Flow

1. User enters credentials on login page
2. App calls `/api/auth/login` endpoint
3. Backend returns JWT token
4. Token stored in localStorage
5. All subsequent requests include token in Authorization header
6. Token automatically refreshed on 401 responses

## PWA Features

The app is a Progressive Web App with the following capabilities:

### Installation

Users can install the app on their device:

**Android:**
1. Open the app in Chrome/Edge
2. Tap menu → "Install app"
3. App appears on home screen like native app

**iPhone:**
1. Tap Share → "Add to Home Screen"
2. App appears on home screen

### Offline Support

- Service Worker caches static assets
- Read-only functionality works offline
- API calls gracefully handle offline state
- Automatic resync when connection restored

### PWA Manifest

Customize app appearance in `public/manifest.json`:
- App name and icon
- Theme colors
- App shortcuts
- Screenshots

## Responsive Breakpoints

Tailwind CSS breakpoints used:
- **Mobile:** < 640px (default)
- **Tablet:** 640px - 1024px (`md:`)
- **Desktop:** > 1024px (`lg:`)

## Development Tips

### Adding a New Page

1. Create component in `src/pages/PageName.jsx`
2. Add route in `App.jsx`
3. Add navigation link in `Navbar.jsx`

### Adding API Calls

Extend `src/services/api.js`:

```javascript
export const items = {
  getAll: () => api.get('/api/items'),
  getById: (id) => api.get(`/api/items/${id}`),
  create: (data) => api.post('/api/items', data),
};
```

### State Management

Use Zustand stores for global state:

```javascript
import { create } from 'zustand';

const useMyStore = create((set) => ({
  items: [],
  setItems: (items) => set({ items }),
}));
```

## Testing

For development, test with:

```bash
# In one terminal - Backend (API)
cd api
python3 -m uvicorn app.main:app --reload

# In another terminal - Frontend
cd web
npm run dev
```

Then open `http://localhost:3000` in your browser.

## Deployment

### Deploy to Vercel (Recommended)

```bash
npm install -g vercel
vercel
```

### Deploy to Netlify

```bash
npm install -g netlify-cli
netlify deploy --prod --dir dist
```

### Manual Deployment

1. Build: `npm run build`
2. Upload `dist/` contents to your web server
3. Ensure HTTPS is enabled (PWA requires HTTPS)
4. Update `VITE_API_URL` for production API

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers (iOS 14+, Android 8+)

## Troubleshooting

### API Connection Issues

- Ensure backend is running on `localhost:8000`
- Check `VITE_API_URL` in `.env`
- Clear browser cache/local storage
- Check browser console for CORS errors

### Service Worker Issues

- Clear site data: Settings → Privacy → Cookies and other site data
- Disable and re-enable service worker

### Build Issues

```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
npm run build
```

## Performance Tips

- Image optimization: use next-gen formats (WebP)
- Code splitting: use React.lazy() for large components
- Lazy load images using Intersection Observer
- Minify CSS/JS: automatically done in production build

## Security Notes

- Never commit `.env` with real credentials
- JWT tokens stored in localStorage (vulnerable to XSS)
- For production: consider using httpOnly cookies
- Always use HTTPS in production
- Implement proper CORS policies

## Contributing

1. Create feature branch
2. Make changes
3. Test thoroughly
4. Create pull request

## License

Part of the HDM Tower Management System project.

## Support

For issues or questions, please create an issue on GitHub.
