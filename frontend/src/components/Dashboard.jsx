export default function Dashboard({ results }) {
  if (results.length === 0) {
    return <p>No results yet. Upload an image to S3 to trigger the pipeline.</p>;
  }

  return (
    <div>
      {results.map((result) => (
        <div key={result.id} style={{ border: "1px solid #ccc", padding: "1rem", marginBottom: "1rem" }}>
          <p><strong>Image:</strong> {result.image_key}</p>
          <p><strong>Timestamp:</strong> {result.timestamp}</p>
          <p><strong>Detected Labels:</strong></p>
          <ul>
            {result.labels.map((label, i) => (
              <li key={i}>{label.name} — {parseFloat(label.confidence).toFixed(1)}% confidence</li>
            ))}
          </ul>
        </div>
      ))}
    </div>
  );
}