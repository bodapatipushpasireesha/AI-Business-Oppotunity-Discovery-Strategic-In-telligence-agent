
function Recommendations({ opportunity }) {

  const recommendations = [
    {
      label: "Problem",
      value: opportunity?.problem,
    },
    {
      label: "Market Gap",
      value: opportunity?.market_gap,
    },
    {
      label: "Solution",
      value: opportunity?.solution,
    },
    {
      label: "Target Customers",
      value: opportunity?.target_customers,
    },
    {
      label: "Business Model",
      value: opportunity?.business_model,
    },
    {
      label: "Competitive Advantage",
      value: opportunity?.competitive_advantage,
    },
    {
      label: "Why Now?",
      value: opportunity?.why_now,
    },
  ].filter((item) => item.value);

  return (
    <div className="bg-white rounded-2xl shadow-lg p-6">

      <h2 className="text-xl font-bold mb-6">
        AI Business Recommendations
      </h2>

      {opportunity?.title && (
        <div className="mb-5 p-4 bg-blue-50 rounded-xl">
          <h3 className="text-lg font-bold text-blue-700">
            {opportunity.title}
          </h3>

          {opportunity.description && (
            <p className="text-gray-600 mt-2">
              {opportunity.description}
            </p>
          )}

          {opportunity.opportunity_score !== undefined && (
            <p className="font-semibold text-blue-700 mt-3">
              Opportunity Score: {opportunity.opportunity_score}/100
            </p>
          )}
        </div>
      )}

      <div className="space-y-4">

        {recommendations.length > 0 ? (

          recommendations.map((item, index) => (

            <div
              key={index}
              className="p-4 bg-gray-100 rounded-xl"
            >

              <h3 className="font-semibold text-gray-800 mb-2">
                {item.label}
              </h3>

              <p className="text-gray-600 leading-relaxed">
                {item.value}
              </p>

            </div>

          ))

        ) : (

          <p className="text-gray-500">
            No recommendations available.
          </p>

        )}

      </div>

    </div>
  );
}

export default Recommendations;
