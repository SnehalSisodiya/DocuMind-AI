# 🧠 DocuMind AI - Smart Documentation Generator

> **AI-powered documentation that analyzes real code, not just comments**

Built for hackathons. Demo-ready. Production-quality.

---

## 🎯 What is DocuMind AI?

DocuMind AI is an intelligent documentation generator that:
- ✅ **Analyzes real source code** using AST (Abstract Syntax Tree)
- ✅ **Generates comprehensive documentation** automatically
- ✅ **Creates visual diagrams** with Mermaid.js
- ✅ **Exports structured JSON** for API documentation
- ✅ **Explains logic flow** and architecture decisions

## 🚀 Features

### Backend (FastAPI + Python AST)
- **Code Parser**: Deep AST analysis for Python
- **Function Extraction**: Arguments, return types, complexity metrics
- **Class Analysis**: Methods, attributes, inheritance
- **Control Flow Detection**: Loops, conditionals, try/except
- **Dependency Mapping**: Import tracking

### AI Documentation Layer
- **README Generation**: Project overview and features
- **Function-level Docs**: Detailed explanations for each function
- **Architecture Summary**: Design patterns and data flow
- **Mermaid Diagrams**: Visual flowcharts and dependencies
- **JSON Export**: API-ready documentation format

### Frontend (React + Monaco Editor)
- **Code Editor**: Monaco Editor (VS Code engine)
- **Live Preview**: Real-time documentation rendering
- **Multiple Tabs**: README, Functions, Architecture, Diagrams, JSON
- **Beautiful UI**: Tailwind CSS design
- **Diagram Rendering**: Interactive Mermaid diagrams

---

## 📁 Project Structure

```
documind/
├── backend/
│   ├── main.py              # FastAPI server + AST analyzer
│   ├── requirements.txt     # Python dependencies
│   └── .env.example         # Environment template
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx          # Main React component
│   │   ├── components/
│   │   │   └── MermaidDiagram.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
│
├── samples/
│   ├── sample_webscraper.py    # Demo code example
│   └── sample_ml_pipeline.py   # ML pipeline example
│
└── README.md
```

---

## 🛠️ Tech Stack

### Backend
- **FastAPI** - High-performance Python web framework
- **AST Module** - Native Python code parsing
- **Pydantic** - Data validation and schemas
- **Uvicorn** - ASGI server

### Frontend
- **React 18** - Modern UI framework
- **Vite** - Lightning-fast build tool
- **Monaco Editor** - VS Code's editor component
- **Tailwind CSS** - Utility-first styling
- **Mermaid.js** - Diagram generation
- **Axios** - HTTP client

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. **Navigate to backend folder**
```powershell
cd backend
```

2. **Create virtual environment**
```powershell
python -m venv venv
.\venv\Scripts\Activate
```

3. **Install dependencies**
```powershell
pip install -r requirements.txt
```

4. **Run the server**
```powershell
python main.py
```

Server runs at: `http://localhost:8000`

API docs at: `http://localhost:8000/docs`

### Frontend Setup

1. **Navigate to frontend folder**
```powershell
cd frontend
```

2. **Install dependencies**
```powershell
npm install
```

3. **Run development server**
```powershell
npm run dev
```

Frontend runs at: `http://localhost:3000`

---

## 🎮 How to Use

1. **Start Backend**: Run FastAPI server (port 8000)
2. **Start Frontend**: Run React dev server (port 3000)
3. **Open Browser**: Go to `http://localhost:3000`
4. **Write/Paste Code**: Use the Monaco editor (sample code included)
5. **Select Language**: Choose Python or JavaScript
6. **Click "Generate Docs"**: Watch the magic happen!
7. **Explore Tabs**:
   - 📄 **README** - Full project documentation
   - ⚡ **Functions** - Detailed function analysis
   - 🏗️ **Architecture** - Design patterns and flow
   - 📊 **Diagrams** - Visual Mermaid charts
   - { } **JSON** - Raw structured output

---

## 📊 Sample Output

### Input Code
```python
def fibonacci(n):
    """Calculate fibonacci sequence"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    
    return fib
```

### Generated Documentation

**README**:
- Project overview
- Features list
- Architecture summary
- Code structure
- Dependencies
- Usage examples

**Function Analysis**:
- Signature: `def fibonacci(n)`
- Parameters: `n`
- Complexity: 3 (Low)
- Control Flow: 2 if statements, 1 for loop
- Returns: List

**Mermaid Diagram**:
```mermaid
graph TD
    Start([Start]) --> Main
    F0[fibonacci]
    Main --> F0
```

---

## 🎯 Use Cases

### For Developers
- Generate documentation for legacy code
- Onboard new team members faster
- Understand complex codebases

### For Students
- Learn from code examples
- Understand algorithm complexity
- Study design patterns

### For Hackathons
- Quick project documentation
- Impressive live demos
- Judge-ready presentations

---

## 🏗️ Architecture Overview

```
┌─────────────┐
│   React UI  │
│  (Frontend) │
└──────┬──────┘
       │ HTTP POST /analyze
       ▼
┌─────────────┐
│   FastAPI   │
│  (Backend)  │
└──────┬──────┘
       │
       ▼
┌─────────────┐      ┌──────────────┐
│ AST Parser  │─────▶│ AI Doc Gen   │
│  (Python)   │      │  (Prompts)   │
└─────────────┘      └──────┬───────┘
                            │
                            ▼
                     ┌──────────────┐
                     │  JSON Output │
                     │  + Markdown  │
                     │  + Diagrams  │
                     └──────────────┘
```

### Data Flow
1. User writes code in Monaco Editor
2. Frontend sends code to `/analyze` endpoint
3. Backend parses code with AST module
4. AST data transformed into structured JSON
5. AI layer generates documentation from JSON
6. Results returned to frontend
7. UI renders documentation in tabs

---

## 🎨 Key Implementation Details

### AST Analysis (Backend)
```python
class PythonASTAnalyzer:
    def analyze(self):
        # Extract functions, classes, imports
        # Calculate complexity metrics
        # Detect control flow patterns
        # Map dependencies
```

### AI Documentation Generation
```python
class AIDocGenerator:
    def generate_readme(self):
        # Infer project purpose
        # List features
        # Explain architecture
        # Provide usage examples
```

### Complexity Calculation
- **Cyclomatic Complexity**: Counts decision points
- **Control Flow**: If/for/while/try statements
- **Function Calls**: Dependency mapping

---

## 🔮 Future Enhancements

- [ ] JavaScript/TypeScript support with Babel parser
- [ ] Integration with OpenAI GPT-4 for advanced descriptions
- [ ] Export to PDF/Word formats
- [ ] GitHub integration (analyze repos)
- [ ] Multi-file project analysis
- [ ] Code quality suggestions
- [ ] Test coverage mapping
- [ ] Interactive diagram editing

---

## 🐛 Troubleshooting

### Backend won't start
```powershell
# Check Python version
python --version  # Should be 3.8+

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Frontend won't build
```powershell
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

### CORS errors
- Make sure backend is running on port 8000
- Check CORS settings in `main.py`

### Monaco Editor not loading
- Check internet connection (CDN dependencies)
- Clear browser cache

---

## 📝 API Documentation

### POST /analyze

**Request**:
```json
{
  "language": "python",
  "code": "def hello():\n    print('world')"
}
```

**Response**:
```json
{
  "readme": "# Generated README...",
  "functions": [...],
  "architecture": "# Architecture...",
  "mermaid_diagram": "graph TD...",
  "json_output": {...}
}
```

**Status Codes**:
- `200` - Success
- `400` - Invalid language
- `500` - Analysis error

---

## 🤝 Contributing

This is a hackathon project, but contributions are welcome!

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -m 'Add feature'`)
4. Push to branch (`git push origin feature/amazing`)
5. Open Pull Request

---

## 📜 License

MIT License - feel free to use for your hackathon!

---

## 👥 Team

Built with ❤️ for hackathons by developers who hate writing documentation manually.

---

## 🎤 Hackathon Pitch

**Problem**: Documentation is boring and time-consuming. Developers skip it.

**Solution**: DocuMind AI analyzes your actual code and generates:
- Beautiful README files
- Function-level documentation
- Architecture diagrams
- Design explanations

**Why it's impressive**:
- ✅ Real AST parsing (not regex!)
- ✅ AI-powered explanations
- ✅ Visual diagrams automatically
- ✅ Production-ready FastAPI + React
- ✅ Works offline (no OpenAI needed)

**Live Demo**: Paste any Python code → Click button → Full docs in seconds!

---

## 🔗 Links

- Live Demo: `http://localhost:3000`
- API Docs: `http://localhost:8000/docs`
- GitHub: [Your repo here]

---

**Made for hackathons. Built to impress. Ready to ship.** 🚀
