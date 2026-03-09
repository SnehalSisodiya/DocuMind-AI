# Quick Start Guide

## 🚀 Running DocuMind AI

### Option 1: Automated Start (Recommended)

**Windows (PowerShell)**:
```powershell
# Start backend
cd backend
python -m venv venv
.\venv\Scripts\Activate
pip install -r requirements.txt
python main.py
```

Open a new terminal:
```powershell
# Start frontend
cd frontend
npm install
npm run dev
```

### Option 2: Manual Start

**Terminal 1 - Backend**:
```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend**:
```powershell
cd frontend
npm install
npm run dev
```

---

## ✅ Verification

1. **Backend**: Open http://localhost:8000/docs
   - You should see FastAPI Swagger UI
   - Try the `/` endpoint to verify server is running

2. **Frontend**: Open http://localhost:3000
   - You should see the DocuMind AI interface
   - Monaco editor should load with sample code

---

## 🎯 Testing the Demo

1. **Use Sample Code** (already loaded):
   - Default code includes functions and classes
   - Click "Generate Docs" button

2. **Expected Output**:
   - README tab: Full project documentation
   - Functions tab: Detailed function analysis
   - Architecture tab: Design explanation
   - Diagrams tab: Mermaid flowchart
   - JSON tab: Raw AST output

3. **Try Custom Code**:
   - Clear the editor
   - Paste your own Python code
   - Generate new documentation

---

## 🔧 Troubleshooting

### Port Already in Use

**Backend (8000)**:
```powershell
# Kill process on port 8000
Get-Process -Id (Get-NetTCPConnection -LocalPort 8000).OwningProcess | Stop-Process -Force

# Or use a different port
uvicorn main:app --port 8001
```

**Frontend (3000)**:
```powershell
# Kill process on port 3000
Get-Process -Id (Get-NetTCPConnection -LocalPort 3000).OwningProcess | Stop-Process -Force

# Or Vite will automatically suggest port 3001
```

### Python Virtual Environment Issues

```powershell
# If activation fails, use:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then retry:
.\venv\Scripts\Activate.ps1
```

### npm Install Errors

```powershell
# Clear cache
npm cache clean --force

# Delete and reinstall
Remove-Item -Recurse -Force node_modules
Remove-Item package-lock.json
npm install
```

---

## 📊 Demo Script for Hackathon

### 1. Introduction (30 seconds)
"Hi! We built DocuMind AI - an intelligent documentation generator that analyzes real source code, not just comments."

### 2. Problem Statement (30 seconds)
"Documentation is time-consuming and developers often skip it. Existing tools just format comments, but don't understand the actual code logic."

### 3. Live Demo (2 minutes)

**Show the UI**:
- "Here's our React interface with Monaco Editor"
- "It has sample code already loaded"

**Generate Documentation**:
- Click "Generate Docs"
- "In seconds, we analyze the code using Python's AST module"

**Show Tabs**:
- **README**: "Full project documentation with features, architecture, usage"
- **Functions**: "Every function analyzed - parameters, complexity, what it does"
- **Architecture**: "Explains design patterns and data flow"
- **Diagrams**: "Visual Mermaid flowcharts automatically generated"
- **JSON**: "Structured API documentation export"

### 4. Technical Highlights (1 minute)
- "Backend uses FastAPI with real AST parsing"
- "Frontend built with React, Monaco Editor, Mermaid.js"
- "Calculates cyclomatic complexity, tracks control flow"
- "AI-powered explanations from code structure"

### 5. Use Cases (30 seconds)
- Legacy code documentation
- Team onboarding
- Code reviews
- Learning from examples

### 6. Q&A
Be ready to answer:
- "How does AST parsing work?" → Explain tree structure
- "Can it handle JavaScript?" → "Stub ready, Python fully working"
- "Is it using ChatGPT?" → "No, rule-based AI from code structure"
- "Can I use it for my project?" → "Yes, it's MIT licensed!"

---

## 🎬 Sample Test Cases

### Test 1: Simple Function
```python
def add(a, b):
    return a + b
```

**Expected**: Low complexity, simple documentation

### Test 2: Class with Methods
```python
class Calculator:
    def add(self, x, y):
        return x + y
```

**Expected**: Class structure documented, methods listed

### Test 3: Complex Logic
```python
def complex_logic(data):
    result = []
    for item in data:
        if item > 0:
            for i in range(item):
                if i % 2 == 0:
                    result.append(i)
    return result
```

**Expected**: High complexity score, nested loops detected

---

## 📱 Screenshots for Presentation

1. **Landing Page**: Clean UI with editor
2. **README Tab**: Generated documentation
3. **Function Analysis**: Detailed breakdown
4. **Mermaid Diagram**: Visual flowchart
5. **JSON Output**: Structured data

---

## 🏆 Judging Criteria Checklist

✅ **Innovation**: AST parsing + AI-generated docs
✅ **Technical Complexity**: Full-stack with real parsing
✅ **Usefulness**: Solves real developer pain point
✅ **Completeness**: Working prototype, not just UI
✅ **Demo Quality**: Live, interactive, impressive
✅ **Code Quality**: Clean architecture, well-organized
✅ **Scalability**: Can extend to more languages

---

## 🚀 Post-Hackathon Ideas

1. **Add OpenAI Integration**: Real GPT-4 for better descriptions
2. **GitHub Integration**: Analyze entire repositories
3. **VS Code Extension**: Generate docs in IDE
4. **Multi-language Support**: JavaScript, Java, C++
5. **Export Formats**: PDF, Word, HTML
6. **Team Features**: Collaborative documentation
7. **Code Suggestions**: Quality improvements

---

## 📞 Support

If something breaks during demo:
1. Check both servers are running
2. Check browser console for errors
3. Verify CORS settings
4. Have backup screenshots ready

**Fallback**: Show pre-generated documentation if live demo fails

---

**Remember**: Practice the demo 2-3 times before presenting!

Good luck! 🍀
