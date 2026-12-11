# Happy sleepers: 2 auto-scrolling photo rows, no shared faces (port to WordPress)

Prototype: https://jasperchan3211.github.io/jaserie-pillow3-mockup/ (section `#happy`). Source of truth: `template.html` (built to `index.html` by `build.py`).

## Rule that makes it safe
The two rows use two DISJOINT sets of people, so nobody can be visible in both rows at any scroll position.
- Row 1 (ps01..ps08): persons A, B, C (2 shots each) + H, G (tudong, 1 shot each).
- Row 2 (ps09..ps16): persons D, E, F (2 shots each) + J, I (tudong, 1 shot each).
- Inside a row a person's 2 shots are 5 tiles apart (positions 1/6, 2/7, 3/8), so they never share the screen (phone ~3.8 tiles, desktop ~4.6).
- Tudong 4 of 16 (25%). Ten distinct people.
- When adding tiles: a new person goes in exactly one row; never put a person in both rows.

## Assets (`assets/ps01..ps16.webp`)
New file names on purpose: the earlier `hp*` names had been reused for different images, which would show stale cached photos. Old `hp01..hp16.webp` deleted. 360x450 (4:5) webp, 4 to 16 KB each, ~156 KB total.

| file | row | who |
|---|---|---|
| assets/ps01.webp | 1 | B (Chinese) shot 1 |
| assets/ps02.webp | 1 | A (Chinese) thumbs up |
| assets/ps03.webp | 1 | C (Chinese) asleep, floral pyjamas |
| assets/ps04.webp | 1 | H tudong, white, holding pillow |
| assets/ps05.webp | 1 | G tudong, grey, asleep |
| assets/ps06.webp | 1 | B shot 2 |
| assets/ps07.webp | 1 | A shot 2 (eyes closed) |
| assets/ps08.webp | 1 | C shot 2 (looking aside) |
| assets/ps09.webp | 2 | E (Chinese) side-lying, blue tee |
| assets/ps10.webp | 2 | F (Chinese) navy scrubs with box |
| assets/ps11.webp | 2 | D (Chinese) asleep, pink pyjamas |
| assets/ps12.webp | 2 | J tudong, pink, smiling |
| assets/ps13.webp | 2 | I tudong, maroon, hugging pillow |
| assets/ps14.webp | 2 | E shot 2 (on her back) |
| assets/ps15.webp | 2 | F shot 2 |
| assets/ps16.webp | 2 | D shot 2 |

The hero "seen" faces link uses ps02, ps03, ps09, ps01.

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
 .hwrap{max-width:1120px;margin-left:auto;margin-right:auto}
 .hs{padding-left:0;padding-right:0;-webkit-mask-image:linear-gradient(90deg,transparent,#000 28px,#000 calc(100% - 28px),transparent);mask-image:linear-gradient(90deg,transparent,#000 28px,#000 calc(100% - 28px),transparent)}
 .hp{flex:0 0 232px}
```
Desktop tiles are 232px and rows are clipped to the 1120px container with a soft edge mask (~4.6 tiles visible). Phone tiles are `(100vw - 48px) / 3.5`.

## HTML (replaces the old `<section id="happy">`)
```html
<section class="happy" id="happy">
 <div class="wrap">
  <p class="eb">4.9 out of 5 from 326 reviews</p>
  <h2>Happy sleepers on Pillow 3.0</h2>
  <p class="sub">A few of the people who sleep on the light blue pillow.</p>
 </div>
 <div class="hwrap"><div class="hs" id="hs" role="group" aria-label="Happy sleepers, row 1"><figure class="hp"><img src="assets/ps01.webp" alt="Woman asleep on the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/ps02.webp" alt="Woman smiling with a thumbs up, light blue pillow behind her" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/ps03.webp" alt="Woman asleep on her side on the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/ps04.webp" alt="Woman in a tudong smiling as she holds the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/ps05.webp" alt="Woman in a tudong asleep on the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/ps06.webp" alt="Woman resting with her cheek on the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/ps07.webp" alt="Woman with her eyes closed, the light blue pillow behind her" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/ps08.webp" alt="Woman looking aside next to the light blue pillow" loading="lazy" width="360" height="450"></figure></div><div class="hs" id="hs2" role="group" aria-label="Happy sleepers, row 2"><figure class="hp"><img src="assets/ps09.webp" alt="Woman sleeping on her side on the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/ps10.webp" alt="Woman smiling as she holds up the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/ps11.webp" alt="Woman asleep with her head on the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/ps12.webp" alt="Woman in a tudong smiling as she rests on the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/ps13.webp" alt="Woman in a tudong hugging the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/ps14.webp" alt="Woman lying on her back on the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/ps15.webp" alt="Woman smiling as she hugs the light blue pillow" loading="lazy" width="360" height="450"></figure><figure class="hp"><img src="assets/ps16.webp" alt="Woman asleep on her back on the light blue pillow" loading="lazy" width="360" height="450"></figure></div></div>
 <div class="wrap">
  <p class="note">Pillow shown with the Cool Comfort pillowcase.</p>
  <a class="cta" href="https://jaserie.com/product/jaserie-pillow/">Add to cart <small>RM258</small></a>
 </div>
</section>
```

## JS (end of body; existing auto-scroll with the new ids. `hs2` starts at the far end and drifts left at 24 px/s, `hs` drifts right at 28 px/s)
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
Rows stay swipeable; touch or hover pauses drift for 5 s. No arrow buttons.

## Porting notes
- Keep ids `hs`/`hs2` or update the id list in the JS.
- Keep `loading="lazy"` and width/height attributes.
- No names or handles in alt text or captions.
- Use a new file name whenever an image changes (cache).
