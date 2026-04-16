# SentinelAI Landing Page

## Deep Space & Neon Theme

A stunning landing page for SentinelAI with a high-contrast dark mode design featuring neon accents and glassmorphism effects.

## Design Features

### Color Palette
- **Background**: Deep charcoal (#0A0A0A, #0D1117)
- **Primary Accent**: Electric Green (#00FF9D)
- **Secondary Accents**: Purple (#A855F7) and Blue (#3B82F6)
- **Text**: White primary, Gray secondary

### Visual Elements
- ✨ **Glow Effects**: Soft green and purple glows behind sections
- 🔮 **Glassmorphism**: Semi-transparent backgrounds with blur effects
- 📊 **Data Flow Graphics**: Animated SVG lines and nodes
- 🎨 **Gradient Text**: Green to purple gradients on key headings
- ⚡ **Smooth Animations**: Fade-in, parallax, and hover effects

### Typography
- **Font**: Inter (Geometric Sans-Serif)
- **Headings**: Bold, wide, highly readable
- **Gradient Text**: Premium feel on hero section

### Layout
- **Breathable**: Plenty of whitespace between elements
- **Centered Hero**: Clear value proposition
- **Responsive**: Mobile-friendly design

## How to Use

### Option 1: Open Directly
Simply open `index.html` in your browser:
```bash
cd landing
start index.html
```

### Option 2: Local Server (Recommended)
For best experience, use a local server:

**Using Python:**
```bash
cd landing
python -m http.server 8080
```
Then open: http://localhost:8080

**Using Node.js:**
```bash
cd landing
npx serve
```

**Using VS Code:**
Install "Live Server" extension and right-click `index.html` → "Open with Live Server"

## Sections

1. **Hero Section**
   - Animated gradient text
   - Call-to-action buttons
   - Key statistics
   - Abstract data flow graphics

2. **Features Section**
   - 6 feature cards with glassmorphism
   - Tech tags for each feature
   - Hover effects with glow

3. **Architecture Section**
   - 4-layer processing pipeline
   - Tech stack icons
   - Visual flow indicators

4. **Threat Categories Section**
   - 4 threat types with severity badges
   - MITRE ATT&CK mappings
   - Color-coded severity levels

5. **CTA Section**
   - Launch dashboard button
   - GitHub repository link
   - Quick stats

6. **Footer**
   - Navigation links
   - Resources
   - Tech stack references

## Customization

### Update GitHub Link
In `index.html`, find and replace:
```html
https://github.com/YOUR_USERNAME/sentinelai
```

### Change Colors
In `styles.css`, modify the CSS variables:
```css
:root {
    --neon-green: #00FF9D;
    --neon-purple: #A855F7;
    /* Add your custom colors */
}
```

### Add Your Logo
Replace the emoji in the logo:
```html
<span class="logo-icon">🛡️</span>
```

## Features

✅ Fully responsive design  
✅ Smooth scroll navigation  
✅ Animated statistics counter  
✅ Intersection Observer animations  
✅ Parallax glow effects  
✅ Glassmorphism UI elements  
✅ SVG data flow animations  
✅ Cookie banner (demo)  
✅ No dependencies (vanilla JS)  

## Browser Support

- Chrome/Edge: ✅ Full support
- Firefox: ✅ Full support
- Safari: ✅ Full support
- Mobile browsers: ✅ Responsive

## Performance

- **Load Time**: < 1 second
- **No External Dependencies**: Pure HTML/CSS/JS
- **Optimized Animations**: GPU-accelerated
- **Lightweight**: < 50KB total

## Screenshots

The landing page includes:
- Animated hero section with gradient text
- Glassmorphic feature cards
- Pipeline visualization
- Threat category cards with severity badges
- Glowing CTA buttons
- Professional footer

## Deploy

### GitHub Pages
1. Push to GitHub
2. Go to Settings → Pages
3. Select branch and `/landing` folder
4. Your site will be live at: `https://username.github.io/sentinelai/`

### Netlify
1. Drag and drop the `landing` folder to Netlify
2. Site goes live instantly

### Vercel
```bash
cd landing
vercel
```

## Tips for Best Experience

1. **Use a modern browser** for best visual effects
2. **View on desktop first** to see all animations
3. **Scroll slowly** to see parallax effects
4. **Hover over cards** to see glow effects
5. **Check mobile view** for responsive design

## License

MIT License - Same as SentinelAI project

---

**Built with ❤️ using Deep Space & Neon design principles**
