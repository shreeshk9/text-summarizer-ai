import { useState } from 'react';
import { Sparkles, FileText, Copy, Check, Loader2 } from 'lucide-react';
import api from './services/api';
import './App.css';

function App() {
  const [inputText, setInputText] = useState('');
  const [outputText, setOutputText] = useState('');
  const [mode, setMode] = useState('summarize');
  const [length, setLength] = useState('short');   // default short
  const [format, setFormat] = useState('paragraph');
  const [loading, setLoading] = useState(false);
  const [copied, setCopied] = useState(false);
  const [stats, setStats] = useState(null);

  const handleProcess = async () => {
    if (!inputText.trim()) return;
    setLoading(true);
    setOutputText('');
    setStats(null);

    try {
      let response;

      if (mode === 'summarize') {
        response = await api.summarize(inputText, length, format);
      } else {
        response = await api.humanize(inputText);
      }

      setOutputText(response.processed_text);
      setStats({
        wordCount: response.word_count,
        processingTime: response.processing_time,
      });
    } catch (error) {
      setOutputText('Error: ' + (error.response?.data?.detail || error.message));
    } finally {
      setLoading(false);
    }
  };

  const handleCopy = () => {
    navigator.clipboard.writeText(outputText);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const handleClear = () => {
    setInputText('');
    setOutputText('');
    setStats(null);
  };

  return (
    <div className="app">
      <header className="header">
        <div className="logo">
          <Sparkles size={28} />
          <h1>TextAI</h1>
        </div>

        <div className="header-right">
          <p className="tagline">Summarize & Rephrase with AI</p>
        </div>
      </header>

      <main className="container">
        <div className="controls">
          <div className="mode-selector">
            <button
              className={mode === 'summarize' ? 'active' : ''}
              onClick={() => setMode('summarize')}
            >
              <FileText size={18} />
              Summarize
            </button>

            <button
              className={mode === 'rephrase' ? 'active' : ''}
              onClick={() => setMode('rephrase')}
            >
              <Sparkles size={18} />
              Rephrase
            </button>
          </div>

          {mode === 'summarize' && (
            <div className="options">
              <select value={length} onChange={(e) => setLength(e.target.value)}>
                <option value="short">Short</option>
                <option value="medium">Medium</option>
                <option value="long">Long</option>
              </select>

              <select value={format} onChange={(e) => setFormat(e.target.value)}>
                <option value="paragraph">Paragraph</option>
                <option value="bullets">Bullet Points</option>
              </select>
            </div>
          )}
        </div>

        <div className="workspace">
          <div className="panel input-panel">
            <div className="panel-header">
              <span>Input Text</span>
              <span className="word-count">
                {inputText.split(/\s+/).filter(Boolean).length} words
              </span>
            </div>

            <textarea
              value={inputText}
              onChange={(e) => setInputText(e.target.value)}
              placeholder="Enter or paste your text here..."
              disabled={loading}
            />
          </div>

          <div className="panel output-panel">
            <div className="panel-header">
              <span>Output</span>

              {stats && (
                <span className="stats">
                  {stats.wordCount} words • {stats.processingTime}s
                </span>
              )}
            </div>

            <div className="output-content">
              {loading ? (
                <div className="loading">
                  <Loader2 size={32} className="spinner" />
                  <p>Processing...</p>
                </div>
              ) : outputText ? (
                <>
                  <div className="output-text">{outputText}</div>

                  <button className="copy-btn" onClick={handleCopy}>
                    {copied ? <Check size={18} /> : <Copy size={18} />}
                    {copied ? 'Copied!' : 'Copy'}
                  </button>
                </>
              ) : (
                <p className="placeholder">Your result will appear here...</p>
              )}
            </div>
          </div>
        </div>

        <div className="actions">
          <button className="btn-secondary" onClick={handleClear}>
            Clear
          </button>

          <button
            className="btn-primary"
            onClick={handleProcess}
            disabled={loading || !inputText.trim()}
          >
            {loading
              ? 'Processing...'
              : mode === 'summarize'
              ? 'Summarize'
              : 'Rephrase'}
          </button>
        </div>
      </main>
    </div>
  );
}

export default App;