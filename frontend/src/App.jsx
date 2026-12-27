
import { useState, useRef, useEffect } from "react";
import "./App.css";

function App() {
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      content:
        "Hello! Welcome to FinTech Support Assistant. I can help you with fixed deposits, UPI payments, credit cards, savings accounts, personal loans, and KYC. What would you like to know?",
      sources: [],
    },
  ]);

  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  const sendMessage = async (e) => {
    e.preventDefault();

    const userQuestion = question.trim();
    if (!userQuestion || loading) return;

    setMessages((prev) => [
      ...prev,
      { role: "user", content: userQuestion },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ question: userQuestion }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Something went wrong.");
      }

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: data.answer,
          sources: data.sources || [],
        },
      ]);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content:
            "Unable to connect to the server. Please make sure the backend is running and try again. Error: " +
            error.message,
          sources: [],
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const clearChat = () => {
    setMessages([
      {
        role: "assistant",
        content:
          "Hello! Welcome to FinTech Support Assistant. How can I help you today?",
        sources: [],
      },
    ]);
  };

  return (
    <div className="app">
      <header className="header">
        <div className="brand">
          <div className="brand-icon">F</div>
          <div>
            <h1>FinTech Assistant</h1>
            <p>AI-powered customer support</p>
          </div>
        </div>
        <button className="clear-button" onClick={clearChat}>
          Clear Chat
        </button>
      </header>

      <main className="main">
        <section className="welcome">
          <span className="welcome-label">FINBASE CUSTOMER SUPPORT</span>
          <h2>Your Banking Questions, Answered.</h2>
          <p>
            Ask questions about banking and financial services. Get
            answers grounded in our knowledge documents.
          </p>
        </section>

        <section className="chat-container">
          <div className="chat-heading">
            <div>
              <h3>Chat Assistant</h3>
              <span className="online">
                <span className="online-dot"></span> Assistant available
              </span>
            </div>
          </div>

          <div className="messages">
            {messages.map((message, index) => (
              <div
                className={`message-row ${message.role}`}
                key={index}
              >
                {message.role === "assistant" && (
                  <div className="avatar">F</div>
                )}

                <div className="message-content">
                  <div className="message-bubble">
                    {message.content}
                  </div>

                  {message.sources?.length > 0 && (
                    <div className="sources">
                      <strong>Sources</strong>
                      {message.sources.map((source, sourceIndex) => (
                        <div className="source-item" key={sourceIndex}>
                          <span>📄 {source.file || source.source || "Document"}</span>
                          <span>
                            Page {source.page ?? "N/A"}
                          </span>
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              </div>
            ))}

            {loading && (
              <div className="message-row assistant">
                <div className="avatar">F</div>
                <div className="message-bubble typing">
                  Searching documents and preparing your answer...
                </div>
              </div>
            )}

            <div ref={messagesEndRef} />
          </div>

          <form className="input-area" onSubmit={sendMessage}>
            <input
              type="text"
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              placeholder="Ask your banking question..."
              disabled={loading}
            />
            <button
              type="submit"
              disabled={!question.trim() || loading}
            >
              {loading ? "..." : "Send"}
            </button>
          </form>

          <p className="disclaimer">
            AI-generated responses are based on available knowledge
            documents. Please verify important financial decisions
            with your bank.
          </p>
        </section>
      </main>

      <footer>
        FinTech RAG Assistant © 2026 | Powered by Retrieval-Augmented
        Generation
      </footer>
    </div>
  );
}

export default App;