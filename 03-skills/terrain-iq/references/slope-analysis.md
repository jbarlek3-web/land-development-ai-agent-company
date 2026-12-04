# Slope Analysis — Client-Side Raster Algorithm

Compute slope from AWS Terrarium elevation tiles entirely in the browser using an HTML canvas element.

## Algorithm Overview

1. Fetch a Terrarium PNG tile at zoom 14 covering the parcel centroid
2. Draw it to an offscreen canvas
3. Read pixel RGBA values for a 3×3 kernel around the target pixel
4. Decode elevation for each pixel using the Terrarium formula
5. Compute slope using the Horn (1981) gradient method
6. Classify slope into development impact categories

## Terrarium Elevation Decoding

```ts
function decodeTerrarium(r: number, g: number, b: number): number {
  return (r * 256 + g + b / 256) - 32768; // meters
}
```

## Tile Coordinate Calculation

```ts
function latLngToTile(lat: number, lng: number, zoom: number) {
  const n = Math.pow(2, zoom);
  const x = Math.floor((lng + 180) / 360 * n);
  const latRad = lat * Math.PI / 180;
  const y = Math.floor((1 - Math.log(Math.tan(latRad) + 1 / Math.cos(latRad)) / Math.PI) / 2 * n);
  return { x, y, z: zoom };
}

function pixelInTile(lat: number, lng: number, zoom: number, tileX: number, tileY: number) {
  const n = Math.pow(2, zoom);
  const px = Math.floor(((lng + 180) / 360 * n - tileX) * 256);
  const latRad = lat * Math.PI / 180;
  const py = Math.floor(((1 - Math.log(Math.tan(latRad) + 1 / Math.cos(latRad)) / Math.PI) / 2 * n - tileY) * 256);
  return { px, py };
}
```

## Horn Gradient Slope Computation

```ts
async function computeSlope(lat: number, lng: number): Promise<number> {
  const zoom = 14;
  const { x, y, z } = latLngToTile(lat, lng, zoom);
  const tileUrl = `https://s3.amazonaws.com/elevation-tiles-prod/terrarium/${z}/${x}/${y}.png`;

  // Fetch tile and draw to canvas
  const img = await loadImage(tileUrl); // use fetch + createImageBitmap
  const canvas = document.createElement('canvas');
  canvas.width = 256; canvas.height = 256;
  const ctx = canvas.getContext('2d')!;
  ctx.drawImage(img, 0, 0);

  const { px, py } = pixelInTile(lat, lng, zoom, x, y);

  // Read 3x3 kernel (clamp to tile edges)
  const kernel: number[][] = [];
  for (let dy = -1; dy <= 1; dy++) {
    const row: number[] = [];
    for (let dx = -1; dx <= 1; dx++) {
      const cx = Math.max(0, Math.min(255, px + dx));
      const cy = Math.max(0, Math.min(255, py + dy));
      const [r, g, b] = ctx.getImageData(cx, cy, 1, 1).data;
      row.push(decodeTerrarium(r, g, b));
    }
    kernel.push(row);
  }

  // Horn (1981) gradient
  // cellSize in meters at zoom 14 ≈ 9.5m at equator, adjust by cos(lat)
  const cellSize = (40075016.686 / Math.pow(2, zoom) / 256) * Math.cos(lat * Math.PI / 180);
  const dzdx = ((kernel[0][2] + 2*kernel[1][2] + kernel[2][2]) - (kernel[0][0] + 2*kernel[1][0] + kernel[2][0])) / (8 * cellSize);
  const dzdy = ((kernel[2][0] + 2*kernel[2][1] + kernel[2][2]) - (kernel[0][0] + 2*kernel[0][1] + kernel[0][2])) / (8 * cellSize);
  const slopeRad = Math.atan(Math.sqrt(dzdx*dzdx + dzdy*dzdy));
  return slopeRad * (180 / Math.PI); // degrees
}
```

## Slope to Percent Conversion

```ts
function degreesToPercent(degrees: number): number {
  return Math.tan(degrees * Math.PI / 180) * 100;
}
```

## Slope Classification

```ts
function classifySlope(pct: number): { label: string; color: string; impact: string } {
  if (pct < 2)  return { label: 'Flat',     color: '#22d3ee', impact: 'Ideal — minimal grading' };
  if (pct < 5)  return { label: 'Gentle',   color: '#4ade80', impact: 'Good — standard grading' };
  if (pct < 15) return { label: 'Moderate', color: '#facc15', impact: 'Caution — increased grading cost' };
  return         { label: 'Steep',    color: '#f87171', impact: 'Challenging — significant cut/fill or unusable' };
}
```

## CORS Note

AWS Terrarium tiles support CORS. Fetch with `mode: 'cors'` and use `createImageBitmap` for canvas rendering.
If CORS fails in production, proxy the tile request through the Express server using a simple passthrough route.
