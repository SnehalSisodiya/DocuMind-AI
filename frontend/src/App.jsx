import React, { useState } from 'react';
import Editor from '@monaco-editor/react';
import axios from 'axios';
import ReactMarkdown from 'react-markdown';
import MermaidDiagram from './components/MermaidDiagram';

const API_URL = 'http://localhost:8000';

const SAMPLE_CODE = `def fibonacci(n):
    """Calculate fibonacci sequence up to n numbers"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    
    return fib

class Calculator:
    """A simple calculator class"""
    
    def __init__(self):
        self.result = 0
    
    def add(self, a, b):
        """Add two numbers"""
        self.result = a + b
        return self.result
    
    def multiply(self, a, b):
        """Multiply two numbers"""
        self.result = a * b
        return self.result
    
    def get_result(self):
        """Get the last result"""
        return self.result

def main():
    """Main execution function"""
    # Test fibonacci
    fib_sequence = fibonacci(10)
    print(f"Fibonacci: {fib_sequence}")
    
    # Test calculator
    calc = Calculator()
    calc.add(5, 3)
    calc.multiply(2, 4)
    
    print(f"Calculator result: {calc.get_result()}")

if __name__ == "__main__":
    main()
`;

function App() {
  const [code, setCode] = useState(SAMPLE_CODE);
  const [language, setLanguage] = useState('python');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [activeTab, setActiveTab] = useState('readme');

  const analyzeCode = async () => {
    setLoading(true);
    setError(null);
    
    try {
      const response = await axios.post(`${API_URL}/analyze`, {
        language: language,
        code: code
      });
      
      setResult(response.data);
      setActiveTab('readme');
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to analyze code. Make sure the backend is running.');
      console.error('Error:', err);
    } finally {
      setLoading(false);
    }
  };

  const renderTabContent = () => {
    if (!result) {
      return (
        <div className="flex items-center justify-center h-full text-gray-500">
          <div className="text-center">
            <svg className="mx-auto h-12 w-12 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
            </svg>
            <p className="mt-2 text-sm">Click "Generate Docs" to analyze your code</p>
          </div>
        </div>
      );
    }

    switch (activeTab) {
      case 'readme':
        return (
          <div className="markdown-content">
            <ReactMarkdown>{result.readme}</ReactMarkdown>
          </div>
        );
      
      case 'functions':
        return (
          <div className="space-y-6">
            <h2 className="text-2xl font-bold">Function Documentation</h2>
            {result.functions.map((func, idx) => (
              <div key={idx} className="border border-gray-200 rounded-lg p-6 bg-white">
                <h3 className="text-xl font-semibold mb-3 text-blue-600">{func.name}</h3>
                
                <div className="mb-3">
                  <span className="text-sm font-medium text-gray-600">Signature:</span>
                  <pre className="bg-gray-100 p-2 rounded mt-1 text-sm">{func.signature}</pre>
                </div>
                
                <p className="text-gray-700 mb-3">{func.description}</p>
                
                {func.parameters && func.parameters.length > 0 && (
                  <div className="mb-3">
                    <span className="text-sm font-medium text-gray-600">Parameters:</span>
                    <ul className="list-disc ml-6 mt-1">
                      {func.parameters.map((param, i) => (
                        <li key={i} className="text-sm">{param}</li>
                      ))}
                    </ul>
                  </div>
                )}
                
                <div className="grid grid-cols-2 gap-4 text-sm mt-4">
                  <div>
                    <span className="font-medium">Complexity:</span> {func.complexity}
                  </div>
                  <div>
                    <span className="font-medium">Returns:</span> {func.returns}
                  </div>
                </div>
                
                {func.calls && func.calls.length > 0 && (
                  <div className="mt-3">
                    <span className="text-sm font-medium text-gray-600">Calls:</span>
                    <div className="flex flex-wrap gap-2 mt-1">
                      {func.calls.map((call, i) => (
                        <span key={i} className="bg-blue-100 text-blue-800 px-2 py-1 rounded text-xs">
                          {call}
                        </span>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            ))}
          </div>
        );
      
      case 'architecture':
        return (
          <div className="markdown-content">
            <ReactMarkdown>{result.architecture}</ReactMarkdown>
          </div>
        );
      
      case 'diagrams':
        return (
          <div>
            <h2 className="text-2xl font-bold mb-4">System Flow Diagram</h2>
            <div className="bg-white p-6 rounded-lg border border-gray-200">
              <MermaidDiagram chart={result.mermaid_diagram} />
            </div>
            
            <div className="mt-6">
              <h3 className="text-lg font-semibold mb-2">Mermaid Code</h3>
              <pre className="bg-gray-100 p-4 rounded-lg overflow-x-auto">
                <code>{result.mermaid_diagram}</code>
              </pre>
            </div>
          </div>
        );
      
      case 'json':
        return (
          <div>
            <h2 className="text-2xl font-bold mb-4">Raw JSON Output</h2>
            <pre className="bg-gray-900 text-green-400 p-6 rounded-lg overflow-x-auto">
              <code>{JSON.stringify(result.json_output, null, 2)}</code>
            </pre>
          </div>
        );
      
      default:
        return null;
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <div className="bg-gradient-to-r from-blue-600 to-indigo-600 p-2 rounded-lg">
                <svg className="h-8 w-8 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                </svg>
              </div>
              <div>
                <h1 className="text-2xl font-bold text-gray-900">DocuMind AI</h1>
                <p className="text-sm text-gray-600">Smart Documentation Generator</p>
              </div>
            </div>
            
            <div className="flex items-center space-x-4">
              <select
                value={language}
                onChange={(e) => setLanguage(e.target.value)}
                className="px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                <option value="python">Python</option>
                <option value="javascript">JavaScript</option>
              </select>
              
              <button
                onClick={analyzeCode}
                disabled={loading}
                className="bg-gradient-to-r from-blue-600 to-indigo-600 text-white px-6 py-2 rounded-lg font-medium hover:from-blue-700 hover:to-indigo-700 transition-all shadow-md hover:shadow-lg disabled:opacity-50 disabled:cursor-not-allowed flex items-center space-x-2"
              >
                {loading ? (
                  <>
                    <svg className="animate-spin h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                      <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                      <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                    </svg>
                    <span>Analyzing...</span>
                  </>
                ) : (
                  <>
                    <svg className="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                    </svg>
                    <span>Generate Docs</span>
                  </>
                )}
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Code Editor */}
          <div className="bg-white rounded-lg shadow-lg overflow-hidden">
            <div className="bg-gray-800 px-4 py-3 flex items-center justify-between">
              <h2 className="text-white font-medium">Code Editor</h2>
              <span className="text-gray-400 text-sm">{language}</span>
            </div>
            <div className="h-[600px]">
              <Editor
                height="100%"
                defaultLanguage={language}
                language={language}
                theme="vs-dark"
                value={code}
                onChange={(value) => setCode(value || '')}
                options={{
                  minimap: { enabled: false },
                  fontSize: 14,
                  lineNumbers: 'on',
                  roundedSelection: false,
                  scrollBeyondLastLine: false,
                  automaticLayout: true,
                }}
              />
            </div>
          </div>

          {/* Documentation Output */}
          <div className="bg-white rounded-lg shadow-lg overflow-hidden flex flex-col">
            <div className="bg-gray-50 border-b border-gray-200">
              <div className="flex space-x-1 px-2 overflow-x-auto">
                {[
                  { id: 'readme', label: 'README', icon: '📄' },
                  { id: 'functions', label: 'Functions', icon: '⚡' },
                  { id: 'architecture', label: 'Architecture', icon: '🏗️' },
                  { id: 'diagrams', label: 'Diagrams', icon: '📊' },
                  { id: 'json', label: 'JSON', icon: '{ }' }
                ].map((tab) => (
                  <button
                    key={tab.id}
                    onClick={() => setActiveTab(tab.id)}
                    className={`tab-button ${
                      activeTab === tab.id ? 'tab-button-active' : 'tab-button-inactive'
                    }`}
                  >
                    <span className="mr-2">{tab.icon}</span>
                    {tab.label}
                  </button>
                ))}
              </div>
            </div>

            <div className="flex-1 overflow-y-auto p-6 h-[600px]">
              {error ? (
                <div className="bg-red-50 border border-red-200 rounded-lg p-4">
                  <div className="flex">
                    <svg className="h-5 w-5 text-red-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                    </svg>
                    <div className="ml-3">
                      <h3 className="text-sm font-medium text-red-800">Error</h3>
                      <p className="text-sm text-red-700 mt-1">{error}</p>
                    </div>
                  </div>
                </div>
              ) : (
                renderTabContent()
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Footer */}
      <footer className="mt-12 pb-6 text-center text-gray-600">
        <p className="text-sm">
          Powered by <span className="font-semibold">DocuMind AI</span> - Hackathon 2025
        </p>
      </footer>
    </div>
  );
}

export default App;
