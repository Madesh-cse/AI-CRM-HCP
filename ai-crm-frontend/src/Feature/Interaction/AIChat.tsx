import { useRef, useEffect } from "react";
import { useDispatch, useSelector } from "react-redux";
import { Bot, Loader2 } from "lucide-react";

import type { RootState } from "../../redux/store";
import { sendMessage } from "../../services/aiService";

import ChatInput from "./ChatInput";
import ChatMessage from "./ChatMessage";

import {
  addChatMessage,
  fillInteractionForm,
  setDetectedIntent,
  setAISummary,
  setRecommendation,
  setLoading,
  setError,
  setInteractionId,
} from "../../redux/InteractionSlice";

function AIChat() {
  const dispatch = useDispatch();

  const { chatMessages, loading, error } = useSelector(
    (state: RootState) => state.interaction,
  );

  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [chatMessages, loading]);

  const handleSend = async (message: string) => {
    if (!message.trim()) return;

    dispatch(
      addChatMessage({
        id: crypto.randomUUID(),
        role: "user",
        message,
      }),
    );

    dispatch(setLoading(true));
    dispatch(setError(""));

    try {
      const result = await sendMessage(message);

      console.log("========== AI RESPONSE ==========");
      console.log(result);

      console.log("Intent:", result.intent);
      console.log("Extracted:", result.extracted_data);

      console.log("Tool Result:", result.tool_result);
      console.log("Interaction ID:", result.tool_result?.interaction_id);
      console.log("Summary:", result.tool_result?.summary);
      console.log("Recommendation:", result.tool_result?.recommendation);

      dispatch(
        addChatMessage({
          id: crypto.randomUUID(),
          role: "assistant",
          message: result.response,
        }),
      );

      dispatch(fillInteractionForm(result.extracted_data));

      dispatch(setDetectedIntent(result.intent));

      if (result.tool_result?.interaction_id) {
        dispatch(setInteractionId(result.tool_result.interaction_id));
        console.log(
          "Dispatched Interaction ID:",
          result.tool_result.interaction_id,
        );
      }

      if (result.tool_result?.summary) {
        dispatch(setAISummary(result.tool_result.summary));
      }

      if (result.tool_result?.recommendation) {
        dispatch(setRecommendation(result.tool_result.recommendation));
      }
    } catch (error) {
      console.error(error);

      dispatch(setError("Unable to contact AI Assistant."));
    } finally {
      dispatch(setLoading(false));
    }
  };

  return (
    <div className="flex h-full flex-col rounded-2xl border border-slate-200 bg-white shadow-sm">
      {/* Header */}

      <div className="flex items-center gap-3 border-b border-slate-200 p-5">
        <div className="rounded-full bg-blue-100 p-2">
          <Bot size={24} className="text-blue-600" />
        </div>

        <div>
          <h2 className="font-semibold text-slate-800">AI Assistant</h2>

          <p className="text-sm text-slate-500">
            Describe your interaction naturally.
          </p>
        </div>
      </div>

      {/* Chat */}

      <div className="flex-1 space-y-4 overflow-y-auto p-5">
        {chatMessages.length === 0 && (
          <div className="rounded-xl bg-slate-100 p-4 text-sm text-slate-700 max-w-sm">
            👋 Hello!
            <br />
            Tell me about today's interaction with your HCP.
          </div>
        )}

        {chatMessages.map((chat) => (
          <ChatMessage key={chat.id} role={chat.role} message={chat.message} />
        ))}

        {loading && (
          <div className="flex max-w-sm items-center gap-2 rounded-xl bg-slate-100 p-4 text-sm text-slate-700">
            <Loader2 size={16} className="animate-spin" />
            Thinking...
          </div>
        )}

        <div ref={bottomRef} />
      </div>

      {/* Error */}

      {error && (
        <div className="mx-4 mb-2 rounded-lg bg-red-100 p-3 text-sm text-red-600">
          {error}
        </div>
      )}

      {/* Input */}

      <ChatInput onSend={handleSend} loading={loading} />
    </div>
  );
}

export default AIChat;
