export default function TypingIndicator() {
  return (
    <div className="flex items-center gap-3 text-slate-500">
      <div className="flex h-9 w-9 items-center justify-center rounded-full bg-blue-600/10 text-blue-600">
        PR
      </div>
      <div className="flex items-center gap-2 rounded-2xl bg-white/90 px-4 py-2 text-sm shadow-sm dark:bg-slate-900/90">
        <span className="h-2 w-2 animate-bounce rounded-full bg-slate-400" />
        <span className="h-2 w-2 animate-bounce rounded-full bg-slate-400 [animation-delay:0.1s]" />
        <span className="h-2 w-2 animate-bounce rounded-full bg-slate-400 [animation-delay:0.2s]" />
        <span className="text-sm">Thinking...</span>
      </div>
    </div>
  );
}
