"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import ChatBubble from "../components/ChatBubble";
import ChatInput from "../components/ChatInput";
import TypingIndicator from "../components/TypingIndicator";
import ProfileCard from "../components/ProfileCard";
import { sendChat, type ChatMessage, type Profile } from "../lib/api";

type UiMessage = ChatMessage & {
  id: string;
  timestamp: string;
};

export default function HomePage() {
  const [messages, setMessages] = useState<UiMessage[]>([]);
  const [loading, setLoading] = useState(false);
  const [profiles, setProfiles] = useState<Profile[]>([]);
  const endRef = useRef<HTMLDivElement | null>(null);

  const history = useMemo<ChatMessage[]>(
    () => messages.map(({ role, content }) => ({ role, content })),
    [messages]
  );

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading, profiles]);

  const makeTimestamp = () =>
    new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });

  const handleSend = async (message: string) => {
    const nextMessages: UiMessage[] = [
      ...messages,
      { id: crypto.randomUUID(), role: "user", content: message, timestamp: makeTimestamp() },
    ];
    setMessages(nextMessages);
    setLoading(true);
    try {
      const response = await sendChat(message, history);
      setMessages([
        ...nextMessages,
        { id: crypto.randomUUID(), role: "assistant", content: response.reply, timestamp: makeTimestamp() },
      ]);
      setProfiles(response.profiles || []);
    } catch (error) {
      setMessages([
        ...nextMessages,
        {
          id: crypto.randomUUID(),
          role: "assistant",
          content: "Something went wrong. Please try again.",
          timestamp: makeTimestamp(),
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="flex min-h-screen flex-col bg-gradient-to-b from-slate-50 via-white to-slate-100 dark:from-slate-950 dark:via-slate-950 dark:to-slate-900">
      <header className="border-b border-slate-200 bg-white/80 px-6 py-5 shadow-sm backdrop-blur dark:border-slate-800 dark:bg-slate-900/80">
        <div className="mx-auto flex max-w-6xl flex-col gap-2">
          <div className="flex items-center gap-3">
            <span className="rounded-full bg-blue-600/10 px-3 py-1 text-xs font-semibold uppercase tracking-wide text-blue-600">
              PR Matchmaker
            </span>
            <span className="text-xs text-slate-400">AI‑powered profile search</span>
          </div>
          <h1 className="text-2xl font-semibold">PR Agency Finder</h1>
          <p className="text-sm text-slate-500">
            Discover the best‑fit journalists and influencers for your campaign in seconds.
          </p>
        </div>
      </header>
      <section className="flex-1 px-6 py-6">
        <div className="mx-auto flex max-w-6xl flex-col gap-6">
          {messages.length === 0 && (
            <div className="rounded-2xl border border-dashed border-slate-300 bg-white/70 p-6 text-sm text-slate-500 shadow-sm dark:border-slate-700 dark:bg-slate-900/70">
              <p className="font-medium text-slate-700 dark:text-slate-200">Get started with a prompt like:</p>
              <div className="mt-3 flex flex-wrap gap-2">
                {[
                  "Sports journalist in Karachi",
                  "Tech influencer for SaaS launch",
                  "Fashion blogger in Lahore",
                ].map((example) => (
                  <button
                    key={example}
                    onClick={() => handleSend(example)}
                    className="rounded-full border border-slate-200 bg-white px-3 py-1 text-xs text-slate-600 hover:border-blue-500 hover:text-blue-600 dark:border-slate-700 dark:bg-slate-900"
                  >
                    {example}
                  </button>
                ))}
              </div>
            </div>
          )}
          <div className="space-y-4">
            {messages.map((msg) => (
              <ChatBubble key={msg.id} role={msg.role} content={msg.content} timestamp={msg.timestamp} />
            ))}
            {loading && <TypingIndicator />}
            <div ref={endRef} />
          </div>
          {profiles.length > 0 && (
            <div className="rounded-2xl border border-slate-200 bg-white/80 p-4 shadow-sm backdrop-blur dark:border-slate-800 dark:bg-slate-900/80">
              <div className="mb-3 flex items-center justify-between">
                <h2 className="text-sm font-semibold text-slate-600 dark:text-slate-300">Top Matches</h2>
                <span className="text-xs text-slate-400">Showing {profiles.length} profiles</span>
              </div>
              <div className="grid gap-4 md:grid-cols-2">
                {profiles.map((profile, index) => (
                  <ProfileCard key={profile.id} profile={profile} highlight={index === 0} />
                ))}
              </div>
            </div>
          )}
        </div>
      </section>
      <div className="sticky bottom-0 border-t border-slate-200 bg-white/80 px-6 py-4 backdrop-blur dark:border-slate-800 dark:bg-slate-950/80">
        <div className="mx-auto max-w-6xl">
          <ChatInput onSend={handleSend} disabled={loading} />
        </div>
      </div>
    </main>
  );
}
