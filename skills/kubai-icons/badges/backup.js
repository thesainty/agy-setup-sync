import { defineBadge, at, f, arcArrow } from '../packages/core/src/kit.js';
import { disc, pop, INK, INKS } from './_disc.js';

// sync's arrow as one 290° arc, drawn clockwise and mirrored so it turns anticlockwise: open at
// the upper left, the head on the upper end of the opening.
const A = arcArrow(10, 300, 2.4, 1.5, 1.8);
export default defineBadge({
  name: 'backup',
  zh: '备份',
  tone: '#0891B2',
  tags: ['backup', 'restore', 'history', 'revert', 'recover'],
  // The arrow turns back a full revolution on hover.
  svg: (u) => disc(u, `<g data-n="kbM"><g transform="scale(-1 1)"><path d="${A.arc}" fill="none" stroke-width="1.6" stroke-linecap="round" ${INKS}/><path d="${A.head}" ${INK}/></g></g>`),
  target: (h) => ({ s: h ? 1.14 : 1, r: h ? -360 : 0 }),
  draw(p, E) { at(E.kbG, { transform: pop(p.s) }); at(E.kbM, { transform: `rotate(${f(p.r)})` }); }
});
