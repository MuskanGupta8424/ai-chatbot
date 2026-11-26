
import { useState } from "react";

const modes = [
  {
    id: "funny",
    name: "Funny Mode",
    emoji: "😂",
    description: "Jokes and humor",
  },
  {
    id: "sad",
    name: "Sad Mode",
    emoji: "😢",
    description: "Emotional responses",
  },
  {
    id: "normal",
    name: "Normal Mode",
    emoji: "🙂",
    description: "Simple and helpful",
  },
  {
    id: "agent",
    name: "Agent Mode",
    emoji: "🤖",
    description: "Task-oriented assistant",
  },
];

function App() {
  const [mode, setMode] = useState("funny");
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [chatEnded, setChatEnded] = useState(false);

  // Change chatbot mode
  const handleModeChange = (newMode) => {
    setMode(newMode);
    setMessages([]);
    setChatEnded(false);
    setInput("");
  };

  // Send message to backend
  const handleSubmit = async (e) => {
    e.preventDefault();

    const prompt = input.trim();

    if (!prompt || loading || chatEnded) return;

    if (prompt.toLowerCase() === "exit") {
      setChatEnded(true);
      setInput("");
      return;
    }

    const updatedMessages = [
      ...messages,
      { role: "user", content: prompt },
    ];

    setMessages(updatedMessages);
    setInput("");
    setLoading(true);

    try {
      const response = await fetch("http://localhost:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          mode,
          messages: updatedMessages,
        }),
      });

      if (!response.ok) {
        throw new Error("Failed to get response from server");
      }

      const data = await response.json();

      if (data.error) {
        throw new Error(data.error);
      }

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: data.reply,
        },
      ]);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: `Error: ${error.message}. Check whether your backend and Ollama are running.`,
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const currentMode = modes.find((item) => item.id === mode);

  return (
    <div className="min-h-screen bg-slate-950 text-white flex justify-center p-4 sm:p-8">

      <div className="w-full max-w-4xl flex flex-col">

        {/* Header */}
        <header className="text-center mb-8">
          <h1 className="text-3xl sm:text-4xl font-bold">
            🤖 AI Chatbot
          </h1>

          <p className="text-slate-400 mt-2">
            Choose your AI personality and start chatting
          </p>
        </header>

        {/* Mode Selection */}
        <section className="mb-6">
          <h2 className="text-lg font-semibold mb-3">
            Select Chatbot Mode
          </h2>

          <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">

            {modes.map((item) => (
              <button
                key={item.id}
                onClick={() => handleModeChange(item.id)}
                disabled={loading}
                className={`rounded-xl border p-4 text-left transition
                  ${
                    mode === item.id
                      ? "border-indigo-400 bg-indigo-500/20"
                      : "border-slate-700 bg-slate-900 hover:bg-slate-800"
                  }
                  disabled:opacity-50`}
              >
                <span className="text-2xl">
                  {item.emoji}
                </span>

                <h3 className="font-semibold mt-2">
                  {item.name}
                </h3>

                <p className="text-xs text-slate-400 mt-1">
                  {item.description}
                </p>
              </button>
            ))}

          </div>
        </section>

        {/* Current Mode */}
        <div className="rounded-lg bg-indigo-500/10 border border-indigo-500/30 p-3 mb-4">
          Current Mode: {currentMode.emoji} {currentMode.name}
        </div>

        {/* Chat Window */}
        <div className="flex-1 min-h-[350px] max-h-[500px] overflow-y-auto rounded-xl border border-slate-700 bg-slate-900 p-4 space-y-4">

          {messages.length === 0 && (
            <div className="h-full min-h-[300px] flex flex-col items-center justify-center text-center">
              <span className="text-5xl">
                {currentMode.emoji}
              </span>

              <h3 className="text-xl font-semibold mt-4">
                Welcome to {currentMode.name}
              </h3>

              <p className="text-slate-400 mt-2">
                Start a conversation with your AI assistant.
              </p>
            </div>
          )}

          {messages.map((message, index) => (
            <div
              key={index}
              className={`flex ${
                message.role === "user"
                  ? "justify-end"
                  : "justify-start"
              }`}
            >
              <div
                className={`max-w-[85%] rounded-2xl px-4 py-3 whitespace-pre-wrap ${
                  message.role === "user"
                    ? "bg-indigo-600"
                    : "bg-slate-800 border border-slate-700"
                }`}
              >
                <p className="text-xs mb-1 opacity-60">
                  {message.role === "user" ? "You" : "AI Assistant"}
                </p>

                {message.content}
              </div>
            </div>
          ))}

          {loading && (
            <div className="text-slate-400 animate-pulse">
              AI is thinking...
            </div>
          )}

          {chatEnded && (
            <p className="text-center text-slate-400">
              Goodbye! Chatbot stopped.
            </p>
          )}

        </div>

        {/* Chat Input */}
        <form onSubmit={handleSubmit} className="flex gap-3 mt-4">

          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder={
              chatEnded
                ? "Chat has ended"
                : "Type your message..."
            }
            disabled={loading || chatEnded}
            className="flex-1 min-w-0 rounded-xl bg-slate-900 border border-slate-700 px-4 py-3 outline-none focus:border-indigo-500 disabled:opacity-50"
          />

          <button
            type="submit"
            disabled={loading || chatEnded || !input.trim()}
            className="rounded-xl bg-indigo-600 hover:bg-indigo-500 px-5 py-3 font-semibold disabled:opacity-40"
          >
            Send
          </button>

        </form>

        <p className="text-xs text-slate-500 text-center mt-3">
          Type "exit" to stop the conversation.
        </p>

      </div>
    </div>
  );
}

export default App;
