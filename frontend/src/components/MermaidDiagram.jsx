import React, { useEffect, useRef } from 'react';
import mermaid from 'mermaid';

mermaid.initialize({
  startOnLoad: true,
  theme: 'default',
  securityLevel: 'loose',
  flowchart: {
    useMaxWidth: true,
    htmlLabels: true,
    curve: 'basis'
  }
});

const MermaidDiagram = ({ chart }) => {
  const elementRef = useRef(null);
  const [svg, setSvg] = React.useState('');
  const [error, setError] = React.useState(null);

  useEffect(() => {
    if (chart && elementRef.current) {
      const renderDiagram = async () => {
        try {
          const id = `mermaid-${Math.random().toString(36).substr(2, 9)}`;
          const { svg } = await mermaid.render(id, chart);
          setSvg(svg);
          setError(null);
        } catch (err) {
          console.error('Mermaid rendering error:', err);
          setError('Failed to render diagram');
        }
      };

      renderDiagram();
    }
  }, [chart]);

  if (error) {
    return (
      <div className="text-red-600 p-4 bg-red-50 rounded">
        {error}
      </div>
    );
  }

  return (
    <div 
      ref={elementRef}
      className="mermaid-diagram flex justify-center items-center"
      dangerouslySetInnerHTML={{ __html: svg }}
    />
  );
};

export default MermaidDiagram;
