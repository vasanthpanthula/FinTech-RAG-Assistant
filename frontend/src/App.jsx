
import { useState, useEffect, useRef } from "react";

const API_BASE_URL = (
  import.meta.env.VITE_API_URL || "http://127.0.0.1:8000"
).replace(/\/+$/, "");

function App() {
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, loading]);

  const sendMessage = async (e) => {
    e.preventDefault();

    const userQuestion = question.trim();

    if (!userQuestion || loading) return;

    setMessages((prev) => [
      ...prev,
      {
        role: "user",
        content: userQuestion,
      },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const response = await fetch(`${API_BASE_URL}/chat`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          question: userQuestion,
        }),
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(
          errorData.detail || `Server error: ${response.status}`
        );
      }

      const data = await response.json();

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: data.answer || "No answer received.",
          sources: data.sources || [],
        },
      ]);
    } catch (error) {
      console.error("Chat error:", error);

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content:
            "Sorry, I couldn't connect to the server. Please try again.",
          sources: [],
          error: error.message,
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const clearChat = () => {
    if (!loading) {
      setMessages([]);
    }
  };

  const styles = {
    app: {
      minHeight: "100vh",
      background: "#f4f7fb",
      fontFamily: "Arial, sans-serif",
      display: "flex",
      flexDirection: "column",
    },
    header: {
      background: "#142b4a",
      color: "white",
      padding: "20px",
      display: "flex",
      justifyContent: "space-between",
      alignItems: "center",
      flexWrap: "wrap",
      gap: "12px",
    },
    title: {
      margin: 0,
      fontSize: "22px",
    },
    subtitle: {
      margin: "6px 0 0",
      color: "#cbd5e1",
      fontSize: "13px",
    },
    clearButton: {
      background: "transparent",
      border: "1px solid #94a3b8",
      color: "white",
      padding: "9px 15px",
      borderRadius: "7px",
      cursor: "pointer",
    },
    main: {
      width: "100%",
      maxWidth: "900px",
      margin: "25px auto",
      padding: "0 16px",
      boxSizing: "border-box",
      flex: 1,
      display: "flex",
      flexDirection: "column",
    },
    chatBox: {
      background: "white",
      borderRadius: "12px",
      padding: "22px",
      minHeight: "420px",
      boxShadow: "0 3px 15px rgba(0,0,0,0.06)",
      flex: 1,
    },
    welcome: {
      textAlign: "center",
      padding: "65px 15px",
      color: "#475569",
    },
    message: {
      marginBottom: "22px",
      display: "flex",
      flexDirection: "column",
    },
    userLabel: {
      color: "#2563eb",
      fontWeight: "bold",
      marginBottom: "7px",
    },
    assistantLabel: {
      color: "#0f766e",
      fontWeight: "bold",
      marginBottom: "7px",
    },
    bubble: {
      padding: "14px 16px",
      borderRadius: "10px",
      background: "#f1f5f9",
      color: "#1e293b",
      lineHeight: "1.6",
      whiteSpace: "pre-wrap",
      overflowWrap: "anywhere",
    },
    sourceBox: {
      marginTop: "12px",
      padding: "12px",
      background: "#f0fdfa",
      borderRadius: "8px",
      fontSize: "13px",
      color: "#115e59",
    },
    inputArea: {
      display: "flex",
      gap: "10px",
      marginTop: "18px",
    },
    input: {
      flex: 1,
      minWidth: 0,
      padding: "15px",
      border: "1px solid #cbd5e1",
      borderRadius: "9px",
      fontSize: "15px",
      outline: "none",
    },
    sendButton: {
      background: "#2563eb",
      color: "white",
      border: "none",
      padding: "0 24px",
      borderRadius: "9px",
      fontSize: "15px",
      cursor: "pointer",
    },
    footer: {
      textAlign: "center",
      padding: "18px",
      color: "#64748b",
      fontSize: "13px",
    },
  };

  return (
    <div style={styles.app}>
      <header style={styles.header}>
        <div>
          <h1 style={styles.title}>FinTech RAG Assistant</h1>
          <p style={styles.subtitle}>
            AI-powered FinBase Customer Support
          </p>
        </div>

        <button
          style={styles.clearButton}
          onClick={clearChat}
          disabled={loading}
        >
          Clear Chat
        </button>
      </header>

      <main style={styles.main}>
        <div style={styles.chatBox}>
          {messages.length === 0 ? (
            <div style={styles.welcome}>
              <h2>Welcome to FinTech RAG Assistant!</h2>
              <p>
                Ask questions about Fixed Deposits, UPI,
                Credit Cards, Savings Accounts, Loans and KYC.
              </p>
              <p>How can I help you today?</p>
            </div>
          ) : (
            messages.map((message, index) => (
              <div key={index} style={styles.message}>
                <span
                  style={
                    message.role === "user"
                      ? styles.userLabel
                      : styles.assistantLabel
                  }
                >
                  {message.role === "user"
                    ? "You"
                    : "FinBase Assistant"}
                </span>

                <div style={styles.bubble}>
                  {message.content}
                </div>

                {message.error && (
                  <small style={{ color: "#dc2626", marginTop: "6px" }}>
                    {message.error}
                  </small>
                )}

                {message.role === "assistant" &&
                  message.sources?.length > 0 && (
                    <div style={styles.sourceBox}>
                      <strong>Sources:</strong>
                      <ul>
                        {message.sources.map((source, i) => (
                          <li key={i}>
                            {source.file || source.source}
                            {" — Page "}
                            {source.page}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
              </div>
            ))
          )}

          {loading && (
            <p style={{ color: "#64748b" }}>
              FinBase Assistant is thinking...
            </p>
          )}

          <div ref={messagesEndRef} />
        </div>

        <form onSubmit={sendMessage} style={styles.inputArea}>
          <input
            style={styles.input}
            type="text"
            placeholder="Ask your FinTech question..."
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            disabled={loading}
          />

          <button
            type="submit"
            style={{
              ...styles.sendButton,
              opacity: loading || !question.trim() ? 0.6 : 1,
            }}
            disabled={loading || !question.trim()}
          >
            {loading ? "Sending..." : "Send"}
          </button>
        </form>
      </main>

      <footer style={styles.footer}>
        AI-powered Customer Support Assistant | Powered by RAG
      </footer>
    </div>
  );
}

export default App;
