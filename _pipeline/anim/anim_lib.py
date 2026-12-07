# self-made SVG/CSS animations for science slides. Each: (svg_html, seconds)
# CSS keyframes, animation-fill-mode: forwards  -> seekable with Web Animations API
def _wrap(inner, w=560, h=420):
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'

ICE_MELT = _wrap('''
<style>
.ice{transform-box:fill-box;transform-origin:50% 100%;animation:iceShrink 6s ease-in forwards}
.ice2{transform-box:fill-box;transform-origin:50% 100%;animation:iceShrink2 6s ease-in forwards}
@keyframes iceShrink{0%{transform:translateY(0) scale(1);opacity:1}70%{opacity:.9}100%{transform:translateY(46px) scale(.05);opacity:0}}
@keyframes iceShrink2{0%{transform:translateY(0) scale(1) rotate(-6deg);opacity:1}100%{transform:translateY(40px) scale(.04) rotate(-6deg);opacity:0}}
.lvl{transform-box:fill-box;transform-origin:50% 100%;animation:lvl 6s linear forwards}
@keyframes lvl{0%{transform:scaleY(1)}100%{transform:scaleY(1.17)}}
.d1,.d2,.d3{animation:drip 1.6s ease-in infinite;opacity:0}
.d2{animation-delay:.5s}.d3{animation-delay:1s}
@keyframes drip{0%{transform:translateY(0);opacity:0}15%{opacity:.9}90%{opacity:.9}100%{transform:translateY(40px);opacity:0}}
.cold{animation:coldF 6s linear forwards}@keyframes coldF{0%{opacity:.9}100%{opacity:0}}
.warm{animation:warmF 6s linear forwards;opacity:0}@keyframes warmF{0%{opacity:0}100%{opacity:.9}}
.lblS{animation:lS 6s forwards}@keyframes lS{0%,45%{opacity:1}60%,100%{opacity:0}}
.lblL{animation:lL 6s forwards;opacity:0}@keyframes lL{0%,45%{opacity:0}60%,100%{opacity:1}}
</style>
<ellipse cx="280" cy="396" rx="150" ry="10" fill="#000" opacity=".08"/>
<clipPath id="bk"><path d="M150 90 L150 340 Q150 372 182 372 L378 372 Q410 372 410 340 L410 90 Z"/></clipPath>
<g clip-path="url(#bk)">
  <rect class="lvl" x="150" y="190" width="260" height="190" fill="#5aa9e6" opacity=".55"/>
  <rect x="150" y="190" width="260" height="8" fill="#8cc8f5" opacity=".6"/>
</g>
<g>
  <rect class="ice" x="195" y="165" width="92" height="78" rx="14" fill="#e4f4ff" stroke="#9ed4f3" stroke-width="4"/>
  <rect class="ice2" x="290" y="178" width="80" height="68" rx="13" fill="#d8eefc" stroke="#9ed4f3" stroke-width="4"/>
</g>
<g fill="#6cb8ee"><path class="d1" d="M222 250 q-7 12 0 18 q7 -6 0 -18z"/><path class="d2" d="M330 252 q-7 12 0 18 q7 -6 0 -18z"/><path class="d3" d="M262 250 q-7 12 0 18 q7 -6 0 -18z"/></g>
<path d="M150 90 L150 340 Q150 372 182 372 L378 372 Q410 372 410 340 L410 90" fill="none" stroke="#6b7f99" stroke-width="7" stroke-linecap="round"/>
<g stroke="#6b7f99" stroke-width="4" stroke-linecap="round"><line x1="410" y1="130" x2="388" y2="130"/><line x1="410" y1="180" x2="396" y2="180"/><line x1="410" y1="230" x2="388" y2="230"/><line x1="410" y1="280" x2="396" y2="280"/></g>
<g class="warm"><circle cx="76" cy="150" r="34" fill="#ffb347"/><g stroke="#ffb347" stroke-width="6" stroke-linecap="round"><line x1="76" y1="96" x2="76" y2="84"/><line x1="76" y1="204" x2="76" y2="216"/><line x1="22" y1="150" x2="10" y2="150"/><line x1="130" y1="150" x2="142" y2="150"/><line x1="38" y1="112" x2="30" y2="104"/><line x1="114" y1="188" x2="122" y2="196"/><line x1="38" y1="188" x2="30" y2="196"/><line x1="114" y1="112" x2="122" y2="104"/></g></g>
<g class="cold"><circle cx="76" cy="150" r="34" fill="#9ed4f3"/></g>
''')

PAPER_BURN = _wrap('''
<style>
.char{transform-box:fill-box;transform-origin:50% 100%;animation:ch 6s linear forwards;transform:scaleY(0)}
@keyframes ch{0%{transform:scaleY(0)}100%{transform:scaleY(.8)}}
.flm{animation:fm 6s linear forwards}
@keyframes fm{0%{transform:translateY(0)}100%{transform:translateY(-208px)}}
.fl{transform-box:fill-box;transform-origin:50% 100%;animation:fl .45s ease-in-out infinite alternate}
.fl2{animation-duration:.33s}.fl3{animation-duration:.57s}
@keyframes fl{0%{transform:scale(1,.9) skewX(-5deg)}100%{transform:scale(1.1,1.2) skewX(5deg)}}
.sm{animation:sm 2.4s ease-out infinite;opacity:0}.sm2{animation-delay:.8s}.sm3{animation-delay:1.6s}
@keyframes sm{0%{transform:translateY(0) scale(.6);opacity:0}25%{opacity:.5}100%{transform:translateY(-110px) scale(1.7);opacity:0}}
.ashp{animation:ash 6s linear forwards;opacity:0}@keyframes ash{0%,60%{opacity:0}100%{opacity:1}}
</style>
<ellipse cx="280" cy="392" rx="170" ry="10" fill="#000" opacity=".08"/>
<rect x="170" y="110" width="220" height="270" rx="6" fill="#fffdf5" stroke="#c9b48a" stroke-width="3"/>
<g stroke="#cdbf9f" stroke-width="3" opacity=".8"><line x1="195" y1="150" x2="365" y2="150"/><line x1="195" y1="185" x2="365" y2="185"/><line x1="195" y1="220" x2="330" y2="220"/><line x1="195" y1="255" x2="365" y2="255"/><line x1="195" y1="290" x2="320" y2="290"/></g>
<rect class="char" x="170" y="110" width="220" height="270" rx="6" fill="#2d2622"/>
<g class="flm">
 <g class="fl"><path d="M200 380 C170 340 190 315 205 295 C208 320 222 322 228 300 C242 325 238 355 215 380Z" fill="#ff7a1a"/></g>
 <g class="fl fl2"><path d="M250 380 C225 335 250 305 268 270 C276 305 296 310 300 285 C322 320 312 355 292 380Z" fill="#ff8f26"/></g>
 <g class="fl fl3"><path d="M312 380 C295 345 315 322 330 300 C336 322 350 326 356 308 C372 335 366 362 346 380Z" fill="#ff7a1a"/></g>
 <g class="fl fl2"><path d="M262 380 C250 352 268 335 280 318 C286 338 298 340 301 326 C312 348 306 366 296 380Z" fill="#ffd33d"/></g>
</g>
<g class="sm"><circle cx="270" cy="95" r="20" fill="#8a8f99"/></g><g class="sm sm2"><circle cx="305" cy="85" r="16" fill="#9aa0aa"/></g><g class="sm sm3"><circle cx="245" cy="80" r="14" fill="#8a8f99"/></g>
<g class="ashp"><ellipse cx="280" cy="376" rx="100" ry="10" fill="#3a3530"/><circle cx="215" cy="366" r="9" fill="#4a443e"/><circle cx="330" cy="368" r="8" fill="#4a443e"/></g>
''')

ANIMS = {"ice_melt": (ICE_MELT, 6.0), "paper_burn": (PAPER_BURN, 6.0)}
