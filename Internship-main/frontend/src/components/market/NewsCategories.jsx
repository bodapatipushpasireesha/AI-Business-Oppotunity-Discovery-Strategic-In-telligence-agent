
function NewsCategories({ articles = [] }) {
  const validArticles = Array.isArray(articles)
    ? articles.filter(
        (article) =>
          article &&
          typeof article.title === "string"
      )
    : [];

  return (
    <div className="bg-white rounded-2xl shadow-lg p-6">

      <h2 className="text-2xl font-bold mb-6">
        Latest Industry News
      </h2>

      {validArticles.length === 0 ? (

        <p className="text-gray-500">
          No news articles available.
        </p>

      ) : (

        <div className="space-y-4">

          {validArticles.map((article, index) => (

            <div
              key={article.url || index}
              className="border-b pb-4 last:border-b-0"
            >

              <a
                href={article.url || "#"}
                target="_blank"
                rel="noopener noreferrer"
                className="font-semibold text-blue-600 hover:underline"
              >
                {article.title}
              </a>

              <p className="text-gray-600 text-sm mt-2">
                {article.description || "No description available."}
              </p>

              {article.published_at && (
                <p className="text-gray-400 text-xs mt-2">
                  Published:{" "}
                  {new Date(article.published_at).toLocaleDateString()}
                </p>
              )}

            </div>

          ))}

        </div>

      )}

    </div>
  );
}

export default NewsCategories;
