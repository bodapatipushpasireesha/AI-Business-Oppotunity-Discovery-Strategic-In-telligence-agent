
import { useState } from "react";
import Layout from "../components/layout/Layout";
import MetricCard from "../components/dashboard/MetricCard";
import OpportunityChart from "../components/dashboard/OpportunityChart";
import IndustryPieChart from "../components/dashboard/IndustryPieChart";
import RecentOpportunityTable from "../components/dashboard/RecentOpportunityTable";
import CompetitorTable from "../components/dashboard/CompetitorTable";
import StartupRecommendation from "../components/dashboard/StartupRecommendation";
import DashboardFilters from "../components/dashboard/DashboardFilters";
import api from "../Api/api";

import {
  Building2,
  TrendingUp,
  Newspaper,
  Lightbulb,
} from "lucide-react";

function Dashboard() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);

  const [industry, setIndustry] = useState("AI");
  const [location, setLocation] = useState("USA");

  const fetchDashboardData = async () => {
    try {
      setLoading(true);
      setData(null);

      const response = await api.post("/analyze", {
        industry,
        location,
      });

      console.log(
        "DASHBOARD ANALYSIS:",
        JSON.stringify(response.data, null, 2)
      );

      setData(response.data);

    } catch (error) {
      console.error("Dashboard Error:", error);
      alert("Failed to load dashboard data.");

    } finally {
      setLoading(false);
    }
  };

  // Extract backend analysis data
  const marketAnalysis = data?.market_analysis || {};
  const competitorAnalysis = data?.competitor_analysis || {};
  const newsAnalysis = data?.news_analysis || {};
  const opportunityAnalysis = data?.opportunity_analysis || {};

  // Extract AI-generated opportunities
  const opportunities = Array.isArray(
    opportunityAnalysis.opportunities
  )
    ? opportunityAnalysis.opportunities
    : [];

  return (
    <Layout>
      <div className="space-y-8">

        {/* Header */}
        <div>
          <h1 className="text-3xl font-bold">
            AI Business Opportunity Dashboard
          </h1>

          <p className="text-gray-500 mt-2">
            Monitor market trends and discover startup opportunities.
          </p>
        </div>

        {/* Dashboard Filters */}
        <DashboardFilters
          industry={industry}
          setIndustry={setIndustry}
          location={location}
          setLocation={setLocation}
          onAnalyze={fetchDashboardData}
          loading={loading}
        />

        {/* KPI Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6">

          <MetricCard
            title="Companies Found"
            value={
              loading
                ? "Loading..."
                : marketAnalysis.companies_found ?? 0
            }
            icon={<Building2 className="text-white" />}
            color="bg-blue-600"
          />

          <MetricCard
            title="Competitors"
            value={
              loading
                ? "Loading..."
                : competitorAnalysis.competitors_found ?? 0
            }
            icon={<TrendingUp className="text-white" />}
            color="bg-green-600"
          />

          <MetricCard
            title="News Articles"
            value={
              loading
                ? "Loading..."
                : newsAnalysis.news_count ?? 0
            }
            icon={<Newspaper className="text-white" />}
            color="bg-orange-500"
          />

          <MetricCard
            title="AI Startup Ideas"
            value={
              loading
                ? "Loading..."
                : opportunities.length
            }
            icon={<Lightbulb className="text-white" />}
            color="bg-purple-600"
          />

        </div>

        {/* Charts */}
        <div className="grid grid-cols-1 xl:grid-cols-3 gap-6">

          {/* AI Opportunity Scores */}
          <div className="xl:col-span-2">
            <OpportunityChart
              opportunities={opportunities}
            />
          </div>

          {/* Funding Distribution by Sector */}
          <IndustryPieChart
            data={marketAnalysis.funding_distribution || {}}
          />

        </div>

        {/* Tables */}
        <div className="grid grid-cols-1 xl:grid-cols-2 gap-6">

          <RecentOpportunityTable
            companies={marketAnalysis.top_companies || []}
          />

          <CompetitorTable
            competitors={competitorAnalysis.top_competitors || []}
          />

        </div>

        {/* AI Startup Recommendation */}
        <StartupRecommendation
          opportunity={opportunities[0] || null}
        />

      </div>
    </Layout>
  );
}

export default Dashboard;
