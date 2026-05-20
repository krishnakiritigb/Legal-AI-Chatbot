import React, { useState } from 'react';
import './styles/chat.css';
import axios from "axios"
const Chat = () => {
  const [messages, setMessages] = useState([]);
  const [userInput, setUserInput] = useState('');

  const handleSend = () => {
    const newMessage = { text: userInput, sender: 'user' };
    setMessages([...messages, newMessage]);

    // Here, you would call your chatbot API and get the response
    // For now, we'll just simulate a bot response
    const botResponse = { text: `Echo: ${userInput}`, sender: 'bot' };
    setMessages([...messages, newMessage, botResponse]);

    axios.post('http://localhost:8000/chat', {
        message: userInput,
      })
      .then((response) => {
        const botResponse = { text: response.data.message, sender: 'bot' };
        setMessages([...messages, botResponse]);
      })
      .catch((error) => {
        console.error('Error sending message:', error);
      });

    setUserInput(''); // Clear input after sending
  };

  return (
    <div className="chat-container">
      <div className="messages">
        {messages.map((message, index) => (
          <div key={index} className={`message ${message.sender}`}>
            {message.text}
          </div>
        ))}
      </div>
      <div className="input-area">
        <input
          type="text"
          value={userInput}
          onChange={(e) => setUserInput(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && handleSend()}
        />
        <button onClick={handleSend}>Send</button>
      </div>
    </div>
  );
};

export default Chat;
