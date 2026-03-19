document.addEventListener('DOMContentLoaded', () => {
    const chatFab = document.getElementById('chatFab');
    const chatWindow = document.getElementById('chatWindow');
    const chatMessages = document.getElementById('chatMessages');
    const chatInput = document.getElementById('chatInput');
    const sendBtn = document.getElementById('sendBtn');
    const typingIndicator = document.getElementById('typingIndicator');
    
    let isChatOpen = false;

    // Toggle Chat
    chatFab.addEventListener('click', () => {
        isChatOpen = !isChatOpen;
        chatWindow.classList.toggle('active');
        chatFab.classList.toggle('active');
        
        if (isChatOpen) {
            chatInput.focus();
            if (chatMessages.children.length === 0) {
                // Add welcome message if chat is empty
                addMessage("Hello! I'm MedClinic AI Assistant. How can I help you today?", 'bot');
            }
        }
    });

    // Send Message
    async function sendMessage() {
        const message = chatInput.value.trim();
        if (!message) return;

        // Add user message
        addMessage(message, 'user');
        chatInput.value = '';
        chatInput.disabled = true;
        sendBtn.disabled = true;

        // Show typing indicator
        showTyping(true);

        try {
            const response = await fetch('/api/chat/send', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ message })
            });

            const data = await response.json();
            
            showTyping(false);
            chatInput.disabled = false;
            sendBtn.disabled = false;
            chatInput.focus();

            if (data.success) {
                addMessage(data.response, 'bot');
            } else {
                addMessage("I apologize, but I encountered an error. Please try again.", 'bot');
            }

        } catch (error) {
            console.error('Chat error:', error);
            showTyping(false);
            chatInput.disabled = false;
            sendBtn.disabled = false;
            addMessage("I apologize, but I'm unable to connect right now. Please check your internet connection.", 'bot');
        }
    }

    // Event Listeners for sending
    sendBtn.addEventListener('click', sendMessage);
    
    chatInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });

    // Helper Functions
    function addMessage(text, type) {
        const messageDiv = document.createElement('div');
        messageDiv.classList.add('message', type);
        
        // Convert URLs to links
        const formattedText = text.replace(/(https?:\/\/[^\s]+)/g, '<a href="$1" target="_blank">$1</a>');
        
        const time = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
        
        messageDiv.innerHTML = `
            ${formattedText}
            <div class="message-time">${time}</div>
        `;
        
        chatMessages.insertBefore(messageDiv, typingIndicator);
        scrollToBottom();
    }

    function showTyping(show) {
        typingIndicator.style.display = show ? 'flex' : 'none';
        scrollToBottom();
    }

    function scrollToBottom() {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
});
