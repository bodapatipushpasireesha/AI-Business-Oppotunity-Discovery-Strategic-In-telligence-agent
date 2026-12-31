
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ResponsiveContainer,
} from "recharts";

function OpportunityChart({ opportunities = [] }) {

  const chartData = Array.isArray(opportunities)
    ? opportunities
        .filter(
          (item) =>
            item &&
            typeof item.title === "string" &&
            Number.isFinite(Number(item.opportunity_score))
        )
        .map((item) => ({
          title: item.title,
          score: Number(item.opportunity_score),
        }))
    : [];

  return (
    <div className="bg-white rounded-2xl shadow-lg p-6">

      <h2 className="text-xl font-bold mb-6">
        AI Opportunity Scores
      </h2>

      {chartData.length > 0 ? (

        <div className="h-80">

          <ResponsiveContainer width="100%" height="100%">

            <BarChart
              data={chartData}
              margin={{
                top: 10,
                right: 20,
                left: 0,
                bottom: 45,
              }}
            >

              <CartesianGrid strokeDasharray="4 4" />

              <XAxis
                dataKey="title"
                interval={0}
                angle={-20}
                textAnchor="end"
                height={75}
                tick={{ fontSize: 11 }}
                tickFormatter={(value) =>
                  value.length > 18
                    ? `${value.substring(0, 18)}...`
                    : value
                }
              />

              <YAxis
                domain={[0, 100]}
                tick={{ fontSize: 12 }}
              />

              <Tooltip
                labelFormatter={(label) => label}
                formatter={(value) => [
                  `${value}/100`,
                  "Opportunity Score",
                ]}
              />

              <Bar
                dataKey="score"
                fill="#2563EB"
                radius={[6, 6, 0, 0]}
              />

            </BarChart>

          </ResponsiveContainer>

        </div>

      ) : (

        <div className="h-80 flex items-center justify-center text-gray-500">
          No opportunity score data available.
        </div>

      )}

    </div>
  );
}

export default OpportunityChart;
