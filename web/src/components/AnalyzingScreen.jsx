export default function AnalyzingScreen({ url, progress }) {
  return (
    <div className="mx-auto max-w-xl text-center">
      <div className="mx-auto mb-6 flex h-16 w-16 items-center justify-center rounded-full bg-violet-100 text-2xl">
        ✨
      </div>
      <h2 className="text-2xl font-semibold text-slate-900">Analizando la prenda...</h2>
      <p className="mt-2 text-slate-500">
        Comparando en Falabella, Ripley y Oechsle para encontrar las mejores
        alternativas para ti.
      </p>

      <div className="mt-6 rounded-xl border border-slate-200 bg-white px-4 py-3 text-left text-sm text-slate-500 shadow-sm">
        {url}
      </div>

      <div className="mt-4 h-2 w-full overflow-hidden rounded-full bg-slate-100">
        <div
          className="h-full rounded-full bg-violet-600 transition-all duration-500"
          style={{ width: `${Math.min(progress, 100)}%` }}
        />
      </div>
      <p className="mt-2 text-sm text-slate-400">{Math.min(progress, 100)}%</p>
    </div>
  );
}
