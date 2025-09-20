// UploadInput.jsx
function UploadInput({ onSubmit }) {
  const [file, setFile] = useState(null);
  const [text, setText] = useState("");

  const handleSubmit = () => {
    const formData = new FormData();
    if (file) formData.append("pdf", file);
    else formData.append("text", text);
    onSubmit(formData);
  };

  return (
    <div>
      <input type="file" onChange={e => setFile(e.target.files[0])} />
      <textarea value={text} onChange={e => setText(e.target.value)} />
      <button onClick={handleSubmit}>Generate</button>
    </div>
  );
}