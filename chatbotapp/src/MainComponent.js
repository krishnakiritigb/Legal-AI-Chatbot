// MainComponent.js
import React from "react";
import Nav from "./AppBar";
import LeftMenu from "./Leftmenu";
import Input from "./Input";
import Chat from "./Chat";
const MainComponent = () => {
  const handleSend = (message) => {
    // Handle sending the message
    console.log("Sending message:", message);
  };

  return (
    <div style={{ display: 'flex', height: '100vh' }}>
      <div style={{ width: '30%', minWidth: '250px' }}> {/* Accordion width */}
      <Nav/>
      <LeftMenu />
      </div>
      <div style={{ width: '70%', padding: '20px' }}> {/* Chat component width */}
        <Chat onSend={handleSend} />
      </div>
    </div>
  );
};

export default MainComponent;
