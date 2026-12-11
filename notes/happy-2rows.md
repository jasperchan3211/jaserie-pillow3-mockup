# Happy sleepers: 2 auto-scrolling photo rows (port to WordPress)

Prototype: https://jasperchan3211.github.io/jaserie-pillow3-mockup/ (section `#happy`). Source of truth: `template.html` (built to `index.html` by `build.py`).

## Assets (all new in this change, `assets/`)
16 tiles, 360x450 (4:5) webp, 4 to 16 KB each, about 156 KB in total. Row 1 = hp01..hp08, row 2 = hp09..hp16.

| file | person | note |
|---|---|---|
| assets/hp01.webp | A | Chinese woman, thumbs up (v01@34) |
| assets/hp02.webp | G | tudong, asleep (v07) |
| assets/hp03.webp | C | Chinese woman asleep (v11@36) |
| assets/hp04.webp | F | Chinese woman holding pillow (photo) |
| assets/hp05.webp | D | Chinese woman asleep (v17@22) |
| assets/hp06.webp | I | tudong, hugging pillow (photo) |
| assets/hp07.webp | B | Chinese woman asleep (v03@19.4) |
| assets/hp08.webp | E | Chinese woman side-lying (w06@28) |
| assets/hp09.webp | B | (v03@18.8) |
| assets/hp10.webp | A | eyes closed (v01@32) |
| assets/hp11.webp | D | (v17@20.5) |
| assets/hp12.webp | H | tudong, holding pillow (photo) |
| assets/hp13.webp | E | on her back (w06@30) |
| assets/hp14.webp | F | hugging pillow (photo) |
| assets/hp15.webp | C | (v11@41) |
| assets/hp16.webp | J | tudong, smiling (v02@60) |

Removed: assets/happy1.webp .. happy6.webp (replaced by hp01..hp16). Also used by the "seen" faces link in the hero: hp01, hp03, hp08, hp07.
Ten distinct people (A,B,C,D,E,F = Chinese, shown twice each; G,H,I,J = tudong, once each). Tudong = 4/16 = 25%. No person twice in a row, none twice in the same column across rows.
Unchanged but fixed: the alt text of the `ugcv2` video card now says "Woman" (was wrongly "Man").

## CSS (inside `<style>`)
```css
/* happy users strip */
.happy{padding:56px 0 52px;text-align:center;overflow:hidden}
.happy h2{max-width:700px;margin:8px auto 10px;text-wrap:balance}
.happy .sub{max-width:520px;margin:0 auto}
.hwrap{margin-top:28px;display:flex;flex-direction:column;gap:10px}
.hs{display:flex;gap:10px;overflow-x:auto;scrollbar-width:none;padding:2px 18px;text-align:left}
.hs::-webkit-scrollbar{display:none}
.hp{flex:0 0 calc((100vw - 18px - 30px)/3.5);aspect-ratio:4/5;border-radius:12px;overflow:hidden;background:#e9edf5}
.hp img{width:100%;height:100%;object-fit:cover;display:block}
```
Desktop media query (min-width block), add:
```css
 .hs{padding-left:max(18px,calc((100vw - 1120px)/2 + 18px))}
 .hp{flex:0 0 156px}
```

## HTML (replaces the old `<section id="happy">`)
```html
<section class="happy" id="happy">
 <div class="wrap">
  <p class="eb">4.9 out of 5 from 326 reviews</p>
  <h2>Happy sleepers on Pillow 3.0</h2>
  <p class="sub">A few of the people who sleep on the light blue pillow.</p>
 </div>
 <div class="hwrap"><div class="hs" id="hs" role="group" aria-label="Happy sleepers, row 1"><figure class="hp"><img src="assets/hp01.webp" alt="Woman smiling with a thumbs up, light blue pillow behind her" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/hp02.webp" alt="Woman in a tudong asleep on the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/hp03.webp" alt="Woman asleep on her side on the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/hp04.webp" alt="Woman smiling as she holds up the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/hp05.webp" alt="Woman asleep with her head on the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/hp06.webp" alt="Woman in a tudong hugging the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/hp07.webp" alt="Woman asleep on the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/hp08.webp" alt="Woman sleeping on her side on the light blue pillow" loading="lazy" width="360" height="450"></figure></div><div class="hs" id="hs2" role="group" aria-label="Happy sleepers, row 2"><figure class="hp"><img src="assets/hp09.webp" alt="Woman resting with her cheek on the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/hp10.webp" alt="Woman with her eyes closed, the light blue pillow behind her" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/hp11.webp" alt="Woman asleep on her back on the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/hp12.webp" alt="Woman in a tudong smiling as she holds the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/hp13.webp" alt="Woman lying on her back on the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/hp14.webp" alt="Woman smiling as she hugs the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/hp15.webp" alt="Woman looking aside next to the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/hp16.webp" alt="Woman in a tudong smiling as she rests on the light blue pillow" loading="lazy" width="360" height="450"></figure></div></div>
 <div class="wrap">
  <p class="note">Pillow shown with the Cool Comfort pillowcase.</p>
  <a class="cta" href="https://jaserie.com/product/jaserie-pillow/">Add to cart <small>RM258</small></a>
 </div>
</section>
```

## JS (end of body, existing auto-scroll with the new ids; row `hs2` starts at the far end and drifts left at 24 px/s, others 28 px/s right)
```html
<script>(function(){
var SPEED=28; /* px per second: slow drift */
['ugcrow','hs','hs2','reels'].forEach(function(id){var r=document.getElementById(id);if(!r)return;
 var rev=(id==='hs2'),started=false,SP=rev?24:SPEED;
 if(getComputedStyle(r).overflowX!=='auto')r=r.querySelector('.vcs')||r;
 r.style.scrollSnapType='none';
 var hold=0,inview=false,pos=r.scrollLeft,dir=1,last=0;
 function stop(){hold=performance.now()+5000}
 ['touchstart','pointerdown','wheel','mouseenter'].forEach(function(e){r.addEventListener(e,stop,{passive:true})});
 r.addEventListener('scroll',function(){if(performance.now()<hold)pos=r.scrollLeft});
 new IntersectionObserver(function(e){inview=e[0].isIntersecting},{threshold:.2}).observe(r);
 function tick(t){var dt=last?Math.min(t-last,100)/1000:0;last=t;
  var max=r.scrollWidth-r.clientWidth;
  if(rev&&!started&&max>4){started=true;pos=max;dir=-1;r.scrollLeft=pos}
  if(inview&&t>hold&&max>4&&!document.hidden){pos+=dir*SP*dt;
   if(pos>=max){pos=max;dir=-1}else if(pos<=0){pos=0;dir=1}
   r.scrollLeft=pos}
  requestAnimationFrame(tick)}
 requestAnimationFrame(tick);
});})();</script>
```
The old arrow buttons (`#hprev`, `#hnext`) and their `arrows(...)` call were removed. Rows are still swipeable; a touch or hover pauses drift for 5 s.

## Porting notes
- Keep the `id`s `hs`/`hs2` or update the id list in the JS array.
- Tile width on phones = `(100vw - 18px - 30px) / 3.5`; desktop = 156px.
- Keep `loading="lazy"` and the width/height attributes (no layout shift).
- Do not add names or handles to alt text or captions.
