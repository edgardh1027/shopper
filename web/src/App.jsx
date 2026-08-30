import { useEffect, useRef, useState } from "react";
import { createJob, getJob } from "./api/client";
import SearchBar from "./components/SearchBar";
import AnalyzingScreen from "./components/AnalyzingScreen";
import ResultsScreen from "./components/ResultsScreen";

const TERMINAL_STATUSES = ["done", "not_fashion", "no_matches", "error"];

export default function App() {
  const [screen, setScreen] = useState("idle"); // idle | analyzing | results
  const [url, setUrl] = useState("");
  const [job, setJob] = useState(null);
  const [submitError, setSubmitError] = useState(null);
  const pollRef = useRef(null);

  useEffect(() => {
    return () => clearInterval(pollRef.current);
  }, []);

  async function handleSearch(submittedUrl) {
    setSubmitError(null);
    setUrl(submittedUrl);
    try {
      const { job_id } = await createJob(submittedUrl);
      setJob({ status: "pending", progress: 0 });
      setScreen("analyzing");

      pollRef.current = setInterval(async () => {
        try {
          const status = await getJob(job_id);
          setJob(status);
          if (TERMINAL_STATUSES.includes(status.status)) {
            clearInterval(pollRef.current);
            setScreen("results");
          }
        } catch (error) {
          clearInterval(pollRef.current);
          setJob({ status: "error", error_message: error.message });
          setScreen("results");
        }
      }, 1000);
    } catch (error) {
      setSubmitError(error.message);
    }
  }

  function handleReset() {
    clearInterval(pollRef.current);
    setJob(null);
    setSubmitError(null);
    setScreen("idle");
  }

  return (
    <div className="min-h-screen bg-slate-50 px-4 py-16">
      <div className="mx-auto mb-12 max-w-3xl text-center text-xl font-semibold text-violet-600">
        Shopper
      </div>

      {screen === "idle" && (
        <>
          <SearchBar onSubmit={handleSearch} disabled={false} />
          {submitError && (
            <p className="mx-auto mt-4 max-w-2xl text-center text-sm text-red-500">
              {submitError}
            </p>
          )}
        </>
      )}

      {screen === "analyzing" && (
        <AnalyzingScreen url={url} progress={job?.progress ?? 0} />
      )}

      {screen === "results" && job && (
        <ResultsScreen job={job} onReset={handleReset} />
      )}
    </div>
  );
}
