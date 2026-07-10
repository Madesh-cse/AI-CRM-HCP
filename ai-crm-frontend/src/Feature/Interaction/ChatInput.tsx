import { SendHorizontal } from "lucide-react";
import { useState } from "react";

interface Props {
  onSend: (message: string) => void;
  loading: boolean;
}

function ChatInput({
  onSend,
  loading,
}: Props) {
  const [message, setMessage] = useState("");

  const handleSend = () => {
    if (!message.trim()) return;

    onSend(message);

    setMessage("");
  };

  return (
    <div className="border-t border-slate-200 p-4">
      <div className="flex gap-3">
        <input
          value={message}
          onChange={(e) =>
            setMessage(e.target.value)
          }
          onKeyDown={(e) => {
            if (e.key === "Enter") {
              handleSend();
            }
          }}
          placeholder="Describe today's interaction..."
          className="flex-1 rounded-lg border border-slate-300 px-4 py-3 outline-none focus:border-blue-500"
        />

        <button
          onClick={handleSend}
          disabled={loading}
          className="rounded-lg bg-blue-600 px-5 text-white hover:bg-blue-700 disabled:bg-slate-400"
        >
          <SendHorizontal size={18} />
        </button>
      </div>
    </div>
  );
}

export default ChatInput;