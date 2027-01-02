# Visual asset and depth pass — 2 January 2027

## Why this pass exists
The NOVA-inspired dashboard was still reading as a flat composition: most of the visible imagery was CSS geometry, cards had uniform fills, and the hero planet did not have enough surrounding photographic context. This pass adds layered imagery, material texture, atmospheric lighting and a distinct visual gallery while retaining the static-site architecture.

## Changes
- Reworked the page backdrop into a layered deep-space field with nebula photography, radial light, star-like atmosphere and subtle grain.
- Added photographic context behind the hero planet, with an atmospheric vignette, stronger rim lighting, cloud treatment and slow restrained orbital motion.
- Added photographic image treatments to the fleet, mission, scan and workstream panels rather than relying exclusively on flat CSS illustrations.
- Added a three-panel visual field-note gallery for planetary systems, research and engineering.
- Increased panel depth using translucent gradients, fine grain, inset highlights, stronger shadows and more nuanced borders.
- Added visible source credits in the footer.

## Asset sources
- NASA Blue Marble / Visible Earth: https://science.nasa.gov/resource/blue-marble/
- NASA Earth image collection: https://images.nasa.gov/
- Existing NASA Visible Earth equirectangular Earth texture: https://eoimages.gsfc.nasa.gov/images/imagerecords/74000/74192/world.topo.bathy.200412.3x5400x2700.jpg
- Unsplash image endpoints used for photographic atmosphere and panel imagery:
  - https://images.unsplash.com/photo-1446776811953-b23d57bd21aa
  - https://images.unsplash.com/photo-1462331940025-496dfbfc7564
  - https://images.unsplash.com/photo-1517976487492-5750f3195933
  - https://images.unsplash.com/photo-1451187580459-43490279c0fa
  - https://images.unsplash.com/photo-1534088568595-a066f410bcda
  - https://images.unsplash.com/photo-1457364887197-9150188c107b
- NASA image metadata and original Blue Marble credit are documented on the NASA Blue Marble page. Unsplash image URLs are hotlinked and optimized through its image CDN; they are not vendored into the repository.

## Performance and accessibility notes
- Image endpoints request bounded widths and JPEG quality to reduce transfer size.
- The page remains static; no WebGL, third-party 3D runtime or client-side framework was added.
- Decorative imagery remains CSS background content; semantic page copy and navigation remain HTML.
- Reduced-motion preferences continue to disable motion.
- The remote image host dependency means imagery requires network access. If the CDN or source changes, the CSS gradients remain as fallbacks but photographic panels may lose their images.
- Browser visual regression and image-fetch verification must be recorded separately from CI and Vercel deployment status.
