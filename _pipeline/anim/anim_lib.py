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

BUBBLES = _wrap('''
<style>
.bb{animation:bb 2.4s ease-in infinite;opacity:0}
.b2{animation-delay:.4s}.b3{animation-delay:.8s}.b4{animation-delay:1.2s}.b5{animation-delay:1.6s}.b6{animation-delay:2s}
@keyframes bb{0%{transform:translateY(0) scale(.5);opacity:0}15%{opacity:.9}100%{transform:translateY(-190px) scale(1.2);opacity:0}}
.zn{transform-box:fill-box;transform-origin:50% 0%;animation:zn 6s linear forwards}@keyframes zn{0%{transform:scaleY(1)}100%{transform:scaleY(.55)}}
.liq{animation:lq 6s linear forwards}@keyframes lq{0%{fill:#bfe3f7}100%{fill:#d8f0e3}}
</style>
<ellipse cx="280" cy="396" rx="150" ry="10" fill="#000" opacity=".08"/>
<clipPath id="tb"><path d="M170 90 L170 335 Q170 370 205 370 L355 370 Q390 370 390 335 L390 90 Z"/></clipPath>
<g clip-path="url(#tb)"><rect class="liq" x="170" y="170" width="220" height="210" opacity=".75"/>
 <rect class="zn" x="255" y="230" width="50" height="120" rx="6" fill="#9aa3ad"/>
 <g fill="#ffffff" stroke="#9ed4f3" stroke-width="2"><circle class="bb" cx="225" cy="330" r="9"/><circle class="bb b2" cx="318" cy="340" r="8"/><circle class="bb b3" cx="270" cy="345" r="10"/><circle class="bb b4" cx="345" cy="320" r="7"/><circle class="bb b5" cx="200" cy="300" r="7"/><circle class="bb b6" cx="290" cy="320" r="9"/></g></g>
<path d="M170 90 L170 335 Q170 370 205 370 L355 370 Q390 370 390 335 L390 90" fill="none" stroke="#6b7f99" stroke-width="7" stroke-linecap="round"/>
<text x="280" y="60" text-anchor="middle" font-size="26" fill="#44536e">H₂ गैस ↑</text>
''')

COLOR_CHANGE = _wrap('''
<style>
.dr{animation:dr 1.2s ease-in infinite;opacity:0}
@keyframes dr{0%{transform:translateY(0);opacity:0}20%{opacity:1}100%{transform:translateY(70px);opacity:0}}
.liq{animation:cc 6s linear forwards}@keyframes cc{0%{fill:#ec4899}55%{fill:#f6b3d3}100%{fill:#eef7ff}}
.ph{transform-box:fill-box;transform-origin:50% 100%;animation:phm 6s linear forwards}@keyframes phm{0%{transform:scaleY(1)}100%{transform:scaleY(1)}}
.l1{animation:l1 6s forwards}@keyframes l1{0%,50%{opacity:1}65%,100%{opacity:0}}
.l2{animation:l2 6s forwards;opacity:0}@keyframes l2{0%,50%{opacity:0}65%,100%{opacity:1}}
</style>
<ellipse cx="280" cy="396" rx="150" ry="10" fill="#000" opacity=".08"/>
<g transform="translate(250,30)"><rect x="-10" y="0" width="20" height="60" rx="8" fill="#c7d5e6" stroke="#6b7f99" stroke-width="4"/><path d="M-6 60 L0 80 L6 60Z" fill="#6b7f99"/><circle class="dr" cx="0" cy="92" r="6" fill="#7bb8e8"/></g>
<clipPath id="fl"><path d="M230 170 L190 330 Q184 372 226 372 L334 372 Q376 372 370 330 L330 170 Z"/></clipPath>
<g clip-path="url(#fl)"><rect class="liq" x="170" y="210" width="220" height="180" opacity=".9"/></g>
<path d="M230 150 L230 170 L190 330 Q184 372 226 372 L334 372 Q376 372 370 330 L330 170 L330 150" fill="none" stroke="#6b7f99" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<text class="l1" x="280" y="418" text-anchor="middle" font-size="25" fill="#c0267a">क्षार (गुलाबी)</text>
<text class="l2" x="280" y="418" text-anchor="middle" font-size="25" fill="#3d6f9e">उदासीन (रंगहीन)</text>
''')

RUST = _wrap('''
<style>
.rs{animation:rs 6s linear forwards}@keyframes rs{0%{fill:#aeb6bf}40%{fill:#b88a64}100%{fill:#8e4a24}}
.rs2{animation:rs2 6s linear forwards;opacity:0}@keyframes rs2{0%,20%{opacity:0}100%{opacity:.9}}
.dp{animation:dp 3s ease-in infinite;opacity:0}.dp2{animation-delay:1s}.dp3{animation-delay:2s}
@keyframes dp{0%{transform:translateY(0);opacity:0}20%{opacity:.9}100%{transform:translateY(120px);opacity:0}}
</style>
<ellipse cx="280" cy="396" rx="150" ry="10" fill="#000" opacity=".08"/>
<g fill="#6cb8ee"><path class="dp" d="M200 60 q-8 14 0 22 q8 -8 0 -22z"/><path class="dp dp2" d="M280 50 q-8 14 0 22 q8 -8 0 -22z"/><path class="dp dp3" d="M350 60 q-8 14 0 22 q8 -8 0 -22z"/></g>
<g transform="rotate(-12 280 250)"><rect class="rs" x="130" y="232" width="300" height="34" rx="6" stroke="#6b7f99" stroke-width="3"/>
 <g class="rs2" fill="#a6512a"><circle cx="190" cy="240" r="9"/><circle cx="250" cy="258" r="11"/><circle cx="310" cy="240" r="10"/><circle cx="370" cy="256" r="9"/><circle cx="410" cy="242" r="7"/></g>
 <path d="M130 232 L100 249 L130 266Z" fill="#8f98a3" stroke="#6b7f99" stroke-width="3"/></g>
<text x="280" y="360" text-anchor="middle" font-size="26" fill="#44536e">लोहा + ऑक्सीजन + नमी → जंग</text>
''')

EVAPORATE = _wrap('''
<style>
.lvl{transform-box:fill-box;transform-origin:50% 100%;animation:ev 6s linear forwards}@keyframes ev{0%{transform:scaleY(1)}100%{transform:scaleY(.35)}}
.vp{animation:vp 2.6s ease-out infinite;opacity:0}.v2{animation-delay:.9s}.v3{animation-delay:1.8s}
@keyframes vp{0%{transform:translateY(0) scale(.7);opacity:0}25%{opacity:.7}100%{transform:translateY(-150px) scale(1.3);opacity:0}}
</style>
<ellipse cx="280" cy="396" rx="150" ry="10" fill="#000" opacity=".08"/>
<circle cx="90" cy="80" r="36" fill="#ffb347"/><g stroke="#ffb347" stroke-width="6" stroke-linecap="round"><line x1="90" y1="26" x2="90" y2="14"/><line x1="90" y1="134" x2="90" y2="146"/><line x1="36" y1="80" x2="24" y2="80"/><line x1="144" y1="80" x2="156" y2="80"/><line x1="52" y1="42" x2="44" y2="34"/><line x1="128" y1="118" x2="136" y2="126"/></g>
<clipPath id="bw"><path d="M160 180 L160 330 Q160 372 202 372 L358 372 Q400 372 400 330 L400 180 Z"/></clipPath>
<g clip-path="url(#bw)"><rect class="lvl" x="160" y="215" width="240" height="170" fill="#5aa9e6" opacity=".6"/></g>
<path d="M160 180 L160 330 Q160 372 202 372 L358 372 Q400 372 400 330 L400 180" fill="none" stroke="#6b7f99" stroke-width="7" stroke-linecap="round"/>
<g fill="none" stroke="#8cc8f5" stroke-width="6" stroke-linecap="round"><path class="vp" d="M220 190 q-14 -20 0 -40 q14 -20 0 -40"/><path class="vp v2" d="M280 190 q-14 -20 0 -40 q14 -20 0 -40"/><path class="vp v3" d="M340 190 q-14 -20 0 -40 q14 -20 0 -40"/></g>
<text x="280" y="418" text-anchor="middle" font-size="25" fill="#44536e">द्रव → वाष्प (भाप)</text>
''')

ANIMS = {"ice_melt": (ICE_MELT, 6.0), "paper_burn": (PAPER_BURN, 6.0), "bubbles": (BUBBLES, 6.0), "color_change": (COLOR_CHANGE, 6.0), "rust": (RUST, 6.0), "evaporate": (EVAPORATE, 6.0)}
