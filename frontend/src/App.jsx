
import { useState } from "react";
import "./App.css";

const API_URL =
  import.meta.env.VITE_API_URL || "http://127.0.0.1:8000/api/chat";

const suggestions = [
  "What happens when a UPI payment fails after the amount is debited?",
  "What documents are required for KYC?",
  "What are the eligibility criteria for a personal loan?",
  "What is the minimum credit score required to qualify for a personal loan?"
];

function App() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const sendMessage = async (text) => {
    const userQuestion = text.trim();

    if (!userQuestion || loading) return;

    setMessages((previous) => [
      ...previous,
      { role: "user", text: userQuestion }
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          question: userQuestion
        })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Something went wrong.");
      }

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          text: data.answer,
          sources: data.sources || []
        }
      ]);
    } catch (error) {
      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          text: `Sorry, I couldn't process your request. ${error.message}`,
          sources: []
        }
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    sendMessage(question);
  };

  const clearChat = () => {
    setMessages([]);
    setQuestion("");
  };

  return (
    <div className="app">
      <header className="navbar">
        <div className="brand">
          <div className="brand-icon">F</div>
          <div>
            <h2>FinBase</h2>
            <span>Customer Support Assistant</span>
          </div>
        </div>

        <button className="clear-button" onClick={clearChat}>
          New chat
        </button>
      </header>

      <main className="chat-container">
        <section className="welcome">
          <div className="welcome-icon">✦</div>
          <p className="eyebrow">FINBASE AI ASSISTANT</p>
          <h1>How can I help you today?</h1>
          <p className="subtitle">
            Ask me about payments, banking, credit cards,
            loans, fixed deposits and more.
          </p>
        </section>

        {messages.length === 0 && (
          <section className="suggestions">
            {suggestions.map((item, index) => (
              <button
                className="suggestion-card"
                key={index}
                onClick={() => sendMessage(item)}
                disabled={loading}
              >
                <span>{item}</span>
                <span className="suggestion-arrow">↗</span>
              </button>
            ))}
          </section>
        )}

        <section className="messages">
          {messages.map((message, index) => (
            <div
              className={`message-row ${message.role}`}
              key={index}
            >
              <div className="message-avatar">
                {message.role === "user" ? "You" : "F"}
              </div>

              <div className="message-content">
                <span className="message-label">
                  {message.role === "user"
                    ? "You"
                    : "FinBase Assistant"}
                </span>

                <div className="message-bubble">
                  {message.text}
                </div>

                {message.sources?.length > 0 && (
                  <div className="sources">
                    <strong>Sources</strong>

                    {message.sources.map((source, sourceIndex) => (
                      <div className="source-item" key={sourceIndex}>
                        <span>📄</span>
                        <span>
                          {source.source} · Page {source.page}
                        </span>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          ))}

          {loading && (
            <div className="loading-message">
              <div className="message-avatar">F</div>
              <div>
                <span className="message-label">
                  FinBase Assistant
                </span>
                <p className="typing">Searching knowledge base...</p>
              </div>
            </div>
          )}
        </section>

        <form className="input-area" onSubmit={handleSubmit}>
          <input
            type="text"
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
            placeholder="Ask your banking question..."
            disabled={loading}
          />

          <button
            type="submit"
            disabled={loading || !question.trim()}
          >
            Send ↗
          </button>
        </form>

        <p className="disclaimer">
          FinBase AI provides information from its available
          knowledge base. Please verify important financial
          decisions with official customer support.
        </p>
      </main>
    </div>
  );
}

export default App;
