import { useState } from "react";

export default function SearchBar({ onSubmit, disabled }) {
  const [url, setUrl] = useState("");

  function handleSubmit(event) {
    event.preventDefault();
    if (url.trim()) {
      onSubmit(url.trim());
    }
  }

  return (
    <div className="mx-auto max-w-2xl text-center">
      <h1 className="text-4xl font-semibold text-slate-900 sm:text-5xl">
        Encuentra la prenda <span className="text-violet-600 italic">ideal</span>
      </h1>
      <p className="mt-3 text-slate-500">
        Buscamos en varias tiendas para darte la mejor opción.
      </p>

      <form onSubmit={handleSubmit} className="mt-8 flex flex-col gap-3 sm:flex-row">
        <input
          type="url"
          required
          value={url}
          onChange={(event) => setUrl(event.target.value)}
          disabled={disabled}
          placeholder="Pega aquí el link de un producto de Falabella, Ripley u Oechsle"
          className="flex-1 rounded-xl border border-slate-200 px-4 py-3 text-slate-800 shadow-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100 disabled:opacity-50"
        />
        <button
          type="submit"
          disabled={disabled}
          className="rounded-xl bg-slate-900 px-6 py-3 font-medium text-white transition hover:bg-slate-700 disabled:opacity-50"
        >
          Buscar
        </button>
      </form>

      <p className="mt-4 text-sm text-slate-400">
        Tiendas disponibles: Falabella, Ripley, Oechsle
      </p>
    </div>
  );
}
