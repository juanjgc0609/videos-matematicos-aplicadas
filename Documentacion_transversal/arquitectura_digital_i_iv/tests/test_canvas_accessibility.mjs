import fs from 'node:fs';
import path from 'node:path';

const courses = [
  'Matematicas_Aplicadas_I',
  'Matematicas_Aplicadas_II',
  'Matematicas_Aplicadas_III',
  'Matematicas_Aplicadas_IV',
];
let count = 0;
const failures = [];
for (const course of courses) {
  const dir = path.join(course, '02_Recursos_digitales/Simuladores_y_herramientas');
  for (const file of fs.readdirSync(dir).filter((name) => name.endsWith('.html'))) {
    const html = fs.readFileSync(path.join(dir, file), 'utf8');
    for (const [tag] of html.matchAll(/<canvas\b[^>]*>/gi)) {
      count += 1;
      const target = tag.match(/aria-describedby="([^"]+)"/i)?.[1];
      const valid = /role="img"/i.test(tag)
        && /aria-label="[^"]+"/i.test(tag)
        && target
        && target.split(/\s+/).every((id) => new RegExp(`id="${id.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}"`, 'i').test(html));
      if (!valid) failures.push(`${course}/${file}: ${tag}`);
    }
  }
}
if (failures.length) throw new Error(failures.join('\n'));
console.log(`Canvas accessibility structural audit PASS; ${count} canvases have an accessible name and an existing description.`);
