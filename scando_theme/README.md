# Valor Theme - Website Blocks

## Overview
The Valor Theme module provides custom website blocks and theme elements for the Valor Egypt website. It includes various reusable blocks that can be used with Odoo's website builder.

**Compatibility**: Odoo 18.0e  
**Hosting**: Optimized for Odoo.sh cloud platform

## Features
- Custom responsive website blocks
- Modern animations and transitions
- Website builder integration
- Easy-to-use snippet system
- Mobile-friendly designs
- Odoo 18.0 compatible with latest web framework
- Optimized for Odoo.sh cloud hosting

## Installation (Odoo.sh)
1. Push the `valor_theme` folder to your repository's addons directory
2. Deploy to your Odoo.sh staging/production environment
3. Update the apps list in Odoo
4. Install the "Valor Theme - Website Blocks" module
5. The blocks will be available in the website builder under the "Structure" section

## Installation (Local/Other hosting)
1. Copy the `valor_theme` folder to your Odoo addons directory
2. Restart your Odoo server
3. Update the apps list in Odoo
4. Install the "Valor Theme - Website Blocks" module

## Current Blocks

### Hero Section
A customizable hero section with:
- Title and description text
- Call-to-action button
- Background image support
- Gradient background options
- Responsive design
- Smooth animations

## Adding New Blocks

To add a new block:

1. **Create the template** in `views/website_templates.xml`:
```xml
<template id="s_valor_new_block" name="Valor New Block">
    <section class="s_valor_new_block" data-snippet="s_valor_new_block" data-name="New Block">
        <!-- Your HTML content here -->
    </section>
</template>
```

2. **Add to snippets** in `views/snippets.xml`:
```xml
<template id="snippet_valor_new_block" inherit_id="website.snippets">
    <xpath expr="//div[@id='snippet_structure']//t[@t-snippet][last()]" position="after">
        <t t-snippet="valor_theme.s_valor_new_block" t-thumbnail="/valor_theme/static/src/img/snippets/new_block.png"/>
    </xpath>
</template>
```

3. **Add styles** in `static/src/css/valor_theme.css`:
```css
.s_valor_new_block {
    /* Your styles here */
}
```

4. **Add JavaScript** (if needed) in `static/src/js/valor_theme.js`:
```javascript
animations.registry.ValorNewBlock = animations.Class.extend({
    selector: '.s_valor_new_block',
    // Your animation logic here
});
```

## File Structure
```
valor_theme/
├── __init__.py
├── __manifest__.py
├── README.md
├── security/
│   └── ir.model.access.csv
├── views/
│   ├── website_templates.xml
│   └── snippets.xml
└── static/
    ├── description/
    │   └── icon.png
    └── src/
        ├── css/
        │   ├── valor_theme.css
        │   └── snippets.css
        ├── js/
        │   └── valor_theme.js
        └── img/
            └── snippets/
```

## Dependencies
- `website`: Core website functionality (Odoo 18.0)

## Technical Notes for Odoo 18.0
- Uses modern ES6+ JavaScript modules
- Compatible with Odoo.sh deployment pipeline
- Follows Odoo 18.0 asset bundling system
- Optimized for Bootstrap 5 framework

## License
This module is licensed under LGPL-3.

## Support
For support and customizations, contact Scando Solutions.
