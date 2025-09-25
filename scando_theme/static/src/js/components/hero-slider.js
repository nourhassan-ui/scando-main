/* Hero Slider Component */

import animations from '@website/js/content/snippets.animation';

export const ValorEducationalHero = animations.Animation.extend({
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
        
        this._bindEvents(nextBtn, prevBtn, indicators, heroSlider, nextSlide, prevSlide, updateSlide, startAutoSlide, stopAutoSlide, restartAutoSlide);
        
        // Initialize
        updateSlide(0);
        if (document.visibilityState === 'visible') {
            startAutoSlide();
        }
    },

    _bindEvents(nextBtn, prevBtn, indicators, heroSlider, nextSlide, prevSlide, updateSlide, startAutoSlide, stopAutoSlide, restartAutoSlide) {
        // Navigation buttons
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
        
        // Indicators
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
        this._addTouchSupport(heroSlider, nextSlide, prevSlide, stopAutoSlide, restartAutoSlide);
        
        // Intersection Observer for performance
        this._addVisibilityObserver(heroSlider, startAutoSlide, stopAutoSlide);
    },

    _addTouchSupport(heroSlider, nextSlide, prevSlide, stopAutoSlide, restartAutoSlide) {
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
    },

    _addVisibilityObserver(heroSlider, startAutoSlide, stopAutoSlide) {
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
        
        document.addEventListener('visibilitychange', () => {
            if (document.visibilityState === 'visible') {
                startAutoSlide();
            } else {
                stopAutoSlide();
            }
        });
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
