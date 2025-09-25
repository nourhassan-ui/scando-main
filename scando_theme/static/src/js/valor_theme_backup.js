/* Valor Theme JavaScript - Odoo 18.0 Compatible */

/** @odoo-module **/

import { registry } from '@web/core/registry';
import publicWidget from '@web/legacy/js/public/public_widget';
import animations from '@website/js/content/snippets.animation';

// Valor Educational Hero Section Widget
const ValorEducationalHero = animations.Animation.extend({
    selector: '.ve-hero-wrapper',
    
    start() {
        this._super(...arguments);
        this._initializeSlider();
    },

    _initializeSlider() {
        const heroSlider = this.el.querySelector('.ve-hero-slider');
        if (!heroSlider) return;
        
        const slides = heroSlider.querySelectorAll('.ve-hero-slide');
        const indicators = this.el.querySelectorAll('.ve-indicator');
        const prevBtn = this.el.querySelector('.ve-nav-prev');
        const nextBtn = this.el.querySelector('.ve-nav-next');
        const progressFill = this.el.querySelector('.ve-progress-fill');
        
        let currentSlide = 0;
        let slideInterval;
        const slideDelay = parseInt(heroSlider.dataset.slideInterval) || 6000;
        const isAutoSliding = heroSlider.dataset.autoSlide === 'true';
        
        const updateSlide = (index) => {
            // Update slides
            slides.forEach((slide, i) => {
                slide.classList.toggle('ve-slide-active', i === index);
            });
            
            // Update indicators
            indicators.forEach((indicator, i) => {
                indicator.classList.toggle('ve-indicator-active', i === index);
            });
            
            currentSlide = index;
            
            // Update progress bar
            const progressPercentage = ((index + 1) / slides.length) * 100;
            if (progressFill) {
                progressFill.style.width = progressPercentage + '%';
            }
        };
        
        const nextSlide = () => {
            const next = (currentSlide + 1) % slides.length;
            updateSlide(next);
        };
        
        const prevSlide = () => {
            const prev = (currentSlide - 1 + slides.length) % slides.length;
            updateSlide(prev);
        };
        
        const startAutoSlide = () => {
            if (!isAutoSliding) return;
            slideInterval = setInterval(nextSlide, slideDelay);
        };
        
        const stopAutoSlide = () => {
            clearInterval(slideInterval);
        };
        
        const restartAutoSlide = () => {
            stopAutoSlide();
            setTimeout(startAutoSlide, 1000);
        };
        
        // Event listeners
        if (nextBtn) {
            nextBtn.addEventListener('click', () => {
                nextSlide();
                restartAutoSlide();
            });
        }
        
        if (prevBtn) {
            prevBtn.addEventListener('click', () => {
                prevSlide();
                restartAutoSlide();
            });
        }
        
        indicators.forEach((indicator, index) => {
            indicator.addEventListener('click', () => {
                updateSlide(index);
                restartAutoSlide();
            });
        });
        
        // Pause on hover
        heroSlider.addEventListener('mouseenter', stopAutoSlide);
        heroSlider.addEventListener('mouseleave', startAutoSlide);
        
        // Keyboard navigation
        document.addEventListener('keydown', (e) => {
            if (e.key === 'ArrowLeft') {
                prevSlide();
                restartAutoSlide();
            } else if (e.key === 'ArrowRight') {
                nextSlide();
                restartAutoSlide();
            }
        });
        
        // Touch/swipe support
        let touchStartX = 0;
        let touchEndX = 0;
        
        heroSlider.addEventListener('touchstart', (e) => {
            touchStartX = e.changedTouches[0].screenX;
            stopAutoSlide();
        });
        
        heroSlider.addEventListener('touchend', (e) => {
            touchEndX = e.changedTouches[0].screenX;
            this._handleSwipe(touchStartX, touchEndX, nextSlide, prevSlide);
            restartAutoSlide();
        });
        
        // Intersection Observer for performance
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    startAutoSlide();
                } else {
                    stopAutoSlide();
                }
            });
        }, { threshold: 0.5 });
        
        observer.observe(heroSlider);
        
        // Handle page visibility changes
        document.addEventListener('visibilitychange', () => {
            if (document.visibilityState === 'visible') {
                startAutoSlide();
            } else {
                stopAutoSlide();
            }
        });
        
        // Initialize
        updateSlide(0);
        if (document.visibilityState === 'visible') {
            startAutoSlide();
        }
    },

    _handleSwipe(startX, endX, nextSlide, prevSlide) {
        const swipeThreshold = 50;
        const diff = startX - endX;
        
        if (Math.abs(diff) > swipeThreshold) {
            if (diff > 0) {
                nextSlide();
            } else {
                prevSlide();
            }
        }
    },
});

// Register the animation
animations.registry.ValorEducationalHero = ValorEducationalHero;

// Valor Pathways Section - Simple initialization
function initializeValorPathways() {
    console.log('Initializing Valor Pathways...');
    const pathwaysWrappers = document.querySelectorAll('.ve-pathways-wrapper');
    
    pathwaysWrappers.forEach(wrapper => {
        const tabButtons = wrapper.querySelectorAll('.ve-professional-tab, .ve-tab-btn');
        const tabPanels = wrapper.querySelectorAll('.ve-tab-panel');
        
        console.log('Found', tabButtons.length, 'tab buttons and', tabPanels.length, 'tab panels');
        
        if (!tabButtons.length || !tabPanels.length) return;
        
        // Remove existing event listeners to prevent duplicates
        tabButtons.forEach(button => {
            button.replaceWith(button.cloneNode(true));
        });
        
        // Re-query after cloning
        const newTabButtons = wrapper.querySelectorAll('.ve-professional-tab, .ve-tab-btn');
        
        // Initialize tab functionality
        newTabButtons.forEach(button => {
            button.addEventListener('click', (e) => {
                e.preventDefault();
                e.stopPropagation();
                
                const targetTab = button.getAttribute('data-tab');
                console.log('Tab clicked:', targetTab);
                
                // Remove active class from all buttons and panels
                newTabButtons.forEach(btn => {
                    btn.classList.remove('ve-tab-active');
                    btn.setAttribute('aria-selected', 'false');
                });
                tabPanels.forEach(panel => panel.classList.remove('ve-tab-active'));
                
                // Add active class to clicked button
                button.classList.add('ve-tab-active');
                button.setAttribute('aria-selected', 'true');
                
                // Show corresponding panel
                const targetPanel = wrapper.querySelector(`#${targetTab}-panel`);
                console.log('Target panel:', targetPanel);
                
                if (targetPanel) {
                    targetPanel.classList.add('ve-tab-active');
                    console.log('Panel activated:', targetTab);
                }
            });
        });
        
        // Enhanced hover effects for links
        const pathwayLinks = wrapper.querySelectorAll('.ve-pathway-link, .ve-org-link');
        pathwayLinks.forEach(link => {
            link.addEventListener('mouseenter', () => {
                link.style.transform = 'translateY(-2px) scale(1.02)';
                link.style.transition = 'all 0.3s ease';
            });
            
            link.addEventListener('mouseleave', () => {
                link.style.transform = 'translateY(0) scale(1)';
            });
        });
    });
}

// Initialize pathways when DOM is ready and on dynamic content load
document.addEventListener('DOMContentLoaded', () => {
    console.log('DOM loaded, initializing pathways...');
    setTimeout(initializeValorPathways, 500);
});

// Also try to initialize when the page is fully loaded
window.addEventListener('load', () => {
    console.log('Window loaded, re-initializing pathways...');
    setTimeout(initializeValorPathways, 100);
});

// Re-initialize when new content is loaded (for website builder)
const observer = new MutationObserver((mutations) => {
    mutations.forEach((mutation) => {
        if (mutation.type === 'childList') {
            mutation.addedNodes.forEach((node) => {
                if (node.nodeType === 1 && (node.classList?.contains('ve-pathways-wrapper') || node.querySelector?.('.ve-pathways-wrapper'))) {
                    console.log('New pathways content detected, re-initializing...');
                    setTimeout(initializeValorPathways, 200);
                }
            });
        }
    });
});

observer.observe(document.body, { childList: true, subtree: true });

// General utility functions for future blocks
export const ValorThemeUtils = {
    
    // Smooth scroll to element
    smoothScrollTo(element, offset = 0) {
        const targetPosition = element.offsetTop - offset;
        
        window.scrollTo({
            top: targetPosition,
            behavior: 'smooth'
        });
    },

    // Add loading animation
    addLoadingAnimation(element) {
        element.classList.add('valor-loading');
        setTimeout(() => {
            element.classList.remove('valor-loading');
            element.classList.add('valor-loaded');
        }, 100);
    },

    // Debounce function for performance
    debounce(func, wait, immediate) {
        let timeout;
        return function() {
            const context = this, args = arguments;
            const later = () => {
                timeout = null;
                if (!immediate) func.apply(context, args);
            };
            const callNow = immediate && !timeout;
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
            if (callNow) func.apply(context, args);
        };
    }
};

// Make utilities available globally for backward compatibility
window.ValorThemeUtils = ValorThemeUtils;

// Additional backup initialization for tab functionality
function initTabsDirectly() {
    console.log('Direct tab initialization...');
    
    // Find all pathways sections
    document.querySelectorAll('.ve-pathways-wrapper').forEach(wrapper => {
        const buttons = wrapper.querySelectorAll('.ve-tab-btn');
        const panels = wrapper.querySelectorAll('.ve-tab-panel');
        
        console.log('Direct init - Found buttons:', buttons.length, 'panels:', panels.length);
        console.log('Buttons found:', Array.from(buttons).map(b => b.getAttribute('data-tab')));
        console.log('Panels found:', Array.from(panels).map(p => p.id));
        
        // Clear all existing event listeners
        buttons.forEach(button => {
            const newButton = button.cloneNode(true);
            button.parentNode.replaceChild(newButton, button);
        });
        
        // Re-select buttons after cloning
        const newButtons = wrapper.querySelectorAll('.ve-tab-btn');
        
        newButtons.forEach((button, index) => {
            button.addEventListener('click', function(e) {
                e.preventDefault();
                e.stopPropagation();
                
                const tabName = this.getAttribute('data-tab');
                console.log('Tab clicked:', tabName);
                
                // Remove active from all buttons
                newButtons.forEach(btn => {
                    btn.classList.remove('ve-tab-active');
                    console.log('Removed active from button:', btn.getAttribute('data-tab'));
                });
                
                // Add active to clicked button
                this.classList.add('ve-tab-active');
                console.log('Added active to button:', tabName);
                
                // Remove active from all panels
                panels.forEach(panel => {
                    panel.classList.remove('ve-tab-active');
                    console.log('Removed active from panel:', panel.id);
                });
                
                // Add active to target panel
                const targetPanel = wrapper.querySelector('#' + tabName + '-panel');
                console.log('Looking for panel:', tabName + '-panel');
                console.log('Target panel found:', targetPanel);
                
                if (targetPanel) {
                    targetPanel.classList.add('ve-tab-active');
                    console.log('Panel activated successfully:', tabName);
                    
                    // Force a repaint
                    targetPanel.style.display = 'none';
                    targetPanel.offsetHeight; // Trigger reflow
                    targetPanel.style.display = '';
                } else {
                    console.error('Panel not found:', tabName + '-panel');
                    console.log('Available panels:', Array.from(wrapper.querySelectorAll('.ve-tab-panel')).map(p => p.id));
                }
            });
        });
        
        console.log('Tab initialization complete for wrapper');
    });
}

// Simple immediate tab initialization
function initTabsImmediate() {
    const tabButtons = document.querySelectorAll('.ve-tab-btn');
    const tabPanels = document.querySelectorAll('.ve-tab-panel');
    
    console.log('Immediate init - Buttons:', tabButtons.length, 'Panels:', tabPanels.length);
    
    tabButtons.forEach(button => {
        button.onclick = function(e) {
            e.preventDefault();
            const tabName = this.getAttribute('data-tab');
            console.log('Button clicked:', tabName);
            
            // Remove all active classes
            document.querySelectorAll('.ve-tab-btn').forEach(b => b.classList.remove('ve-tab-active'));
            document.querySelectorAll('.ve-tab-panel').forEach(p => p.classList.remove('ve-tab-active'));
            
            // Add active to clicked button
            this.classList.add('ve-tab-active');
            
            // Add active to corresponding panel
            const panel = document.querySelector('#' + tabName + '-panel');
            if (panel) {
                panel.classList.add('ve-tab-active');
                console.log('Panel activated:', tabName);
            } else {
                console.error('Panel not found:', tabName + '-panel');
            }
        };
    });
}

// Global click handler for tab buttons - most reliable approach
document.addEventListener('click', function(e) {
    if (e.target.closest('.ve-professional-tab, .ve-tab-btn')) {
        e.preventDefault();
        e.stopPropagation();
        
        const button = e.target.closest('.ve-professional-tab, .ve-tab-btn');
        const tabName = button.getAttribute('data-tab');
        const wrapper = button.closest('.ve-pathways-wrapper');
        
        console.log('Global click handler - Tab:', tabName);
        
        if (wrapper && tabName) {
            // Remove active from all buttons in this wrapper
            wrapper.querySelectorAll('.ve-professional-tab, .ve-tab-btn').forEach(btn => {
                btn.classList.remove('ve-tab-active');
                btn.setAttribute('aria-selected', 'false');
            });
            
            // Remove active from all panels in this wrapper
            wrapper.querySelectorAll('.ve-tab-panel').forEach(panel => {
                panel.classList.remove('ve-tab-active');
            });
            
            // Add active to clicked button
            button.classList.add('ve-tab-active');
            button.setAttribute('aria-selected', 'true');
            
            // Add active to target panel
            const targetPanel = wrapper.querySelector('#' + tabName + '-panel');
            if (targetPanel) {
                targetPanel.classList.add('ve-tab-active');
                console.log('Global handler - Panel activated:', tabName);
            } else {
                console.error('Global handler - Panel not found:', tabName + '-panel');
            }
        }
    }
});

// Run tab initialization immediately and repeatedly
initTabsImmediate();
setTimeout(initTabsImmediate, 100);
setTimeout(initTabsImmediate, 500);
setTimeout(initTabsImmediate, 1000);
setTimeout(initTabsImmediate, 2000);

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    console.log('Valor Theme loaded successfully');
    
    // Initialize tabs with multiple attempts
    setTimeout(initTabsDirectly, 100);
    setTimeout(initTabsDirectly, 500);
    setTimeout(initTabsDirectly, 1000);
    setTimeout(initTabsImmediate, 100);
    setTimeout(initTabsImmediate, 500);
    setTimeout(initTabsImmediate, 1000);
    
    // Add smooth scrolling to anchor links
    document.querySelectorAll('a[href^="#"]').forEach(link => {
        link.addEventListener('click', (e) => {
            const target = document.querySelector(link.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
});
