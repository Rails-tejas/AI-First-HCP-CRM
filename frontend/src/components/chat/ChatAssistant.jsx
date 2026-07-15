import { useState } from "react";

export default function ChatAssistant({
  formData,
  setFormData,
}) {

  const [message, setMessage] = useState("");

  const [messages, setMessages] = useState([
    {
      role: "assistant",
      text: "Hello! I am your AI CRM Assistant."
    }
  ]);

  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {

    if (!message.trim()) return;

    const userMessage = {
      role: "user",
      text: message
    };

    setMessages(prev => [...prev, userMessage]);

    setLoading(true);

    try {

      const response = await fetch(
        "http://127.0.0.1:8000/chat",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            message: message,
            form_data: formData
          })
        }
      );

      const data = await response.json();

      setMessages(prev => [
        ...prev,
        {
          role: "assistant",
          text: data.response
        }
      ]);

      if (data.form_data) {

        setFormData(prev => ({
          ...prev,
          ...data.form_data
        }));

      }

      setMessage("");

    } catch (error) {

      console.error(error);

      setMessages(prev => [
        ...prev,
        {
          role: "assistant",
          text: "Unable to connect to AI backend."
        }
      ]);

    } finally {

      setLoading(false);

    }

  };

  return (

    <div className="bg-white rounded-xl shadow p-6 h-full flex flex-col">

      <h2 className="text-xl font-semibold mb-4">
        AI Assistant
      </h2>

      <div className="flex-1 border rounded p-4 bg-gray-50 overflow-auto space-y-3">

        {
          messages.map((msg, index) => (

            <div
              key={index}
              className={
                msg.role === "user"
                  ? "text-right"
                  : "text-left"
              }
            >

              <span
                className={
                  msg.role === "user"
                    ? "bg-blue-600 text-white px-3 py-2 rounded inline-block"
                    : "bg-gray-200 px-3 py-2 rounded inline-block"
                }
              >
                {msg.text}
              </span>

            </div>

          ))
        }

        {
          loading &&
          <p className="text-gray-500">
            AI is thinking...
          </p>
        }

      </div>

      <textarea
        rows="4"
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        className="border rounded mt-4 p-3"
        placeholder="Describe today's interaction..."
      />

      <button
        onClick={sendMessage}
        disabled={loading}
        className="mt-4 bg-green-600 text-white py-3 rounded hover:bg-green-700 disabled:bg-gray-400"
      >
        {loading ? "Thinking..." : "Send to AI"}
      </button>

    </div>

  );

}