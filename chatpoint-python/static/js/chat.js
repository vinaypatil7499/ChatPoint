// Initialize Socket.IO
const socket = io();

// State
let currentChatUser = null;
let users = [];
let typingTimeout = null;

// DOM Elements
const contactsList = document.getElementById('contactsList');
const emptyState = document.getElementById('emptyState');
const chatWindow = document.getElementById('chatWindow');
const messagesArea = document.getElementById('messagesArea');
const messageInput = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');
const chatName = document.getElementById('chatName');
const chatStatus = document.getElementById('chatStatus');
const chatAvatar = document.getElementById('chatAvatar');
const typingIndicator = document.getElementById('typingIndicator');
const searchUsers = document.getElementById('searchUsers');
const attachBtn = document.getElementById('attachBtn');
const fileInput = document.getElementById('fileInput');
const imageModal = document.getElementById('imageModal');
const modalImage = document.getElementById('modalImage');
const closeModal = document.getElementById('closeModal');

// Load users
async function loadUsers() {
    try {
        const response = await fetch('/api/users');
        const data = await response.json();
        
        if (data.success) {
            users = data.users;
            renderUsers(users);
        }
    } catch (error) {
        console.error('Error loading users:', error);
        contactsList.innerHTML = '<div class="loading">Error loading contacts</div>';
    }
}

// Render users list
function renderUsers(usersList) {
    if (usersList.length === 0) {
        contactsList.innerHTML = '<div class="loading">No contacts found</div>';
        return;
    }
    
    contactsList.innerHTML = '';
    
    usersList.forEach(user => {
        const contactItem = document.createElement('div');
        contactItem.className = 'contact-item';
        contactItem.dataset.userId = user.id;
        
        contactItem.innerHTML = `
            <div class="avatar">
                ${user.name.charAt(0).toUpperCase()}
                ${user.is_online ? '<div class="online-badge"></div>' : ''}
            </div>
            <div class="contact-details">
                <h4>${user.name}</h4>
                <p>${user.is_online ? 'Online' : 'Offline'}</p>
            </div>
        `;
        
        contactItem.addEventListener('click', () => selectUser(user));
        contactsList.appendChild(contactItem);
    });
}

// Select user to chat with
async function selectUser(user) {
    currentChatUser = user;
    
    // Update UI
    document.querySelectorAll('.contact-item').forEach(item => {
        item.classList.remove('active');
    });
    document.querySelector(`[data-user-id="${user.id}"]`).classList.add('active');
    
    // Show chat window
    emptyState.style.display = 'none';
    chatWindow.style.display = 'flex';
    
    // Update chat header
    chatName.textContent = user.name;
    chatAvatar.textContent = user.name.charAt(0).toUpperCase();
    chatStatus.textContent = user.is_online ? 'Online' : 'Offline';
    chatStatus.className = user.is_online ? 'status online' : 'status';
    
    // Load messages
    await loadMessages(user.id);
    
    // Focus input
    messageInput.focus();
}

// Load messages
async function loadMessages(userId) {
    try {
        const response = await fetch(`/api/messages/${userId}`);
        const data = await response.json();
        
        if (data.success) {
            messagesArea.innerHTML = '';
            data.messages.forEach(msg => {
                displayMessage(msg);
            });
            scrollToBottom();
        }
    } catch (error) {
        console.error('Error loading messages:', error);
    }
}

// Display message
function displayMessage(message) {
    const messageDiv = document.createElement('div');
    messageDiv.className = message.sender_id === currentUserId ? 'message sent' : 'message received';
    
    const bubble = document.createElement('div');
    bubble.className = 'message-bubble';
    
    // Handle file/image
    if (message.file_url) {
        const isImage = /\.(jpg|jpeg|png|gif|webp)$/i.test(message.file_url);
        
        if (isImage) {
            const img = document.createElement('img');
            img.src = message.file_url;
            img.className = 'message-image';
            img.alt = 'Image';
            img.addEventListener('click', () => showImageModal(message.file_url));
            bubble.appendChild(img);
        } else {
            const fileDiv = document.createElement('div');
            fileDiv.className = 'message-file';
            fileDiv.innerHTML = `
                <span>📎</span>
                <a href="${message.file_url}" target="_blank">View File</a>
            `;
            bubble.appendChild(fileDiv);
        }
    }
    
    // Handle text
    if (message.message_text) {
        const textDiv = document.createElement('div');
        textDiv.className = 'message-text';
        textDiv.textContent = message.message_text;
        bubble.appendChild(textDiv);
    }
    
    // Timestamp
    const time = document.createElement('div');
    time.className = 'message-time';
    time.textContent = formatTime(message.timestamp);
    bubble.appendChild(time);
    
    messageDiv.appendChild(bubble);
    messagesArea.appendChild(messageDiv);
}

// Send message
async function sendMessage() {
    const text = messageInput.value.trim();
    
    if (!text && !currentChatUser) return;
    
    const messageData = {
        receiver_id: currentChatUser.id,
        message_text: text,
        file_url: null
    };
    
    // Emit via WebSocket
    socket.emit('send_message', messageData);
    
    // Clear input
    messageInput.value = '';
    
    // Stop typing indicator
    socket.emit('typing', {
        receiver_id: currentChatUser.id,
        is_typing: false
    });
}

// Handle file upload
async function handleFileUpload(file) {
    if (!currentChatUser) return;
    
    const formData = new FormData();
    formData.append('file', file);
    
    try {
        const response = await fetch('/api/upload', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.success) {
            // Send message with file
            socket.emit('send_message', {
                receiver_id: currentChatUser.id,
                message_text: null,
                file_url: data.file_url
            });
        }
    } catch (error) {
        console.error('Error uploading file:', error);
        alert('Failed to upload file');
    }
}

// Format time
function formatTime(timestamp) {
    const date = new Date(timestamp);
    const now = new Date();
    const diff = now - date;
    
    // If today, show time
    if (diff < 86400000) {
        return date.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });
    }
    
    // If this week, show day
    if (diff < 604800000) {
        return date.toLocaleDateString('en-US', { weekday: 'short' });
    }
    
    // Otherwise show date
    return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
}

// Scroll to bottom
function scrollToBottom() {
    messagesArea.scrollTop = messagesArea.scrollHeight;
}

// Show image modal
function showImageModal(imageUrl) {
    modalImage.src = imageUrl;
    imageModal.style.display = 'flex';
}

// Search users
searchUsers.addEventListener('input', (e) => {
    const query = e.target.value.toLowerCase();
    const filtered = users.filter(user => 
        user.name.toLowerCase().includes(query) || 
        user.email.toLowerCase().includes(query)
    );
    renderUsers(filtered);
});

// Send button click
sendBtn.addEventListener('click', sendMessage);

// Enter key to send
messageInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

// Typing indicator
messageInput.addEventListener('input', () => {
    if (!currentChatUser) return;
    
    socket.emit('typing', {
        receiver_id: currentChatUser.id,
        is_typing: true
    });
    
    // Clear previous timeout
    if (typingTimeout) {
        clearTimeout(typingTimeout);
    }
    
    // Set new timeout
    typingTimeout = setTimeout(() => {
        socket.emit('typing', {
            receiver_id: currentChatUser.id,
            is_typing: false
        });
    }, 1000);
});

// Attach file button
attachBtn.addEventListener('click', () => {
    fileInput.click();
});

// File input change
fileInput.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (file) {
        handleFileUpload(file);
    }
    fileInput.value = '';
});

// Close modal
closeModal.addEventListener('click', () => {
    imageModal.style.display = 'none';
});

imageModal.addEventListener('click', (e) => {
    if (e.target === imageModal) {
        imageModal.style.display = 'none';
    }
});

// Socket.IO Events
socket.on('connect', () => {
    console.log('Connected to server');
});

socket.on('disconnect', () => {
    console.log('Disconnected from server');
});

socket.on('receive_message', (data) => {
    // Only display if message is for current chat
    if (currentChatUser && 
        ((data.sender_id === currentChatUser.id && data.receiver_id === currentUserId) ||
         (data.sender_id === currentUserId && data.receiver_id === currentChatUser.id))) {
        displayMessage(data);
        scrollToBottom();
    }
});

socket.on('user_online', (data) => {
    // Update user status in list
    const user = users.find(u => u.id === data.user_id);
    if (user) {
        user.is_online = true;
        renderUsers(users);
        
        // Update chat header if chatting with this user
        if (currentChatUser && currentChatUser.id === data.user_id) {
            chatStatus.textContent = 'Online';
            chatStatus.className = 'status online';
        }
    }
});

socket.on('user_offline', (data) => {
    // Update user status in list
    const user = users.find(u => u.id === data.user_id);
    if (user) {
        user.is_online = false;
        user.last_seen = data.last_seen;
        renderUsers(users);
        
        // Update chat header if chatting with this user
        if (currentChatUser && currentChatUser.id === data.user_id) {
            chatStatus.textContent = 'Offline';
            chatStatus.className = 'status';
        }
    }
});

socket.on('user_typing', (data) => {
    // Show typing indicator if current chat user is typing
    if (currentChatUser && data.user_id === currentChatUser.id && data.receiver_id === currentUserId) {
        if (data.is_typing) {
            typingIndicator.querySelector('span').textContent = data.name;
            typingIndicator.style.display = 'block';
        } else {
            typingIndicator.style.display = 'none';
        }
    }
});

// Initialize
loadUsers();
