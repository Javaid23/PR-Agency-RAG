type ChatBubbleProps = {
  role: "user" | "assistant";
  content: string;
  timestamp?: string;
};

export default function ChatBubble({ role, content, timestamp }: ChatBubbleProps) {
  const isUser = role === "user";
  return (
    <div className={`flex items-end gap-3 ${isUser ? "justify-end" : "justify-start"}`}>
      {!isUser && (
        <div className="flex h-9 w-9 items-center justify-center rounded-full bg-blue-600/10 text-blue-600">
          PR
        </div>
      )}
      <div className={`max-w-[75%] ${isUser ? "text-right" : "text-left"}`}>
        <div
          className={`rounded-2xl px-4 py-3 text-sm shadow-sm backdrop-blur ${
            isUser
              ? "bg-sky-500 text-white"
              : "bg-white/90 text-slate-900 dark:bg-slate-900/90 dark:text-slate-100"
          }`}
        >
          {content}
        </div>
        {timestamp && (
          <div className="mt-1 text-xs text-slate-400">
            {timestamp}
          </div>
        )}
      </div>
      {isUser && (
        <div className="flex h-9 w-9 items-center justify-center rounded-full bg-slate-200 text-slate-600 dark:bg-slate-800 dark:text-slate-300">
          You
        </div>
      )}
    </div>
  );
}
