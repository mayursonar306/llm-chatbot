import { useState } from "react";
import axios from "axios";

function App() {

  const [message, setMessage] = useState("");

  const [messages, setMessages] = useState([]);

  const sessionId = "chat002";

  const sendMessage = async () => {

    if (!message.trim()) return;

    // USER MESSAGE

    const userMessage = {
      role: "user",
      content: message
    };

    setMessages((prev) => [...prev, userMessage]);

    try {

      const response = await axios.post(
        "http://127.0.0.1:8000/chat/",
        {
          session_id: sessionId,
          message: message
        }
      );

      const aiMessage = {
        role: "assistant",
        content: response.data.response
      };

      setMessages((prev) => [...prev, aiMessage]);

    } catch (error) {

      console.log(error);

    }

    setMessage("");
  };

  return (
    <div className="h-screen flex flex-col bg-gray-100">

      {/* HEADER */}

      <div className="bg-black text-white p-4 text-xl font-bold">
        AI Chatbot
      </div>

      {/* CHAT AREA */}

      <div className="flex-1 overflow-y-auto p-4 space-y-4">

        {messages.map((msg, index) => (

          <div
            key={index}
            className={`p-3 rounded-lg max-w-xl ${
              msg.role === "user"
                ? "bg-blue-500 text-white ml-auto"
                : "bg-gray-200 text-black"
            }`}
          >
            {msg.content}
          </div>
        ))}

      </div>

      {/* INPUT AREA */}

      <div className="p-4 bg-white flex gap-2">

        <input
          type="text"
          placeholder="Type message..."
          className="flex-1 border p-3 rounded-lg"
          value={message}
          onChange={(e) => setMessage(e.target.value)}
        />

        <button
          onClick={sendMessage}
          className="bg-black text-white px-5 rounded-lg"
        >
          Send
        </button>

      </div>

    </div>
  );
}

export default App;