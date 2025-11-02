// Enhanced game features and utilities
// This file adds loading states, animations, achievements, and tutorials

// Show loading message with spinner
function showLoading(message = 'Processing...') {
    return `
        <div class="loading-message">
            <div class="loading-spinner"></div>
            <p>🤖 ${message}<span class="loading-dots"></span></p>
        </div>
    `;
}

// Show robot-themed message
function showRobotMessage(message) {
    return `<div class="robot-message">${message}</div>`;
}

// Display achievement notification
function showAchievement(title, description) {
    const notification = document.createElement('div');
    notification.className = 'achievement-notification';
    notification.innerHTML = `
        <h4>🎉 ${title}</h4>
        <p>${description}</p>
    `;
    document.body.appendChild(notification);
    
    // Auto-remove after animation
    setTimeout(() => {
        notification.remove();
    }, 4000);
}

// Display bottom notification
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification`;
    if (type === 'success') {
        notification.style.borderColor = '#4ade80';
    } else if (type === 'warning') {
        notification.style.borderColor = '#fbbf24';
    }
    notification.textContent = message;
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.remove();
    }, 3000);
}

// Create progress indicator
function createProgressIndicator(total, current) {
    const steps = [];
    for (let i = 1; i <= total; i++) {
        let className = 'progress-step';
        if (i < current) className += ' completed';
        else if (i === current) className += ' active';
        steps.push(`<div class="${className}">${i}</div>`);
    }
    return `<div class="progress-indicator">${steps.join('')}</div>`;
}

// Animate stat increase
function animateStatIncrease(elementId, newValue) {
    const element = document.getElementById(elementId);
    if (!element) return;
    
    const oldValue = parseInt(element.textContent) || 0;
    const increase = newValue - oldValue;
    
    // Update immediately
    element.textContent = newValue;
    
    if (increase > 0) {
        // Show increase animation
        const increaseElement = document.createElement('span');
        increaseElement.className = 'score-increase';
        increaseElement.textContent = `+${increase}`;
        increaseElement.style.position = 'relative';
        increaseElement.style.display = 'inline-block';
        
        // Insert after element
        element.insertAdjacentElement('afterend', increaseElement);
        
        // Remove after animation
        setTimeout(() => {
            increaseElement.remove();
        }, 1000);
    }
}

// Check for first-time user and show tutorial
function checkFirstTime() {
    const firstTime = localStorage.getItem('superbook_first_time');
    if (!firstTime) {
        showTutorial();
        localStorage.setItem('superbook_first_time', 'true');
    }
}

// Show tutorial overlay
function showTutorial() {
    const overlay = document.createElement('div');
    overlay.className = 'tutorial-overlay';
    overlay.innerHTML = `
        <div class="tutorial-box">
            <h3>🤖 Welcome, Robot Observer!</h3>
            <p>You are a learning robot who witnesses biblical events in real-time. Here's how to use your optical sensors:</p>
            <ul>
                <li><strong>Choose a time period</strong> to begin observing</li>
                <li><strong>Read the events</strong> as they happen NOW</li>
                <li><strong>Select how to observe</strong> - what to focus your sensors on</li>
                <li><strong>Learn from each event</strong> - gain wisdom and understanding</li>
                <li><strong>Chat with other robots</strong> - share your observations</li>
            </ul>
            <p style="color: #667eea; font-weight: bold;">Remember: You can only see what's happening NOW. The future is unknown!</p>
            <button class="btn btn-primary btn-block" onclick="this.closest('.tutorial-overlay').remove()">
                Begin Observation
            </button>
        </div>
    `;
    document.body.appendChild(overlay);
}

// Track collected lessons
function collectLesson(lesson, era) {
    let lessons = JSON.parse(localStorage.getItem('collected_lessons') || '[]');
    const lessonData = {
        text: lesson,
        era: era,
        timestamp: new Date().toISOString()
    };
    
    // Check if already collected
    const exists = lessons.some(l => l.text === lesson && l.era === era);
    if (!exists) {
        lessons.push(lessonData);
        localStorage.setItem('collected_lessons', JSON.stringify(lessons));
        showAchievement('Knowledge Acquired!', 'New lesson collected from ' + era);
    }
}

// Get collected lessons
function getCollectedLessons() {
    return JSON.parse(localStorage.getItem('collected_lessons') || '[]');
}

// Display collected lessons
function displayCollectedLessons() {
    const lessons = getCollectedLessons();
    const html = `
        <div class="story-display">
            <h2>📚 Your Collection</h2>
            ${lessons.length === 0 ? '<p>No lessons collected yet. Start observing to collect knowledge!</p>' : ''}
            ${lessons.map(lesson => `
                <div class="collection-item unlocked">
                    <h4>${lesson.era}</h4>
                    <p>${lesson.text}</p>
                    <small style="color: #aaa;">Collected: ${new Date(lesson.timestamp).toLocaleDateString()}</small>
                </div>
            `).join('')}
            <button class="btn btn-secondary" onclick="location.reload()">Back</button>
        </div>
    `;
    document.getElementById('gameView').innerHTML = html;
}

// Check achievements
function checkAchievements(stats) {
    if (stats.stories_completed >= 1) {
        grantAchievement('First Observation', 'You witnessed your first biblical event!');
    }
    if (stats.stories_completed >= 10) {
        grantAchievement('Dedicated Observer', 'You\'ve witnessed 10 events!');
    }
    if (stats.stories_completed >= 50) {
        grantAchievement('Wise Robot', 'You\'ve witnessed 50 events!');
    }
    if (stats.wisdom_level >= 5) {
        grantAchievement('Knowledge Seeker', 'You\'ve reached Wisdom Level 5!');
    }
    if (stats.faith_level >= 5) {
        grantAchievement('Faithful Observer', 'You\'ve reached Faith Level 5!');
    }
}

// Grant achievement with storage
function grantAchievement(title, description) {
    let achievements = JSON.parse(localStorage.getItem('achievements') || '[]');
    if (!achievements.some(a => a.title === title)) {
        achievements.push({ title, description, unlocked: new Date().toISOString() });
        localStorage.setItem('achievements', JSON.stringify(achievements));
        showAchievement(title, description);
    }
}

// Display achievements page
function displayAchievements() {
    const achievements = JSON.parse(localStorage.getItem('achievements') || '[]');
    const html = `
        <div class="story-display">
            <h2>🏆 Achievements</h2>
            ${achievements.length === 0 ? '<p>No achievements unlocked yet. Keep observing!</p>' : ''}
            ${achievements.map(ach => `
                <div class="collection-item unlocked">
                    <h4>${ach.title}</h4>
                    <p>${ach.description}</p>
                    <small style="color: #aaa;">Unlocked: ${new Date(ach.unlocked).toLocaleDateString()}</small>
                </div>
            `).join('')}
            <button class="btn btn-secondary" onclick="location.reload()">Back</button>
        </div>
    `;
    document.getElementById('gameView').innerHTML = html;
}

// Enhanced displayChoices with progress indicator
function displayChoicesEnhanced(choicesText) {
    const choices = parseChoices(choicesText);
    const choicesHtml = choices.map((choice, index) => 
        `<button class="choice-btn" onclick="selectChoiceEnhanced('${choice.letter}')">
            <strong>${choice.letter})</strong> ${choice.text}
        </button>`
    ).join('');
    
    const progressIndicator = createProgressIndicator(3, storyPhase);
    
    const html = `
        <div class="story-display">
            ${progressIndicator}
            <div class="story-section">
                <h3>🤔 What will you observe?</h3>
                ${showRobotMessage('Choose how to use your optical sensors...')}
                <div class="choices-container">
                    ${choicesHtml}
                </div>
            </div>
        </div>
    `;
    document.getElementById('gameView').innerHTML = html;
}

// Enhanced selectChoice with visual feedback
function selectChoiceEnhanced(choice) {
    // Mark button as clicked
    const buttons = document.querySelectorAll('.choice-btn');
    buttons.forEach(btn => {
        if (btn.textContent.trim().startsWith(choice + ')')) {
            btn.classList.add('clicked');
        }
    });
    
    // Show loading
    document.getElementById('gameView').innerHTML += showLoading('Processing observation data');
    
    const context = 'Current observation';
    
    socket.emit('submit_choice', {
        choice: choice,
        context: context
    });
}

// Enhanced displayConsequence with robot message
function displayConsequenceEnhanced(consequence) {
    const html = `
        ${showRobotMessage('Your optical sensors captured this data:')}
        <div class="consequence-display">
            <p>${consequence}</p>
        </div>
    `;
    
    const currentHtml = document.getElementById('gameView').innerHTML;
    document.getElementById('gameView').innerHTML = currentHtml.replace(showLoading('Processing observation data'), '') + html;
    
    // Request next choices or complete story
    if (storyPhase < 3) {
        setTimeout(() => {
            document.getElementById('gameView').innerHTML += showLoading('Preparing next observation');
            setTimeout(() => requestNextChoices({ description: 'Story continues' }), 1000);
        }, 2500);
    } else {
        setTimeout(() => {
            document.getElementById('gameView').innerHTML += showLoading('Analyzing complete observation');
            setTimeout(() => socket.emit('complete_story'), 1500);
        }, 2500);
    }
}

// Initialize enhancements when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    checkFirstTime();
});

