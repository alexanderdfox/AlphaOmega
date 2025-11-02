// Main JavaScript for index page

document.addEventListener('DOMContentLoaded', function() {
    console.log('Superbook MMO loaded');
    
    // Add any animations or effects
    const cards = document.querySelectorAll('.feature-card');
    
    cards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.2}s`;
    });
});

