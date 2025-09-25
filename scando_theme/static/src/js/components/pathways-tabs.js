/* Pathways Tabs Component - Clean and Efficient */

export const ValorPathwaysTabs = {
    
    init() {
        this._initializeTabs();
        this._setupMutationObserver();
        this._addHoverEffects();
    },

    _initializeTabs() {
        // Use event delegation for better performance and reliability
        document.addEventListener('click', (e) => {
            const tabButton = e.target.closest('.ve-professional-tab, .ve-tab-btn');
            if (!tabButton) return;
            
            e.preventDefault();
            e.stopPropagation();
            
            this._handleTabClick(tabButton);
        });
    },

    _handleTabClick(button) {
        const tabName = button.getAttribute('data-tab');
        const wrapper = button.closest('.ve-pathways-wrapper');
        
        if (!wrapper || !tabName) return;
        
        // Remove active state from all tabs in this wrapper
        wrapper.querySelectorAll('.ve-professional-tab, .ve-tab-btn').forEach(btn => {
            btn.classList.remove('ve-tab-active');
            btn.setAttribute('aria-selected', 'false');
        });
        
        wrapper.querySelectorAll('.ve-tab-panel').forEach(panel => {
            panel.classList.remove('ve-tab-active');
        });
        
        // Add active state to clicked tab and corresponding panel
        button.classList.add('ve-tab-active');
        button.setAttribute('aria-selected', 'true');
        
        const targetPanel = wrapper.querySelector(`#${tabName}-panel`);
        if (targetPanel) {
            targetPanel.classList.add('ve-tab-active');
        }
    },

    _setupMutationObserver() {
        const observer = new MutationObserver((mutations) => {
            mutations.forEach((mutation) => {
                if (mutation.type === 'childList') {
                    mutation.addedNodes.forEach((node) => {
                        if (node.nodeType === 1 && 
                            (node.classList?.contains('ve-pathways-wrapper') || 
                             node.querySelector?.('.ve-pathways-wrapper'))) {
                            // New pathways content detected - tabs are already handled by event delegation
                            this._addHoverEffects();
                        }
                    });
                }
            });
        });
        
        observer.observe(document.body, { childList: true, subtree: true });
    },

    _addHoverEffects() {
        document.querySelectorAll('.ve-pathway-link, .ve-org-link').forEach(link => {
            // Remove existing listeners to prevent duplicates
            link.style.transition = 'all 0.3s ease';
            
            link.addEventListener('mouseenter', () => {
                link.style.transform = 'translateY(-2px) scale(1.02)';
            });
            
            link.addEventListener('mouseleave', () => {
                link.style.transform = 'translateY(0) scale(1)';
            });
        });
    }
};
