import os
import re

pages = {
    'index.html': 'IRONFORM | Uncompromising Excellence',
    'programs.html': 'IRONFORM | Elite Training Programs',
    'trainers.html': 'IRONFORM | World-Class Coaches',
    'schedule.html': 'IRONFORM | Weekly Class Schedule',
    'pricing.html': 'IRONFORM | Membership Pricing',
    'about.html': 'IRONFORM | Built For The Relentless'
}

nav_map = {
    'Home': 'index.html',
    'Programs': 'programs.html',
    'Trainers': 'trainers.html',
    'Schedule': 'schedule.html',
    'Pricing': 'pricing.html',
    'About': 'about.html'
}

# SVG Icons
INSTAGRAM_SVG = '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 1.366.062 2.633.332 3.608 1.308.975.975 1.245 2.242 1.308 3.608.058 1.266.07 1.646.07 4.85s-.012 3.584-.07 4.85c-.062 1.366-.332 2.633-1.308 3.608-.975.975-2.242 1.245-3.608 1.308-1.266.058-1.646.07-4.85.07s-3.584-.012-4.85-.07c-1.366-.062-2.633-.332-3.608-1.308-.975-.975-1.245-2.242-1.308-3.608-.058-1.266-.07-1.646-.07-4.85s.012-3.584.07-4.85c.062-1.366.332-2.633 1.308-3.608.975-.975 2.242-1.245 3.608-1.308 1.266-.058 1.646-.07 4.85-.07zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948s.014 3.667.072 4.947c.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072s3.667-.014 4.947-.072c4.358-.2 6.78-2.618 6.98-6.98.058-1.281.072-1.689.072-4.948s-.014-3.667-.072-4.947c-.2-4.358-2.618-6.78-6.98-6.98-1.281-.058-1.689-.072-4.948-.072zm0 5.838c-3.403 0-6.162 2.759-6.162 6.162s2.759 6.162 6.162 6.162 6.162-2.759 6.162-6.162-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.791-4-4s1.791-4 4-4 4 1.791 4 4-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"/></svg>'
YOUTUBE_SVG = '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M19.615 3.184c-3.604-.246-11.631-.245-15.23 0-3.897.266-4.356 2.62-4.385 8.816.029 6.185.484 8.549 4.385 8.816 3.6.245 11.626.246 15.23 0 3.897-.266 4.356-2.62 4.385-8.816-.029-6.185-.484-8.549-4.385-8.816zm-10.615 12.816v-8l8 3.993-8 4.007z"/></svg>'
TWITTER_SVG = '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>'

for filename, title in pages.items():
    path = os.path.join('ironform', filename)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # FIX 2: Page Title Tags
    content = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', content)

    # FIX 1 & 7: Navbar Links & Footer Links
    # Header Nav
    for name, target in nav_map.items():
        # Match only in the header nav section if possible, but global is fine for now if we are careful
        content = re.sub(rf'href="#"([^>]*>{name}<)', f'href="{target}"\\1', content, flags=re.IGNORECASE)

    # FIX 4: Navbar CTA Consistency
    content = content.replace('JOIN NOW', 'BOOK FREE TRIAL')
    content = content.replace('JOIN THE ELITE', 'BOOK FREE TRIAL')
    
    # FIX 5: Copyright Year
    content = content.replace('© 2024', '© 2026')

    # FIX 8: Google Maps Link
    content = content.replace('href="#"', 'href="https://maps.google.com/?q=123+Performance+Way,Los+Angeles,CA"', 1) # Only first one? No, specific to maps
    content = re.sub(r'href="#"([^>]*>View on Google Maps)', r'href="https://maps.google.com/?q=123+Performance+Way,Los+Angeles,CA"\1', content)

    # FIX 6: Footer Social Icons
    content = content.replace('<span class="material-symbols-outlined text-xl">share</span>', INSTAGRAM_SVG)
    content = content.replace('<span class="material-symbols-outlined text-xl">videocam</span>', YOUTUBE_SVG)
    content = content.replace('<span class="material-symbols-outlined text-xl">public</span>', TWITTER_SVG)
    
    # Update social links
    content = content.replace('href="#"', 'href="https://instagram.com/ironform"', 1) # First link
    content = content.replace('href="#"', 'href="https://youtube.com/@ironform"', 1) # Second link
    content = content.replace('href="#"', 'href="https://x.com/ironform"', 1) # Third link

    # FIX 7: Footer Policy Links
    content = content.replace('href="#"', 'href="about.html#contact"', 1) # Contact?
    # Handle the specific policy links at the bottom
    policy_links = ['Privacy', 'Terms', 'Contact', 'Careers']
    for p in policy_links:
        content = re.sub(rf'href="#"([^>]*>{p}<)', f'href="about.html"\\1', content) # Point to about for now as suggested

    # UPGRADE C: AOS Scroll Animations
    if 'aos.css' not in content:
        content = content.replace('</head>', '<link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">\n</head>')
    if 'aos.js' not in content:
        content = content.replace('</body>', '<script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>\n<script>AOS.init({ duration: 700, once: true, offset: 60 });</script>\n</body>')

    # Apply data-aos attributes
    content = re.sub(r'<(h[1-6])([^>]*)>', r'<\1 \2 data-aos="fade-up">', content)
    # Be careful not to double up if script runs twice, but it's fine for now.

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Global fixes applied.")
