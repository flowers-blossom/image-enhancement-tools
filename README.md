# Photo Enhancer

Before / after demos for image enhancement. Each pair shows **Before** (left) and **After** (right).

## Interactive slider

GitHub / Markdown README **cannot** run JavaScript, so a draggable slider cannot live inside this file.

```bash
open docs/compare.html
```

## Static comparisons

Left = `data/blur/` · Right = `data/enhanced/`

### 1. Product Images

**Scenario:** Soft catalog / e-commerce product photo with Gaussian blur and salt-and-pepper (impulse) noise.  
**Result:** Sharper edges, cleaner surfaces, and clearer product detail for store listings.

![Product Images before / after](data/compare/01-product-Images-compare.jpg)

### 2. Screenshots

**Scenario:** Phone-captured screen shot with slight blur and Laplacian noise that softens UI text and charts.  
**Result:** Crisper interface text, cleaner chart lines, and more readable dashboard details.

![Screenshots before / after](data/compare/02-screenshots-compare.jpg)

### 3. Digital Graphics

**Scenario:** Creative graphic asset hit by motion blur and Gaussian noise, as if resized or poorly exported.  
**Result:** Restored shape edges, stronger color separation, and clearer geometric detail.

![Digital Graphics before / after](data/compare/03-digital-graphics-compare.jpg)

### 4. Illustrations

**Scenario:** Soft, low-detail illustration with strong Gaussian blur and Poisson noise.  
**Result:** Recovered brush texture, cleaner outlines, and more defined landscape detail.

![Illustrations before / after](data/compare/04-illustrations-compare.jpg)

### 5. Social Media Images

**Scenario:** Casual phone photo with soft focus and multiplicative grain typical of social feeds.  
**Result:** Improved clarity and contrast while keeping a natural lifestyle look for sharing.

![Social Media before / after](data/compare/05-social-media-compare.jpg)

### 6. Portraits and Photos

**Scenario:** Everyday portrait with Gaussian blur and uniform noise that softens facial detail.  
**Result:** Clearer facial features and textures with a more natural, snapshot-quality recovery.

![Portraits before / after](data/compare/06-portraits-photos-compare.jpg)

### 7. Fix Blurry Text

**Scenario:** Document / text region that is soft and hard to read.  
**Result:** Sharper glyphs and higher text contrast so characters become readable again.

![Fix Blurry Text before / after](data/compare/13_original-compare.jpg)

### 8. Recover Severe Motion Blur

**Scenario:** Photo heavily degraded by strong camera or subject motion blur.  
**Result:** Restored subject structure and edge definition from an otherwise smeared frame.

![Recover Severe Motion Blur before / after](data/compare/wiki-media-commons-compare.jpg)

## Asset layout

| Path | Description |
|------|-------------|
| `data/blur/` | Degraded inputs |
| `data/enhanced/` | Enhanced outputs |
| `data/compare/` | Side-by-side JPEG previews for README |
| `docs/compare.html` | Interactive before/after slider |
| `docs/compare-assets/` | Web-sized assets used by the slider page |
