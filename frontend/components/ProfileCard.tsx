import { useState } from "react";
import type { Profile } from "../lib/api";

function hashColor(name: string) {
  let hash = 0;
  for (let i = 0; i < name.length; i += 1) {
    hash = name.charCodeAt(i) + ((hash << 5) - hash);
  }
  const hue = Math.abs(hash) % 360;
  return `hsl(${hue}, 70%, 45%)`;
}

export default function ProfileCard({ profile, highlight }: { profile: Profile; highlight?: boolean }) {
  const [expanded, setExpanded] = useState(false);
  const initials = profile.name
    .split(" ")
    .map((part) => part[0])
    .join("")
    .slice(0, 2)
    .toUpperCase();

  return (
    <div
      className={`rounded-2xl border border-slate-200 bg-white p-5 shadow-sm transition hover:-translate-y-0.5 hover:shadow-lg dark:border-slate-800 dark:bg-slate-900 ${
        highlight ? "ring-2 ring-blue-500/40" : ""
      }`}
    >
      <div className="flex items-center gap-3">
        <div
          className="flex h-12 w-12 items-center justify-center rounded-full text-white"
          style={{ backgroundColor: hashColor(profile.name) }}
        >
          {initials}
        </div>
        <div>
          <div className="flex items-center gap-2">
            <h3 className="text-base font-semibold">{profile.name}</h3>
            {highlight && (
              <span className="rounded-full bg-yellow-400/20 px-2 py-0.5 text-xs font-semibold text-yellow-700">
                ⭐ Best Match
              </span>
            )}
          </div>
          <div className="flex flex-wrap gap-1">
            {profile.tags.map((tag) => (
              <span key={tag} className="rounded-full bg-blue-50 px-2 py-0.5 text-xs text-blue-700 dark:bg-blue-500/20 dark:text-blue-200">
                {tag}
              </span>
            ))}
          </div>
        </div>
      </div>
      <button
        className="mt-3 text-left text-sm text-slate-700 dark:text-slate-200"
        onClick={() => setExpanded((prev) => !prev)}
      >
        {expanded ? profile.summary : `${profile.summary.slice(0, 120)}...`}
      </button>
      <div className="mt-3 flex flex-wrap items-center gap-2 text-xs text-slate-500">
        {profile.past_clients.slice(0, 3).map((client) => (
          <span key={client} className="rounded-full bg-slate-100 px-2 py-1 dark:bg-slate-800">
            {client}
          </span>
        ))}
      </div>
      <div className="mt-4 flex flex-wrap items-center gap-2">
        <a
          href={`mailto:${profile.email}`}
          className="rounded-full bg-slate-900 px-4 py-2 text-xs font-semibold text-white hover:bg-slate-800 dark:bg-white dark:text-slate-900"
        >
          Email
        </a>
        <a
          href={profile.profile_link}
          target="_blank"
          rel="noreferrer"
          className="rounded-full border border-blue-600 px-4 py-2 text-xs font-semibold text-blue-600 hover:bg-blue-50"
        >
          View Profile
        </a>
      </div>
    </div>
  );
}
