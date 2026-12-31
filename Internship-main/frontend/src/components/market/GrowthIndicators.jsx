
function ProgressBar({ label, value }) {

  const safeValue = Math.min(
    100,
    Math.max(0, Number(value) || 0)
  );

  return (
    <div className="mb-5">

      <div className="flex justify-between mb-2">

        <span>{label}</span>

        <span>{safeValue}%</span>

      </div>

      <div className="w-full h-3 bg-gray-200 rounded-full">

        <div
          className="h-3 bg-blue-600 rounded-full"
          style={{ width: `${safeValue}%` }}
        />

      </div>

    </div>
  );
}


function GrowthIndicators({ data = {} }) {

  const indicators = data;

  const hasIndicators =
    indicators.market_growth !== undefined ||
    indicators.investor_interest !== undefined ||
    indicators.innovation_score !== undefined ||
    indicators.competition !== undefined;

  return (

    <div className="bg-white rounded-2xl shadow-lg p-6">

      <h2 className="text-xl font-bold mb-5">
        Growth Indicators
      </h2>

      {hasIndicators ? (

        <>

          <ProgressBar
            label="Market Growth"
            value={indicators.market_growth}
          />

          <ProgressBar
            label="Investor Interest"
            value={indicators.investor_interest}
          />

          <ProgressBar
            label="Innovation Score"
            value={indicators.innovation_score}
          />

          <ProgressBar
            label="Competition"
            value={indicators.competition}
          />

        </>

      ) : (

        <div className="h-[220px] flex items-center justify-center text-gray-500">
          No growth indicator data available
        </div>

      )}

    </div>

  );
}


export default GrowthIndicators;
