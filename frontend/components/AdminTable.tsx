import type { Profile } from "../lib/api";

type AdminTableProps = {
  profiles: Profile[];
  onEdit: (profile: Profile) => void;
  onDelete: (profile: Profile) => void;
};

export default function AdminTable({ profiles, onEdit, onDelete }: AdminTableProps) {
  return (
    <div className="overflow-x-auto rounded-2xl border border-slate-200 bg-white shadow-sm dark:border-slate-800 dark:bg-slate-900">
      <table className="w-full text-left text-sm">
        <thead className="bg-slate-100 text-slate-600 dark:bg-slate-800 dark:text-slate-300">
          <tr>
            <th className="px-4 py-3">Name</th>
            <th className="px-4 py-3">Tags</th>
            <th className="px-4 py-3">Past Clients</th>
            <th className="px-4 py-3 text-right">Actions</th>
          </tr>
        </thead>
        <tbody>
          {profiles.map((profile) => (
            <tr key={profile.id} className="border-t border-slate-200 transition hover:bg-slate-50 dark:border-slate-800 dark:hover:bg-slate-800/50">
              <td className="px-4 py-3 font-medium">{profile.name}</td>
              <td className="px-4 py-3">{profile.tags.join(", ")}</td>
              <td className="px-4 py-3">{profile.past_clients.join(", ")}</td>
              <td className="px-4 py-3 text-right">
                <button className="mr-2 text-blue-600 hover:underline" onClick={() => onEdit(profile)}>
                  Edit
                </button>
                <button className="text-red-600 hover:underline" onClick={() => onDelete(profile)}>
                  Delete
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
