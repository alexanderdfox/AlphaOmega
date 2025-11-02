// Game JavaScript
let socket;
let currentStoryId = null;
let storyPhase = 0;

// Initialize game
document.addEventListener('DOMContentLoaded', function() {
    initializeSocket();
    loadPlayerStats();
    loadWorldInfo();
});

// Initialize WebSocket connection
function initializeSocket() {
    socket = io();
    
    socket.on('connect', function() {
        console.log('Connected to server');
    });
    
    socket.on('player_joined', function(data) {
        updateOnlineCount(data.online_count);
        addChatMessage('system', `${data.player} joined the world`);
    });
    
    socket.on('player_left', function(data) {
        updateOnlineCount(data.online_count);
        addChatMessage('system', `${data.player} left the world`);
    });
    
    socket.on('chat_message', function(data) {
        addChatMessage(data.player, data.message);
    });
    
    socket.on('player_progress', function(data) {
        addChatMessage('achievement', `${data.player}: ${data.achievement}`);
    });
    
    socket.on('choices_response', function(data) {
        displayChoices(data.choices);
    });
    
    socket.on('consequence', function(data) {
        displayConsequence(data.consequence, data.image_url);
    });
    
    socket.on('story_complete', function(data) {
        displayStoryComplete(data);
    });
    
    socket.on('generated_story', function(data) {
        displayGeneratedStory(data);
    });
}

// Load player statistics
async function loadPlayerStats() {
    try {
        const response = await fetch('/api/player/stats');
        const stats = await response.json();
        
        if (stats) {
            document.getElementById('wisdomStat').textContent = stats.wisdom_level || 1;
            document.getElementById('faithStat').textContent = stats.faith_level || 1;
            document.getElementById('storiesStat').textContent = stats.stories_completed || 0;
            document.getElementById('pointsStat').textContent = stats.knowledge_points || 0;
        }
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

// Load world information
async function loadWorldInfo() {
    try {
        const response = await fetch('/api/world/info');
        const info = await response.json();
        
        updateOnlineCount(info.active_players);
        document.getElementById('currentEra').textContent = info.current_era || 'Creation';
        document.getElementById('onlineCount').textContent = info.active_players || 0;
    } catch (error) {
        console.error('Error loading world info:', error);
    }
}

// Update online player count
function updateOnlineCount(count) {
    document.getElementById('onlineCount').textContent = count;
}

// Show story selection for an era
async function showStorySelection(era) {
    try {
        const response = await fetch('/api/stories/available');
        const stories = await response.json();
        
        const eraStories = stories.filter(s => s.era === era);
        
        if (eraStories.length === 0) {
            alert('No stories available in this era yet!');
            return;
        }
        
        const storyList = eraStories.map(story => 
            `<div class="story-item" onclick="startStory(${story.id})">
                <h4>${story.title}</h4>
                <p>${story.book} ${story.chapter_start}-${story.chapter_end}</p>
                <p class="story-desc">${story.description}</p>
            </div>`
        ).join('');
        
        document.getElementById('gameView').innerHTML = `
            <div class="story-display">
                <h2>📜 ${era} Adventures</h2>
                <div class="story-list">
                    ${storyList}
                </div>
                <button class="btn btn-secondary" onclick="location.reload()">Back</button>
            </div>
        `;
    } catch (error) {
        console.error('Error loading stories:', error);
        alert('Error loading stories. Please try again.');
    }
}

// Show all Bible books for any time period
async function showAllBooks() {
    try {
        const response = await fetch('/api/stories/available');
        const stories = await response.json();
        
        if (stories.length === 0) {
            alert('No stories available yet!');
            return;
        }
        
        // Group by book
        const bookGroups = {};
        stories.forEach(story => {
            if (!bookGroups[story.book]) {
                bookGroups[story.book] = [];
            }
            bookGroups[story.book].push(story);
        });
        
        // Create story list grouped by book
        const storyList = Object.entries(bookGroups).map(([book, bookStories]) => {
            const chapterList = bookStories.map(story => 
                `<span class="chapter-btn" onclick="startStory(${story.id})">
                    ${story.chapter_start}
                </span>`
            ).join(' ');
            
            return `
                <div class="book-group">
                    <h3>${book} (${bookStories.length} chapters)</h3>
                    <div class="chapters-list">
                        ${chapterList}
                    </div>
                </div>
            `;
        }).join('');
        
        document.getElementById('gameView').innerHTML = `
            <div class="story-display">
                <h2>📚 All Bible Books - Any Time Period</h2>
                <p>Click on any chapter number to start that adventure</p>
                <div class="all-books-list" style="max-height: 600px; overflow-y: auto;">
                    ${storyList}
                </div>
                <button class="btn btn-secondary" onclick="location.reload()" style="margin-top: 20px;">Back</button>
            </div>
        `;
    } catch (error) {
        console.error('Error loading all books:', error);
        alert('Error loading stories. Please try again.');
    }
}

// Start a story
async function startStory(storyId) {
    try {
        const response = await fetch(`/api/story/${storyId}/start`, {
            method: 'POST'
        });
        const data = await response.json();
        
        if (data.success) {
            currentStoryId = storyId;
            storyPhase = 0;
            
            displayStoryIntro(data.intro, data.story);
            
            // Start the choice sequence after intro
            setTimeout(() => {
                requestNextChoices(data.story);
            }, 3000);
        } else {
            alert('Error starting story: ' + data.message);
        }
    } catch (error) {
        console.error('Error starting story:', error);
        alert('Error starting story. Please try again.');
    }
}

// Display story introduction
function displayStoryIntro(intro, story) {
    const html = `
        <div class="story-display">
            <div class="story-intro">
                ${intro.split('\n').map(p => `<p>${p}</p>`).join('')}
            </div>
        </div>
    `;
    document.getElementById('gameView').innerHTML = html;
}

// Display generated custom story
function displayGeneratedStory(data) {
    const html = `
        <div class="story-display">
            <h2>${data.book} Chapter ${data.chapter}</h2>
            <div class="story-intro">
                ${data.intro.split('\n').map(p => `<p>${p}</p>`).join('')}
            </div>
            <button class="btn btn-primary" onclick="location.reload()">Back to Era Selection</button>
        </div>
    `;
    document.getElementById('gameView').innerHTML = html;
}

// Request next choices
function requestNextChoices(story) {
    storyPhase++;
    const context = `${story.description} - Part ${storyPhase}`;
    const situation = "You encounter a critical moment in the story...";
    
    socket.emit('request_choices', { context, situation });
}

// Display choices
function displayChoices(choicesText) {
    const choices = parseChoices(choicesText);
    const choicesHtml = choices.map((choice, index) => 
        `<button class="choice-btn" onclick="selectChoiceEnhanced('${choice.letter}')">
            <strong>${choice.letter})</strong> ${choice.text}
        </button>`
    ).join('');
    
    const progressIndicator = typeof createProgressIndicator === 'function' ? createProgressIndicator(3, storyPhase) : '';
    
    const html = `
        <div class="story-display">
            ${progressIndicator}
            <div class="story-section">
                <h3>🤔 What will you observe?</h3>
                ${typeof showRobotMessage === 'function' ? showRobotMessage('Choose how to use your optical sensors...') : ''}
                <div class="choices-container">
                    ${choicesHtml}
                </div>
            </div>
        </div>
    `;
    document.getElementById('gameView').innerHTML = html;
}

// Parse choices text
function parseChoices(choicesText) {
    const lines = choicesText.split('\n').filter(line => line.trim());
    const choices = [];
    
    for (const line of lines) {
        const match = line.match(/^([A-C])\)\s*(.+)$/);
        if (match) {
            choices.push({ letter: match[1], text: match[2].trim() });
        }
    }
    
    return choices;
}

// Select a choice
function selectChoice(choice) {
    const context = document.querySelector('.story-section h3')?.textContent || 'Current situation';
    
    socket.emit('submit_choice', {
        choice: choice,
        context: context
    });
}

// Display consequence
function displayConsequence(consequence, image_url) {
    // Build image HTML if available
    let imageHtml = '';
    if (image_url) {
        imageHtml = `
            <div class="observation-image-container">
                <img src="${image_url}" alt="Optical sensor observation" class="observation-image" onerror="this.style.display='none'">
                <div class="observation-image-label">🤖 Optical Sensor Image</div>
            </div>
        `;
    }
    
    const html = `
        ${typeof showRobotMessage === 'function' ? showRobotMessage('Your optical sensors captured this data:') : ''}
        ${imageHtml}
        <div class="consequence-display">
            <p>${consequence}</p>
        </div>
    `;
    
    const currentHtml = document.getElementById('gameView').innerHTML;
    // Remove any loading spinners
    const cleanHtml = currentHtml.replace(/<div class="loading-message">[\s\S]*?<\/div>/g, '');
    document.getElementById('gameView').innerHTML = cleanHtml + html;
    
    // Request next choices or complete story
    if (storyPhase < 3) {
        setTimeout(() => {
            const loading = typeof showLoading === 'function' ? showLoading('Preparing next observation') : '';
            document.getElementById('gameView').innerHTML += loading;
            setTimeout(() => requestNextChoices({ description: 'Story continues' }), 1000);
        }, 2500);
    } else {
        setTimeout(() => {
            const loading = typeof showLoading === 'function' ? showLoading('Analyzing complete observation') : '';
            document.getElementById('gameView').innerHTML += loading;
            setTimeout(() => socket.emit('complete_story'), 1500);
        }, 2500);
    }
}

// Display story completion
function displayStoryComplete(data) {
    const html = `
        <div class="story-display">
            <div class="story-section">
                <h3>✨ Observation Complete! ✨</h3>
                <div class="consequence-display">
                    ${data.conclusion.split('\n').map(p => `<p>${p}</p>`).join('')}
                </div>
                <div class="results">
                    <h4>Analysis Results:</h4>
                    <p><strong>Score:</strong> <span class="score-increase">${data.score}/100</span></p>
                    <p><strong>Wisdom Level:</strong> ${data.wisdom}</p>
                    <p><strong>Faith Level:</strong> ${data.faith}</p>
                </div>
                <button class="btn btn-primary" onclick="location.reload()">Back to Era Selection</button>
            </div>
        </div>
    `;
    document.getElementById('gameView').innerHTML = html;
    
    // Reload stats and check achievements
    loadPlayerStats().then(() => {
        if (typeof checkAchievements === 'function') {
            checkAchievements({
                stories_completed: parseInt(document.getElementById('storiesStat').textContent) || 0,
                wisdom_level: parseInt(document.getElementById('wisdomStat').textContent) || 1,
                faith_level: parseInt(document.getElementById('faithStat').textContent) || 1
            });
        }
    });
}

// Custom story functions
function showCustomStory() {
    document.getElementById('customStoryForm').style.display = 'block';
}

async function startCustomStory() {
    const book = document.getElementById('customBook').value;
    const chapter = document.getElementById('customChapter').value;
    
    if (!book || !chapter) {
        alert('Please enter both book and chapter');
        return;
    }
    
    const context = document.getElementById('customContext').value || '';
    
    socket.emit('request_story_generation', {
        book: book,
        chapter: chapter,
        context: context
    });
}

// Chat functions
function sendChatMessage() {
    const input = document.getElementById('chatInput');
    const message = input.value.trim();
    
    if (message) {
        socket.emit('chat_message', { text: message });
        input.value = '';
    }
}

// Add Enter key support for chat
document.getElementById('chatInput')?.addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        sendChatMessage();
    }
});

// Account management functions
function showAccountMenu() {
    const menu = `
        <div class="account-menu" style="padding: 20px; background: rgba(102, 126, 234, 0.1); border-radius: 10px; margin: 20px;">
            <h3>Account Management</h3>
            <button onclick="deleteMyAccount()" class="btn btn-danger btn-small" style="margin-top: 10px;">Delete My Account</button>
            <button onclick="window.location.href='/reset-password'" class="btn btn-secondary btn-small" style="margin-top: 10px;">Change Password</button>
        </div>
    `;
    document.getElementById('gameView').innerHTML = menu;
}

async function deleteMyAccount() {
    if (!confirm('⚠️ WARNING: This will permanently delete your account and all progress!\n\nAre you absolutely sure?')) {
        return;
    }
    
    if (!confirm('This cannot be undone. Final confirmation?')) {
        return;
    }
    
    try {
        const response = await fetch('/api/account/delete', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'}
        });
        
        const data = await response.json();
        
        if (data.success) {
            alert('Account deleted. Redirecting to home page...');
            window.location.href = '/';
        } else {
            alert('Error: ' + data.message);
        }
    } catch (error) {
        alert('Error deleting account: ' + error.message);
    }
}

// Admin function for deleting all users
async function deleteAllUsers() {
    if (!confirm('⚠️ ADMIN: Delete ALL users? This is irreversible!')) {
        return;
    }
    
    if (!confirm('FINAL WARNING: All user data will be permanently deleted!')) {
        return;
    }
    
    try {
        const response = await fetch('/api/admin/delete-all-users', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'}
        });
        
        const data = await response.json();
        alert(data.message);
        
        if (data.success) {
            window.location.href = '/';
        }
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

// Add chat message to display
function addChatMessage(sender, text) {
    const chatMessages = document.getElementById('chatMessages');
    const timestamp = new Date().toLocaleTimeString();
    
    let messageClass = 'chat-message';
    let displaySender = sender;
    
    if (sender === 'system') {
        messageClass += ' system-message';
        displaySender = 'System';
    } else if (sender === 'achievement') {
        messageClass += ' achievement-message';
        displaySender = '🎉 Achievement';
    }
    
    const messageDiv = document.createElement('div');
    messageDiv.className = messageClass;
    messageDiv.innerHTML = `
        <div class="sender">${displaySender}</div>
        <div class="text">${text}</div>
        <div class="timestamp">${timestamp}</div>
    `;
    
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

