/* Funciones comunes; cada simulador conserva su modelo y sus controles propios. */
(() => {
  const syncOutputs = () => {
    document.querySelectorAll('input[type="range"]').forEach((input) => {
      const output = document.querySelector(`output[for="${CSS.escape(input.id)}"]`);
      if (output && output.dataset.bound !== 'true') {
        const update = () => { output.value = input.value; output.textContent = input.value; };
        input.addEventListener('input', update); update(); output.dataset.bound = 'true';
      }
    });
  };
  window.SimuladoresMA = Object.freeze({
    formatNumber(value, digits = 4) { return Number(value).toLocaleString('es-CO', { maximumFractionDigits: digits }); },
    typeset(target = document.body) { if (window.MathJax?.typesetPromise) window.MathJax.typesetPromise([target]); },
    syncOutputs
  });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', syncOutputs); else syncOutputs();
})();
