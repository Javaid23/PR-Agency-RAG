"use client";

import { useEffect, useState } from "react";
import AdminTable from "../../components/AdminTable";
import { createProfile, deleteProfile, getProfiles, updateProfile, type Profile } from "../../lib/api";

const emptyForm = {
  name: "",
  email: "",
  profile_link: "",
  summary: "",
  tags: "",
  past_clients: "",
};

export default function AdminPage() {
  const [profiles, setProfiles] = useState<Profile[]>([]);
  const [loading, setLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);
  const [editing, setEditing] = useState<Profile | null>(null);
  const [form, setForm] = useState(emptyForm);

  const loadProfiles = async () => {
    setLoading(true);
    const data = await getProfiles();
    setProfiles(data);
    setLoading(false);
  };

  useEffect(() => {
    loadProfiles();
  }, []);

  const handleSubmit = async () => {
    const payload = {
      name: form.name,
      email: form.email,
      profile_link: form.profile_link,
      summary: form.summary,
      tags: form.tags.split(",").map((t) => t.trim()).filter(Boolean),
      past_clients: form.past_clients.split(",").map((t) => t.trim()).filter(Boolean),
    };

    if (editing) {
      await updateProfile(editing.id, payload);
    } else {
      await createProfile(payload);
    }

    setShowForm(false);
    setEditing(null);
    setForm(emptyForm);
    await loadProfiles();
  };

  const handleEdit = (profile: Profile) => {
    setEditing(profile);
    setForm({
      name: profile.name,
      email: profile.email,
      profile_link: profile.profile_link,
      summary: profile.summary,
      tags: profile.tags.join(", "),
      past_clients: profile.past_clients.join(", "),
    });
    setShowForm(true);
  };

  const handleDelete = async (profile: Profile) => {
    if (!confirm(`Delete ${profile.name}?`)) return;
    await deleteProfile(profile.id);
    await loadProfiles();
  };

  return (
    <main className="min-h-screen bg-gradient-to-b from-slate-50 via-white to-slate-100 px-6 py-8 dark:from-slate-950 dark:via-slate-950 dark:to-slate-900">
      <div className="mx-auto max-w-5xl space-y-6">
        <header className="flex items-center justify-between rounded-2xl border border-slate-200 bg-white/80 px-6 py-4 shadow-sm backdrop-blur dark:border-slate-800 dark:bg-slate-900/80">
          <div>
            <h1 className="text-2xl font-semibold">Admin Panel</h1>
            <p className="text-sm text-slate-500">Manage your PR agency profiles.</p>
          </div>
          <button
            onClick={() => {
              setShowForm(true);
              setEditing(null);
              setForm(emptyForm);
            }}
            className="rounded-full bg-blue-600 px-5 py-2 text-sm font-semibold text-white shadow hover:bg-blue-700"
          >
            Add Profile
          </button>
        </header>

        {loading ? (
          <p className="text-sm text-slate-500">Loading profiles...</p>
        ) : (
          <AdminTable profiles={profiles} onEdit={handleEdit} onDelete={handleDelete} />
        )}

        {showForm && (
          <div className="rounded-2xl border border-slate-200 bg-white/90 p-6 shadow-sm backdrop-blur dark:border-slate-800 dark:bg-slate-900/90">
            <h2 className="mb-4 text-lg font-semibold">{editing ? "Edit Profile" : "Add Profile"}</h2>
            <div className="grid gap-4 md:grid-cols-2">
              <input
                className="rounded-lg border border-slate-200 px-3 py-2 text-sm dark:border-slate-700 dark:bg-slate-800"
                placeholder="Name"
                value={form.name}
                onChange={(e) => setForm({ ...form, name: e.target.value })}
              />
              <input
                className="rounded-lg border border-slate-200 px-3 py-2 text-sm dark:border-slate-700 dark:bg-slate-800"
                placeholder="Email"
                value={form.email}
                onChange={(e) => setForm({ ...form, email: e.target.value })}
              />
              <input
                className="rounded-lg border border-slate-200 px-3 py-2 text-sm dark:border-slate-700 dark:bg-slate-800"
                placeholder="Profile Link"
                value={form.profile_link}
                onChange={(e) => setForm({ ...form, profile_link: e.target.value })}
              />
              <input
                className="rounded-lg border border-slate-200 px-3 py-2 text-sm dark:border-slate-700 dark:bg-slate-800"
                placeholder="Tags (comma-separated)"
                value={form.tags}
                onChange={(e) => setForm({ ...form, tags: e.target.value })}
              />
            </div>
            <textarea
              className="mt-4 w-full rounded-lg border border-slate-200 px-3 py-2 text-sm dark:border-slate-700 dark:bg-slate-800"
              placeholder="Summary"
              rows={4}
              value={form.summary}
              onChange={(e) => setForm({ ...form, summary: e.target.value })}
            />
            <input
              className="mt-4 w-full rounded-lg border border-slate-200 px-3 py-2 text-sm dark:border-slate-700 dark:bg-slate-800"
              placeholder="Past Clients (comma-separated)"
              value={form.past_clients}
              onChange={(e) => setForm({ ...form, past_clients: e.target.value })}
            />
            <div className="mt-4 flex justify-end gap-2">
              <button
                className="rounded-lg border border-slate-200 px-4 py-2 text-sm dark:border-slate-700"
                onClick={() => setShowForm(false)}
              >
                Cancel
              </button>
              <button
                className="rounded-lg bg-blue-600 px-4 py-2 text-sm font-semibold text-white"
                onClick={handleSubmit}
              >
                Save
              </button>
            </div>
          </div>
        )}
      </div>
    </main>
  );
}
