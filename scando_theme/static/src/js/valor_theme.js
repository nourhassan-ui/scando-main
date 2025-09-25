/* Valor Theme JavaScript - Modular Architecture */

/** @odoo-module **/

import { registry } from '@web/core/registry';
import publicWidget from '@web/legacy/js/public/public_widget';
import animations from '@website/js/content/snippets.animation';

// Import modular components
import { ValorEducationalHero } from './components/hero-slider';
import { ValorPathwaysTabs } from './components/pathways-tabs';
import { ValorThemeUtils } from './utils/theme-utils';

// Register animations with Odoo
animations.registry.ValorEducationalHero = ValorEducationalHero;

// Initialize components when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    // Initialize pathways tabs
    ValorPathwaysTabs.init();
    
    // Setup smooth scrolling for anchor links
    ValorThemeUtils.setupSmoothScrolling();
});

// Make utilities available globally for backward compatibility
window.ValorThemeUtils = ValorThemeUtils;

// Export components for external use
export { ValorEducationalHero, ValorPathwaysTabs, ValorThemeUtils };
