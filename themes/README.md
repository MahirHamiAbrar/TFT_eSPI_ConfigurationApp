# TFT_eSPI Configuration Tool - Themes

This directory contains QSS (Qt Style Sheets) theme files for the application.

## Available Themes

### Red-Black Theme
**OLED Dark & Light variants** with a bold red accent color scheme:
- **Primary Color:** #F7374F (Vibrant Red)
- **Secondary Color:** #88304E (Dark Rose)
- **Accent Color:** #522546 (Deep Purple-Red)
- **Background (Dark):** #2C2C2C / OLED Black (#000000)

Files:
- `red-black-dark.qss` - OLED dark theme with red accents
- `red-black-light.qss` - Clean light theme with red accents

### Blue-Black Theme
**OLED Dark & Light variants** with a modern blue color scheme:
- **Primary Color:** #90B8F8 (Soft Blue)
- **Secondary Color:** #5F85DB (Medium Blue)
- **Accent Color:** #26282B (Charcoal)
- **Background (Dark):** #353941 / OLED Black (#000000)

Files:
- `blue-black-dark.qss` - OLED dark theme with blue accents
- `blue-black-light.qss` - Clean light theme with blue accents

### Legacy Theme
**Original themes** from the previous version:
- Based on Tailwind CSS slate color palette
- Professional blue primary colors
- Compatible with the old design

Files:
- `legacy-dark.qss` - Original dark theme
- `legacy-light.qss` - Original light theme

## Design Philosophy

All themes follow a **macOS-inspired design language** with:
- Smooth, rounded corners (5-10px border radius)
- Subtle shadows and depth
- Clean, minimalist aesthetic
- High contrast for readability
- OLED-friendly pure black backgrounds for dark themes

## Creating Custom Themes

To create a new theme:

1. **Copy an existing QSS file** as a starting point
2. **Modify the color variables** at the top (in comments)
3. **Update colors throughout** the stylesheet
4. **Save with a descriptive name** (e.g., `purple-dark.qss`)
5. **Add to ThemeManager** in `styles/theme_manager.py`:
   ```python
   class Theme(Enum):
       YOUR_THEME = "your-theme-name"
   ```

## Color Guidelines

### Dark Themes
- **Background:** Pure black (#000000) or very dark gray (#1A1C1E)
- **Surface:** Slightly lighter than background (#1C1C1C - #2C2C2C)
- **Text Primary:** Very light (#E8EAED - #FFFFFF)
- **Text Secondary:** Medium light (#9AA0A6 - #CBD5E1)
- **Borders:** Subtle, low contrast (#2C2C2C - #3C3C3C)

### Light Themes
- **Background:** Pure white (#FFFFFF)
- **Surface:** Very light gray (#F8F9FA - #FAFAFA)
- **Text Primary:** Very dark (#1C1C1E - #202124)
- **Text Secondary:** Medium dark (#5F6368 - #86868B)
- **Borders:** Subtle, low contrast (#D1D1D6 - #E5E5EA)

### Accent Colors
- Should have good contrast against backgrounds
- Minimum WCAG AA contrast ratio: 4.5:1 for text
- Hover states: 10-20% lighter/darker than base
- Focus states: Higher contrast, visible indicator

## Testing Themes

After creating or modifying a theme:

1. Launch the application
2. Select your theme from the toolbar dropdown
3. Test all UI components:
   - Buttons (normal, hover, pressed, disabled)
   - Input fields (normal, focus, disabled)
   - Checkboxes and radio buttons
   - Tabs and navigation
   - Scrollbars
   - Dialogs and modals
4. Verify text readability in all areas
5. Check accessibility with screen readers if applicable

## File Format

QSS files are CSS-like stylesheets for Qt applications:

```css
/* Comment */
WidgetType {
    property: value;
}

WidgetType::pseudo-element {
    property: value;
}

WidgetType:state {
    property: value;
}
```

## Resources

- [Qt Style Sheets Reference](https://doc.qt.io/qt-6/stylesheet-reference.html)
- [Qt Style Sheets Examples](https://doc.qt.io/qt-6/stylesheet-examples.html)
- [Color Contrast Checker](https://webaim.org/resources/contrastchecker/)
