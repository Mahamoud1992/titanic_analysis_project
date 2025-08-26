// Custom JavaScript for Titanic Analysis
document.addEventListener('DOMContentLoaded', function() {
    console.log('Titanic Analysis App loaded successfully! 🚢');
    
    // Animation for stats cards
    const statsCards = document.querySelectorAll('.stats-card');
    statsCards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.1}s`;
    });
    
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // Tooltip initialization
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    const tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Chart data simulation (for future use)
    window.titanicChartData = {
        survivalByClass: [62.96, 47.28, 24.24],
        survivalByGender: [18.89, 74.20],
        ageDistribution: Array.from({length: 10}, () => Math.floor(Math.random() * 100))
    };
    
    // Export functionality
    window.exportData = function(format) {
        alert(`Exporting data in ${format} format... (Functionality to be implemented)`);
    };
});

// Utility functions
function formatNumber(number) {
    return new Intl.NumberFormat('fr-FR').format(number);
}

function formatPercentage(number) {
    return new Intl.NumberFormat('fr-FR', { 
        style: 'percent', 
        minimumFractionDigits: 1 
    }).format(number);
}

// API functions (for future use)
async function fetchTitanicData() {
    try {
        const response = await fetch('/api/titanic-data/');
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Error fetching Titanic data:', error);
        return null;
    }
}

// Local storage utilities
const Storage = {
    set: (key, value) => {
        localStorage.setItem(`titanic_${key}`, JSON.stringify(value));
    },
    get: (key) => {
        const item = localStorage.getItem(`titanic_${key}`);
        return item ? JSON.parse(item) : null;
    },
    remove: (key) => {
        localStorage.removeItem(`titanic_${key}`);
    }
};