
import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
} from "recharts";

function FundingChart({ data = {} }) {

  const chartData = Array.isArray(data)
    ? data
    : Object.entries(data || {}).map(([industry, funding]) => ({
        industry,
        funding: Number(funding) || 0,
      }));

  const formatFunding = (value) => {
    if (value >= 1000000000) {
      return `$${(value / 1000000000).toFixed(1)}B`;
    }

    if (value >= 1000000) {
      return `$${(value / 1000000).toFixed(1)}M`;
    }

    return `$${Number(value).toLocaleString()}`;
  };

  return (
    <div className="bg-white rounded-2xl shadow-lg p-6">

      <h2 className="text-xl font-bold mb-5">
        Funding Distribution
      </h2>

      {chartData.length > 0 ? (

        <ResponsiveContainer width="100%" height={300}>

          <BarChart
            data={chartData}
            margin={{
              top: 10,
              right: 10,
              left: 10,
              bottom: 10,
            }}
          >

            <CartesianGrid
              strokeDasharray="3 3"
              vertical={false}
            />

            <XAxis
              dataKey="industry"
              tick={{ fontSize: 12 }}
            />

            <YAxis
              tickFormatter={formatFunding}
              tick={{ fontSize: 12 }}
            />

            <Tooltip
              formatter={(value) => [
                formatFunding(value),
                "Funding",
              ]}
            />

            <Bar
              dataKey="funding"
              fill="#2563eb"
              radius={[6, 6, 0, 0]}
            />

          </BarChart>

        </ResponsiveContainer>

      ) : (

        <div className="h-[300px] flex items-center justify-center text-gray-500">
          No funding distribution data available
        </div>

      )}

    </div>
  );
}

export default FundingChart;
