import TryOnButton from "./TryOnButton";

function formatPrice(price) {
  return price == null ? "—" : `S/ ${price.toFixed(0)}`;
}

function AlternativeCard({ alt, isBest }) {
  return (
    <div
      className={`flex flex-col gap-4 rounded-xl border p-4 shadow-sm sm:flex-row sm:items-center ${
        isBest ? "border-violet-300 bg-violet-50" : "border-slate-200 bg-white"
      }`}
    >
      <img
        src={alt.image || undefined}
        alt={alt.title}
        className="h-28 w-28 flex-shrink-0 self-center rounded-lg bg-slate-100 object-cover"
        onError={(event) => {
          event.currentTarget.style.visibility = "hidden";
        }}
      />

      <div className="flex-1 text-left">
        {isBest && (
          <span className="mb-1 inline-block rounded-full bg-violet-600 px-2 py-0.5 text-xs font-medium text-white">
            MEJOR OPCIÓN
          </span>
        )}
        <h3 className="font-medium text-slate-900">{alt.title}</h3>
        <p className="text-sm text-slate-500">{alt.retailer}</p>
        <div className="mt-1 flex items-center gap-3">
          <span className="text-lg font-semibold text-slate-900">
            {formatPrice(alt.price)}
          </span>
          <span className="rounded-full bg-slate-100 px-2 py-0.5 text-xs text-slate-500">
            {Math.round(alt.similarity * 100)}% similitud
          </span>
        </div>
      </div>

      <div className="flex w-full flex-col gap-2 sm:w-48">
        {isBest && <TryOnButton />}
        <a
          href={alt.url}
          target="_blank"
          rel="noreferrer"
          className="rounded-lg border border-slate-200 px-4 py-2 text-center text-sm font-medium text-slate-700 hover:bg-slate-50"
        >
          Ver producto ↗
        </a>
      </div>
    </div>
  );
}

export default function ResultsScreen({ job, onReset }) {
  const { status, source, alternatives, savings } = job;

  if (status === "not_fashion") {
    return (
      <Message
        title="Este producto no es de moda o ropa"
        body="Shopper compara prendas de vestir -- este link está fuera de su alcance por ahora."
        onReset={onReset}
      />
    );
  }

  if (status === "no_matches") {
    return (
      <Message
        title="No encontramos alternativas similares"
        body="No hay suficiente confianza en las coincidencias encontradas en otras tiendas."
        onReset={onReset}
      />
    );
  }

  if (status === "error") {
    return (
      <Message
        title="Algo salió mal"
        body={job.error_message || "No se pudo procesar el producto. Intenta nuevamente."}
        onReset={onReset}
      />
    );
  }

  const bestPrice = Math.min(...alternatives.map((a) => a.price ?? Infinity));

  return (
    <div className="mx-auto max-w-3xl">
      <button
        type="button"
        onClick={onReset}
        className="mb-4 text-sm text-slate-500 hover:text-slate-700"
      >
        ← Nueva búsqueda
      </button>

      <h2 className="text-2xl font-semibold text-slate-900">
        Encontramos alternativas <span className="text-violet-600 italic">similares</span>
      </h2>
      <p className="mt-1 text-slate-500">
        Producto original: {source.title} · {source.retailer} · {formatPrice(source.price)}
      </p>

      {savings != null && (
        <p className="mt-3 rounded-lg bg-emerald-50 px-4 py-2 text-sm font-medium text-emerald-700">
          Ahorro potencial: {formatPrice(savings)}
        </p>
      )}

      <div className="mt-6 flex flex-col gap-4">
        {alternatives.map((alt) => (
          <AlternativeCard
            key={`${alt.retailer}-${alt.id}`}
            alt={alt}
            isBest={alt.price === bestPrice}
          />
        ))}
      </div>
    </div>
  );
}

function Message({ title, body, onReset }) {
  return (
    <div className="mx-auto max-w-md text-center">
      <h2 className="text-xl font-semibold text-slate-900">{title}</h2>
      <p className="mt-2 text-slate-500">{body}</p>
      <button
        type="button"
        onClick={onReset}
        className="mt-6 rounded-xl bg-slate-900 px-6 py-3 font-medium text-white hover:bg-slate-700"
      >
        Buscar de nuevo
      </button>
    </div>
  );
}
