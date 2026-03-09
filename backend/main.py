"""
DocuMind AI - Backend FastAPI Server
Analyzes source code and generates comprehensive documentation
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, List, Any
import ast
import json

app = FastAPI(title="DocuMind AI", version="1.0.0")

# CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CodeAnalysisRequest(BaseModel):
    language: str  # "python" or "javascript"
    code: str


class CodeAnalysisResponse(BaseModel):
    readme: str
    functions: List[Dict[str, Any]]
    architecture: str
    mermaid_diagram: str
    json_output: Dict[str, Any]


class PythonASTAnalyzer:
    """Analyzes Python code using AST module"""
    
    def __init__(self, code: str):
        self.code = code
        self.tree = None
        self.analysis = {
            "functions": [],
            "classes": [],
            "imports": [],
            "global_vars": [],
            "complexity": 0
        }
    
    def parse(self):
        """Parse code into AST"""
        try:
            self.tree = ast.parse(self.code)
            return True
        except SyntaxError as e:
            raise ValueError(f"Syntax error in code: {str(e)}")
    
    def analyze(self) -> Dict[str, Any]:
        """Extract all important information from AST"""
        if not self.tree:
            self.parse()
        
        for node in ast.walk(self.tree):
            if isinstance(node, ast.FunctionDef):
                self._analyze_function(node)
            elif isinstance(node, ast.ClassDef):
                self._analyze_class(node)
            elif isinstance(node, ast.Import) or isinstance(node, ast.ImportFrom):
                self._analyze_import(node)
            elif isinstance(node, ast.Assign) and self._is_global_scope(node):
                self._analyze_global_var(node)
        
        return self.analysis
    
    def _analyze_function(self, node: ast.FunctionDef):
        """Extract function details"""
        func_info = {
            "name": node.name,
            "type": "function",
            "args": [arg.arg for arg in node.args.args],
            "returns": self._get_return_type(node),
            "docstring": ast.get_docstring(node),
            "line_number": node.lineno,
            "is_async": isinstance(node, ast.AsyncFunctionDef),
            "decorators": [self._get_decorator_name(d) for d in node.decorator_list],
            "calls": self._extract_calls(node),
            "control_flow": self._analyze_control_flow(node),
            "complexity": self._calculate_complexity(node)
        }
        self.analysis["functions"].append(func_info)
    
    def _analyze_class(self, node: ast.ClassDef):
        """Extract class details"""
        methods = []
        attributes = []
        
        for item in node.body:
            if isinstance(item, ast.FunctionDef):
                methods.append({
                    "name": item.name,
                    "args": [arg.arg for arg in item.args.args],
                    "is_private": item.name.startswith("_"),
                    "is_static": any(d.id == "staticmethod" if isinstance(d, ast.Name) else False for d in item.decorator_list),
                    "docstring": ast.get_docstring(item)
                })
            elif isinstance(item, ast.Assign):
                for target in item.targets:
                    if isinstance(target, ast.Name):
                        attributes.append(target.id)
        
        class_info = {
            "name": node.name,
            "type": "class",
            "bases": [self._get_base_name(base) for base in node.bases],
            "methods": methods,
            "attributes": attributes,
            "docstring": ast.get_docstring(node),
            "line_number": node.lineno
        }
        self.analysis["classes"].append(class_info)
    
    def _analyze_import(self, node):
        """Extract import information"""
        if isinstance(node, ast.Import):
            for alias in node.names:
                self.analysis["imports"].append({
                    "module": alias.name,
                    "alias": alias.asname
                })
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            for alias in node.names:
                self.analysis["imports"].append({
                    "module": f"{module}.{alias.name}" if module else alias.name,
                    "alias": alias.asname,
                    "from": module
                })
    
    def _analyze_global_var(self, node: ast.Assign):
        """Extract global variable assignments"""
        for target in node.targets:
            if isinstance(target, ast.Name):
                self.analysis["global_vars"].append({
                    "name": target.id,
                    "line": node.lineno
                })
    
    def _extract_calls(self, node) -> List[str]:
        """Extract function calls within a function"""
        calls = []
        for child in ast.walk(node):
            if isinstance(child, ast.Call):
                if isinstance(child.func, ast.Name):
                    calls.append(child.func.id)
                elif isinstance(child.func, ast.Attribute):
                    calls.append(child.func.attr)
        return list(set(calls))
    
    def _analyze_control_flow(self, node) -> Dict[str, int]:
        """Count control flow structures"""
        flow = {
            "if_statements": 0,
            "for_loops": 0,
            "while_loops": 0,
            "try_except": 0,
            "with_statements": 0,
            "return_statements": 0
        }
        
        for child in ast.walk(node):
            if isinstance(child, ast.If):
                flow["if_statements"] += 1
            elif isinstance(child, ast.For):
                flow["for_loops"] += 1
            elif isinstance(child, ast.While):
                flow["while_loops"] += 1
            elif isinstance(child, ast.Try):
                flow["try_except"] += 1
            elif isinstance(child, ast.With):
                flow["with_statements"] += 1
            elif isinstance(child, ast.Return):
                flow["return_statements"] += 1
        
        return flow
    
    def _calculate_complexity(self, node) -> int:
        """Calculate cyclomatic complexity"""
        complexity = 1  # Base complexity
        
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.For, ast.While, ast.ExceptHandler)):
                complexity += 1
            elif isinstance(child, ast.BoolOp):
                complexity += len(child.values) - 1
        
        return complexity
    
    def _get_return_type(self, node: ast.FunctionDef) -> Optional[str]:
        """Extract return type annotation if present"""
        if node.returns:
            return ast.unparse(node.returns)
        return None
    
    def _get_decorator_name(self, decorator) -> str:
        """Extract decorator name"""
        if isinstance(decorator, ast.Name):
            return decorator.id
        elif isinstance(decorator, ast.Call):
            if isinstance(decorator.func, ast.Name):
                return decorator.func.id
        return "unknown"
    
    def _get_base_name(self, base) -> str:
        """Extract base class name"""
        if isinstance(base, ast.Name):
            return base.id
        elif isinstance(base, ast.Attribute):
            return base.attr
        return "unknown"
    
    def _is_global_scope(self, node) -> bool:
        """Check if node is in global scope"""
        # Simplified check - in real implementation, track scope depth
        return True


class AIDocGenerator:
    """Generates documentation using AI-style prompts"""
    
    def __init__(self, ast_data: Dict[str, Any], code: str, language: str):
        self.ast_data = ast_data
        self.code = code
        self.language = language
    
    def generate_readme(self) -> str:
        """Generate README.md content"""
        project_name = self._infer_project_name()
        
        readme = f"""# {project_name}

## Overview

{self._generate_overview()}

## Features

{self._generate_features()}

## Architecture

{self._generate_architecture_summary()}

## Code Structure

### Functions
{self._list_functions()}

### Classes
{self._list_classes()}

## Dependencies

{self._list_dependencies()}

## Usage

```python
{self._generate_usage_example()}
```

## Technical Details

- **Language**: {self.language.capitalize()}
- **Total Functions**: {len(self.ast_data.get('functions', []))}
- **Total Classes**: {len(self.ast_data.get('classes', []))}
- **Complexity**: {self._calculate_total_complexity()}

---
*Generated by DocuMind AI*
"""
        return readme
    
    def generate_function_docs(self) -> List[Dict[str, Any]]:
        """Generate detailed documentation for each function"""
        docs = []
        
        for func in self.ast_data.get("functions", []):
            doc = {
                "name": func["name"],
                "signature": self._generate_signature(func),
                "description": self._generate_function_description(func),
                "parameters": self._document_parameters(func),
                "returns": func.get("returns", "Not specified"),
                "complexity": func.get("complexity", 1),
                "usage_example": self._generate_function_usage(func),
                "called_by": [],  # Could be enhanced with call graph
                "calls": func.get("calls", [])
            }
            docs.append(doc)
        
        for cls in self.ast_data.get("classes", []):
            for method in cls.get("methods", []):
                doc = {
                    "name": f"{cls['name']}.{method['name']}",
                    "signature": f"def {method['name']}({', '.join(method['args'])})",
                    "description": method.get("docstring") or f"Method of {cls['name']} class",
                    "parameters": method.get("args", []),
                    "returns": "Not specified",
                    "complexity": 1,
                    "usage_example": f"{cls['name'].lower()}.{method['name']}()",
                    "called_by": [],
                    "calls": []
                }
                docs.append(doc)
        
        return docs
    
    def generate_architecture_doc(self) -> str:
        """Generate architecture explanation"""
        arch_doc = f"""# Architecture Overview

## System Design

{self._explain_design_pattern()}

## Data Flow

{self._explain_data_flow()}

## Component Breakdown

{self._explain_components()}

## Control Flow

{self._explain_control_flow()}

## Design Decisions

{self._explain_design_decisions()}

## Scalability Considerations

{self._explain_scalability()}
"""
        return arch_doc
    
    def generate_mermaid_diagram(self) -> str:
        """Generate Mermaid flowchart/diagram"""
        
        # Generate flowchart
        flowchart = "graph TD\n"
        flowchart += "    Start([Start]) --> Main\n"
        
        # Add functions
        for i, func in enumerate(self.ast_data.get("functions", [])):
            func_id = f"F{i}"
            flowchart += f"    {func_id}[{func['name']}]\n"
            
            if i == 0:
                flowchart += f"    Main --> {func_id}\n"
            
            # Add calls
            for call in func.get("calls", [])[:3]:  # Limit to 3 calls
                flowchart += f"    {func_id} --> C{i}_{call}[{call}]\n"
        
        # Add classes
        for i, cls in enumerate(self.ast_data.get("classes", [])):
            cls_id = f"C{i}"
            flowchart += f"    {cls_id}[{cls['name']}]:::classStyle\n"
            
            for j, method in enumerate(cls.get("methods", [])[:3]):
                flowchart += f"    {cls_id} --> M{i}_{j}[{method['name']}]\n"
        
        flowchart += "\n    classDef classStyle fill:#f9f,stroke:#333,stroke-width:2px\n"
        
        return flowchart
    
    def _infer_project_name(self) -> str:
        """Infer project name from code structure"""
        classes = self.ast_data.get("classes", [])
        if classes:
            return f"{classes[0]['name']} System"
        
        functions = self.ast_data.get("functions", [])
        if functions:
            return f"{functions[0]['name'].replace('_', ' ').title()} Module"
        
        return "Code Analysis Project"
    
    def _generate_overview(self) -> str:
        """Generate project overview"""
        num_functions = len(self.ast_data.get("functions", []))
        num_classes = len(self.ast_data.get("classes", []))
        
        if num_classes > 0:
            return f"This is a {self.language} project implementing {num_classes} class(es) with {num_functions} function(s). It demonstrates object-oriented design principles and modular code organization."
        else:
            return f"This is a {self.language} module containing {num_functions} function(s) that work together to provide specific functionality."
    
    def _generate_features(self) -> str:
        """Generate feature list"""
        features = []
        
        for func in self.ast_data.get("functions", []):
            if func.get("docstring"):
                features.append(f"- **{func['name']}**: {func['docstring'].split('.')[0]}")
            else:
                features.append(f"- **{func['name']}**: Implements {func['name'].replace('_', ' ')}")
        
        for cls in self.ast_data.get("classes", []):
            features.append(f"- **{cls['name']} Class**: Provides structured data and methods")
        
        return "\n".join(features[:5]) if features else "- Core functionality implementation"
    
    def _generate_architecture_summary(self) -> str:
        """Generate brief architecture description"""
        has_classes = len(self.ast_data.get("classes", [])) > 0
        has_async = any(f.get("is_async") for f in self.ast_data.get("functions", []))
        
        arch = []
        if has_classes:
            arch.append("- **Object-Oriented Design**: Uses classes for data encapsulation")
        if has_async:
            arch.append("- **Asynchronous Operations**: Implements async/await patterns")
        
        arch.append(f"- **Modular Functions**: {len(self.ast_data.get('functions', []))} independent functions")
        
        return "\n".join(arch)
    
    def _list_functions(self) -> str:
        """List all functions"""
        funcs = []
        for func in self.ast_data.get("functions", []):
            args = ", ".join(func.get("args", []))
            funcs.append(f"- `{func['name']}({args})` - Line {func.get('line_number', '?')}")
        
        return "\n".join(funcs) if funcs else "No standalone functions"
    
    def _list_classes(self) -> str:
        """List all classes"""
        classes = []
        for cls in self.ast_data.get("classes", []):
            methods = ", ".join([m["name"] for m in cls.get("methods", [])])
            classes.append(f"- `{cls['name']}` - Methods: {methods}")
        
        return "\n".join(classes) if classes else "No classes defined"
    
    def _list_dependencies(self) -> str:
        """List imported dependencies"""
        imports = self.ast_data.get("imports", [])
        if not imports:
            return "No external dependencies"
        
        deps = []
        seen = set()
        for imp in imports:
            module = imp.get("from") or imp.get("module", "").split(".")[0]
            if module and module not in seen:
                deps.append(f"- `{module}`")
                seen.add(module)
        
        return "\n".join(deps[:10])
    
    def _generate_usage_example(self) -> str:
        """Generate basic usage example"""
        functions = self.ast_data.get("functions", [])
        classes = self.ast_data.get("classes", [])
        
        if classes:
            cls = classes[0]
            return f"# Create instance\nobj = {cls['name']}()\n\n# Use methods\nobj.{cls['methods'][0]['name']}()" if cls.get("methods") else f"obj = {cls['name']}()"
        
        if functions:
            func = functions[0]
            args = ", ".join(["arg" + str(i) for i in range(len(func.get("args", [])))])
            return f"result = {func['name']}({args})"
        
        return "# Add your code here"
    
    def _calculate_total_complexity(self) -> str:
        """Calculate total code complexity"""
        total = sum(f.get("complexity", 1) for f in self.ast_data.get("functions", []))
        
        if total < 10:
            return "Low (Simple and maintainable)"
        elif total < 30:
            return "Medium (Moderately complex)"
        else:
            return "High (Consider refactoring)"
    
    def _generate_signature(self, func: Dict) -> str:
        """Generate function signature"""
        args = ", ".join(func.get("args", []))
        async_prefix = "async " if func.get("is_async") else ""
        return f"{async_prefix}def {func['name']}({args})"
    
    def _generate_function_description(self, func: Dict) -> str:
        """Generate AI-style description"""
        if func.get("docstring"):
            return func["docstring"]
        
        # Generate description based on analysis
        name = func["name"].replace("_", " ")
        calls = func.get("calls", [])
        complexity = func.get("complexity", 1)
        
        desc = f"This function {name}. "
        
        if calls:
            desc += f"It calls {', '.join(calls[:3])} to perform its operations. "
        
        if complexity > 5:
            desc += "This is a complex function with multiple conditional branches. "
        
        return desc
    
    def _document_parameters(self, func: Dict) -> List[str]:
        """Document function parameters"""
        return func.get("args", [])
    
    def _generate_function_usage(self, func: Dict) -> str:
        """Generate usage example for function"""
        args = ", ".join([f"{arg}=value" for arg in func.get("args", [])])
        return f"{func['name']}({args})"
    
    def _explain_design_pattern(self) -> str:
        """Explain the design pattern used"""
        has_classes = len(self.ast_data.get("classes", [])) > 0
        
        if has_classes:
            return "The code follows an **Object-Oriented** design pattern, using classes to encapsulate data and behavior. This promotes code reusability and maintainability."
        else:
            return "The code follows a **Functional** design pattern, using standalone functions to process data. This promotes simplicity and testability."
    
    def _explain_data_flow(self) -> str:
        """Explain how data flows through the system"""
        flow = "Data flows through the system as follows:\n\n"
        flow += "1. **Input**: Data enters through function parameters\n"
        flow += "2. **Processing**: Functions transform and manipulate data\n"
        flow += "3. **Output**: Results are returned to the caller\n"
        
        return flow
    
    def _explain_components(self) -> str:
        """Explain major components"""
        components = []
        
        for cls in self.ast_data.get("classes", []):
            components.append(f"### {cls['name']}\n{cls.get('docstring', 'Core class component')}\n")
        
        for func in self.ast_data.get("functions", [])[:5]:
            components.append(f"### {func['name']}\n{func.get('docstring', 'Helper function')}\n")
        
        return "\n".join(components)
    
    def _explain_control_flow(self) -> str:
        """Explain control flow patterns"""
        total_ifs = sum(f.get("control_flow", {}).get("if_statements", 0) for f in self.ast_data.get("functions", []))
        total_loops = sum(f.get("control_flow", {}).get("for_loops", 0) + f.get("control_flow", {}).get("while_loops", 0) for f in self.ast_data.get("functions", []))
        
        flow = f"The code contains {total_ifs} conditional statements and {total_loops} loops, "
        flow += "indicating moderate branching and iteration logic."
        
        return flow
    
    def _explain_design_decisions(self) -> str:
        """Explain key design decisions"""
        decisions = []
        
        if self.ast_data.get("classes"):
            decisions.append("- **Classes used** for structured data management and encapsulation")
        
        if any(f.get("is_async") for f in self.ast_data.get("functions", [])):
            decisions.append("- **Async functions** for non-blocking I/O operations")
        
        if not decisions:
            decisions.append("- **Simple functional approach** for clarity and ease of testing")
        
        return "\n".join(decisions)
    
    def _explain_scalability(self) -> str:
        """Explain scalability aspects"""
        return "The code is designed to be modular and extensible. Functions can be easily modified or extended without affecting other parts of the system."


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "online",
        "service": "DocuMind AI",
        "version": "1.0.0"
    }


@app.post("/analyze", response_model=CodeAnalysisResponse)
async def analyze_code(request: CodeAnalysisRequest):
    """
    Main endpoint to analyze code and generate documentation
    """
    try:
        if request.language.lower() == "python":
            # Parse Python code using AST
            analyzer = PythonASTAnalyzer(request.code)
            ast_data = analyzer.analyze()
            
            # Generate documentation using AI layer
            doc_generator = AIDocGenerator(ast_data, request.code, request.language)
            
            readme = doc_generator.generate_readme()
            functions = doc_generator.generate_function_docs()
            architecture = doc_generator.generate_architecture_doc()
            mermaid = doc_generator.generate_mermaid_diagram()
            
            return CodeAnalysisResponse(
                readme=readme,
                functions=functions,
                architecture=architecture,
                mermaid_diagram=mermaid,
                json_output=ast_data
            )
        
        elif request.language.lower() == "javascript":
            # Stub for JavaScript - can be implemented with js2py or similar
            return CodeAnalysisResponse(
                readme="# JavaScript Analysis\n\nJavaScript support coming soon!",
                functions=[],
                architecture="JavaScript parsing not yet implemented. Please use Python code for now.",
                mermaid_diagram="graph TD\n    A[JavaScript] --> B[Coming Soon]",
                json_output={"status": "not_implemented"}
            )
        
        else:
            raise HTTPException(status_code=400, detail="Unsupported language. Use 'python' or 'javascript'")
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
