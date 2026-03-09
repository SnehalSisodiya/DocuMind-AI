# DocuMind AI - Architecture Documentation

## System Architecture

### High-Level Overview

```
┌─────────────────────────────────────────────────────────┐
│                     Browser (Client)                     │
│  ┌───────────────────────────────────────────────────┐  │
│  │          React Application (Port 3000)            │  │
│  │  ┌─────────────┐  ┌──────────────┐  ┌─────────┐ │  │
│  │  │   Monaco    │  │  Markdown    │  │ Mermaid │ │  │
│  │  │   Editor    │  │  Renderer    │  │ Diagram │ │  │
│  │  └─────────────┘  └──────────────┘  └─────────┘ │  │
│  └───────────────────┬───────────────────────────────┘  │
└────────────────────────┼──────────────────────────────────┘
                        │ HTTP POST /analyze
                        │ { language, code }
                        ▼
┌─────────────────────────────────────────────────────────┐
│              FastAPI Server (Port 8000)                  │
│  ┌───────────────────────────────────────────────────┐  │
│  │                 API Endpoint Layer                │  │
│  │          POST /analyze (CodeAnalysisRequest)      │  │
│  └─────────────────────┬─────────────────────────────┘  │
│                        │                                 │
│  ┌─────────────────────▼─────────────────────────────┐  │
│  │           Python AST Analyzer Layer               │  │
│  │  • Parse code into Abstract Syntax Tree           │  │
│  │  • Extract functions, classes, imports            │  │
│  │  • Calculate cyclomatic complexity                │  │
│  │  • Analyze control flow (if/for/while/try)        │  │
│  │  • Map function calls and dependencies            │  │
│  └─────────────────────┬─────────────────────────────┘  │
│                        │ AST JSON                        │
│  ┌─────────────────────▼─────────────────────────────┐  │
│  │          AI Documentation Generator               │  │
│  │  • Generate README from code structure            │  │
│  │  • Create function documentation                  │  │
│  │  • Explain architecture and design                │  │
│  │  • Generate Mermaid diagrams                      │  │
│  │  • Format JSON output                             │  │
│  └─────────────────────┬─────────────────────────────┘  │
│                        │ Documentation Bundle            │
└────────────────────────┼─────────────────────────────────┘
                        │ JSON Response
                        │ { readme, functions, architecture,
                        │   mermaid_diagram, json_output }
                        ▼
┌─────────────────────────────────────────────────────────┐
│                  Client Rendering                        │
│  • Display README in markdown                           │
│  • Show function details in cards                       │
│  • Render architecture explanation                      │
│  • Generate Mermaid SVG diagrams                        │
│  • Display formatted JSON                               │
└─────────────────────────────────────────────────────────┘
```

---

## Component Breakdown

### 1. Frontend Layer (React + Vite)

#### **Technology Stack**
- **React 18**: Component-based UI
- **Vite**: Fast build tool and dev server
- **Tailwind CSS**: Utility-first styling
- **Monaco Editor**: VS Code's editor engine
- **Mermaid.js**: Diagram rendering
- **Axios**: HTTP client for API calls

#### **Key Components**

**App.jsx** (Main Component)
```javascript
State Management:
├── code: string (editor content)
├── language: "python" | "javascript"
├── loading: boolean
├── result: CodeAnalysisResponse | null
├── error: string | null
└── activeTab: "readme" | "functions" | "architecture" | "diagrams" | "json"

Functions:
├── analyzeCode(): Calls backend API
├── renderTabContent(): Renders active tab
└── Tab switching logic
```

**MermaidDiagram.jsx**
- Renders Mermaid syntax into SVG
- Handles diagram errors gracefully
- Dynamically generates unique IDs

#### **User Flow**
1. User opens app → Sample code loaded
2. User edits code in Monaco Editor
3. User clicks "Generate Docs"
4. Loading state shows spinner
5. API call to backend
6. Results displayed in tabs
7. User navigates between tabs

---

### 2. Backend Layer (FastAPI + Python)

#### **Technology Stack**
- **FastAPI**: Modern async web framework
- **Pydantic**: Data validation and schemas
- **Python AST**: Built-in Abstract Syntax Tree parser
- **Uvicorn**: ASGI server

#### **Architecture Pattern**
- **Layered Architecture**:
  1. API Layer (FastAPI routes)
  2. Analysis Layer (AST parsing)
  3. Generation Layer (Documentation creation)

#### **Core Classes**

**PythonASTAnalyzer**
```python
Purpose: Parse Python code and extract structure

Methods:
├── parse(): Convert code to AST
├── analyze(): Walk AST tree and extract data
├── _analyze_function(): Extract function details
│   ├── Name, arguments, return type
│   ├── Decorators
│   ├── Function calls within function
│   ├── Control flow structures
│   └── Cyclomatic complexity
├── _analyze_class(): Extract class structure
│   ├── Methods
│   ├── Attributes
│   ├── Base classes
│   └── Docstrings
├── _analyze_import(): Track dependencies
└── _calculate_complexity(): Complexity metrics

Output: Structured JSON with all code metadata
```

**AIDocGenerator**
```python
Purpose: Transform AST data into human-readable docs

Methods:
├── generate_readme(): Create full README
│   ├── Project name inference
│   ├── Feature list from functions
│   ├── Architecture summary
│   └── Usage examples
├── generate_function_docs(): Document each function
│   ├── Signature formatting
│   ├── Description generation
│   ├── Parameter documentation
│   └── Complexity analysis
├── generate_architecture_doc(): Explain design
│   ├── Design pattern detection
│   ├── Data flow explanation
│   └── Component breakdown
└── generate_mermaid_diagram(): Create flowchart
    ├── Function call graph
    ├── Class hierarchy
    └── Control flow visualization

Output: Formatted markdown and diagrams
```

---

## Data Flow

### Request Flow
```
1. Frontend: User clicks "Generate Docs"
   ↓
2. Frontend: axios.post('/analyze', { language, code })
   ↓
3. Backend: FastAPI receives POST /analyze
   ↓
4. Backend: Validate request with Pydantic
   ↓
5. Backend: PythonASTAnalyzer.parse(code)
   ↓
6. Backend: Extract functions, classes, imports
   ↓
7. Backend: Calculate complexity metrics
   ↓
8. Backend: AIDocGenerator(ast_data)
   ↓
9. Backend: Generate README, docs, diagrams
   ↓
10. Backend: Return CodeAnalysisResponse
    ↓
11. Frontend: Update state with result
    ↓
12. Frontend: Render documentation in tabs
```

### Data Transformation Pipeline

```
Source Code (String)
    ↓
AST (Abstract Syntax Tree)
    ↓
Structured JSON {
    functions: [...],
    classes: [...],
    imports: [...],
    complexity: number
}
    ↓
Documentation Bundle {
    readme: markdown,
    functions: detailed_docs[],
    architecture: markdown,
    mermaid_diagram: string,
    json_output: ast_data
}
    ↓
Rendered UI (React Components)
```

---

## Key Algorithms

### 1. Cyclomatic Complexity Calculation

```python
def _calculate_complexity(node):
    complexity = 1  # Base complexity
    
    for child in ast.walk(node):
        if isinstance(child, (ast.If, ast.For, ast.While)):
            complexity += 1  # Decision point
        elif isinstance(child, ast.BoolOp):
            complexity += len(child.values) - 1  # AND/OR
    
    return complexity
```

**Interpretation**:
- 1-5: Simple function
- 6-10: Moderate complexity
- 11+: High complexity, consider refactoring

### 2. Control Flow Analysis

```python
def _analyze_control_flow(node):
    flow = {
        "if_statements": 0,
        "for_loops": 0,
        "while_loops": 0,
        "try_except": 0,
        "return_statements": 0
    }
    
    for child in ast.walk(node):
        if isinstance(child, ast.If):
            flow["if_statements"] += 1
        # ... etc
    
    return flow
```

### 3. Mermaid Diagram Generation

```python
def generate_mermaid_diagram(ast_data):
    diagram = "graph TD\n"
    diagram += "    Start([Start]) --> Main\n"
    
    for i, func in enumerate(functions):
        func_id = f"F{i}"
        diagram += f"    {func_id}[{func['name']}]\n"
        
        for call in func['calls']:
            diagram += f"    {func_id} --> {call}\n"
    
    return diagram
```

---

## API Specification

### POST /analyze

**Endpoint**: `http://localhost:8000/analyze`

**Request Schema**:
```json
{
  "language": "python",
  "code": "def hello():\n    return 'world'"
}
```

**Response Schema**:
```json
{
  "readme": "# Generated README...",
  "functions": [
    {
      "name": "hello",
      "signature": "def hello()",
      "description": "...",
      "parameters": [],
      "returns": "Not specified",
      "complexity": 1,
      "usage_example": "hello()",
      "calls": []
    }
  ],
  "architecture": "# Architecture Overview...",
  "mermaid_diagram": "graph TD\n    Start --> F0[hello]",
  "json_output": {
    "functions": [...],
    "classes": [],
    "imports": []
  }
}
```

**Error Responses**:
- `400`: Invalid language or malformed request
- `500`: Code parsing error or analysis failure

---

## Design Decisions

### Why FastAPI?
- ✅ High performance (async support)
- ✅ Automatic API documentation (Swagger UI)
- ✅ Pydantic integration for validation
- ✅ Easy CORS configuration
- ✅ Great for hackathons (quick setup)

### Why Python AST over Regex?
- ✅ Accurate parsing (understands syntax)
- ✅ Built into Python (no dependencies)
- ✅ Provides rich metadata
- ✅ Handles edge cases correctly
- ❌ Only works for Python (acceptable for MVP)

### Why Monaco Editor?
- ✅ Same engine as VS Code
- ✅ Syntax highlighting out-of-the-box
- ✅ Familiar to developers
- ✅ Supports multiple languages
- ✅ Good developer experience

### Why Mermaid.js?
- ✅ Text-based diagrams (no drawing)
- ✅ Renders as SVG (scalable)
- ✅ GitHub compatible
- ✅ Easy to generate programmatically
- ✅ Impressive visual output

### Why Not Use Real AI (OpenAI)?
- ✅ Works offline (no API key needed)
- ✅ Fast (no network latency)
- ✅ Deterministic output
- ✅ Free (no API costs)
- ✅ Demonstrates technical skill
- 🔄 Can be added later as enhancement

---

## Scalability Considerations

### Current Limitations
- Single file analysis only
- Python-focused (JS is stubbed)
- No persistent storage
- Single-threaded processing

### Future Enhancements
1. **Multi-file Projects**
   - Upload zip files
   - Analyze entire repositories
   - Generate cross-file dependency graphs

2. **More Languages**
   - JavaScript/TypeScript (Babel parser)
   - Java (JavaParser)
   - C/C++ (Clang AST)

3. **Database Integration**
   - Store analysis history
   - User accounts
   - Project versioning

4. **Background Processing**
   - Celery task queue
   - Progress updates via WebSockets
   - Handle large codebases

5. **Real AI Integration**
   - OpenAI GPT-4 for descriptions
   - Code quality suggestions
   - Automated code reviews

---

## Security Considerations

### Current Implementation
- ✅ CORS restricted to localhost
- ✅ No code execution (only parsing)
- ✅ Pydantic validation on inputs
- ❌ No authentication (hackathon MVP)
- ❌ No rate limiting

### Production Hardening
1. Add authentication (JWT tokens)
2. Implement rate limiting
3. Sanitize code inputs
4. Add request size limits
5. Enable HTTPS
6. Add logging and monitoring

---

## Performance Metrics

### Expected Performance
- **Small file (<100 lines)**: <1 second
- **Medium file (100-500 lines)**: 1-3 seconds
- **Large file (500-1000 lines)**: 3-5 seconds

### Bottlenecks
1. AST parsing (CPU-bound)
2. Mermaid rendering (frontend)
3. Network latency (minimal on localhost)

### Optimization Opportunities
- Cache AST results
- Incremental parsing
- Worker threads for large files
- Lazy loading of diagrams

---

## Testing Strategy

### Manual Testing
1. Test with sample code (provided)
2. Test with empty code
3. Test with syntax errors
4. Test with complex nested structures
5. Test with large files

### Future Automated Testing
- Unit tests for AST parser
- Integration tests for API
- E2E tests with Playwright
- Performance benchmarks

---

## Deployment Options

### Local Development
- Backend: `python main.py`
- Frontend: `npm run dev`

### Production Deployment
1. **Backend**: Docker container + Railway/Render
2. **Frontend**: Vercel/Netlify
3. **Database**: PostgreSQL (for future)

---

## Maintenance & Extensibility

### Code Organization
```
backend/
└── main.py (800+ lines)
    ├── API routes
    ├── PythonASTAnalyzer class
    └── AIDocGenerator class

frontend/
└── src/
    ├── App.jsx (main component)
    └── components/
        └── MermaidDiagram.jsx
```

### Extension Points
1. Add new language parsers
2. Custom documentation templates
3. Additional diagram types
4. Export formats (PDF, Word)
5. Integration with dev tools

---

**Built for hackathons. Designed to scale. Ready to impress.** 🚀
