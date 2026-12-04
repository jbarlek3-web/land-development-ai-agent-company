# Terrain IQ — PDF Report Template

## jsPDF Code Skeleton

```ts
import jsPDF from 'jspdf';

interface TerrainReportData {
  parcelId?: string;
  address?: string;
  lat: number;
  lng: number;
  mapImageDataUrl: string; // from html2canvas
  elevationMin: number;    // meters
  elevationMax: number;    // meters
  slopePercent: number;
  slopeLabel: string;
  slopeImpact: string;
  generatedAt: string;     // ISO date string
}

export function generateTerrainPDF(data: TerrainReportData): void {
  const doc = new jsPDF({ orientation: 'portrait', unit: 'mm', format: 'letter' });
  const W = 215.9; // letter width mm
  const margin = 15;
  let y = margin;

  // ── Header ──────────────────────────────────────────────────────────────
  doc.setFillColor(22, 22, 28); // dark charcoal
  doc.rect(0, 0, W, 28, 'F');
  doc.setTextColor(255, 255, 255);
  doc.setFontSize(18);
  doc.setFont('helvetica', 'bold');
  doc.text('Terrain IQ Report', margin, 16);
  doc.setFontSize(9);
  doc.setFont('helvetica', 'normal');
  doc.setTextColor(180, 180, 180);
  doc.text('the Human Owner Intelligence Platform — the feasibility system', margin, 23);
  y = 36;

  // ── Property Info ────────────────────────────────────────────────────────
  doc.setTextColor(30, 30, 30);
  doc.setFontSize(11);
  doc.setFont('helvetica', 'bold');
  doc.text('Property', margin, y); y += 6;
  doc.setFont('helvetica', 'normal');
  doc.setFontSize(10);
  if (data.parcelId) {
    doc.text(`Parcel ID: ${data.parcelId}`, margin, y); y += 5;
  }
  if (data.address) {
    doc.text(`Address: ${data.address}`, margin, y); y += 5;
  }
  doc.text(`Coordinates: ${data.lat.toFixed(6)}, ${data.lng.toFixed(6)}`, margin, y); y += 10;

  // ── Map Image ────────────────────────────────────────────────────────────
  const imgWidth = W - margin * 2;
  const imgHeight = imgWidth * 0.5625; // 16:9
  doc.addImage(data.mapImageDataUrl, 'PNG', margin, y, imgWidth, imgHeight);
  y += imgHeight + 8;

  // ── Terrain Stats ────────────────────────────────────────────────────────
  doc.setFont('helvetica', 'bold');
  doc.setFontSize(11);
  doc.text('Terrain Analysis', margin, y); y += 6;
  doc.setFont('helvetica', 'normal');
  doc.setFontSize(10);

  const elevRange = data.elevationMax - data.elevationMin;
  const rows = [
    ['Elevation Min', `${data.elevationMin.toFixed(1)} m (${(data.elevationMin * 3.281).toFixed(1)} ft)`],
    ['Elevation Max', `${data.elevationMax.toFixed(1)} m (${(data.elevationMax * 3.281).toFixed(1)} ft)`],
    ['Elevation Range', `${elevRange.toFixed(1)} m (${(elevRange * 3.281).toFixed(1)} ft)`],
    ['Slope', `${data.slopePercent.toFixed(1)}% — ${data.slopeLabel}`],
    ['Development Impact', data.slopeImpact],
  ];

  rows.forEach(([label, value]) => {
    doc.setFont('helvetica', 'bold');
    doc.text(`${label}:`, margin, y);
    doc.setFont('helvetica', 'normal');
    doc.text(value, margin + 45, y);
    y += 6;
  });
  y += 4;

  // ── Data Sources ─────────────────────────────────────────────────────────
  doc.setFont('helvetica', 'bold');
  doc.setFontSize(9);
  doc.setTextColor(100, 100, 100);
  doc.text('Data Sources: AWS Terrarium Elevation Tiles, USGS National Map, ESRI World Imagery, OpenTopoMap', margin, y);
  y += 5;
  doc.text(`Generated: ${data.generatedAt}`, margin, y);
  y += 10;

  // ── Disclaimer ───────────────────────────────────────────────────────────
  doc.setFillColor(255, 248, 220);
  doc.rect(margin, y, W - margin * 2, 16, 'F');
  doc.setTextColor(120, 80, 0);
  doc.setFontSize(8);
  doc.setFont('helvetica', 'bold');
  doc.text('DISCLAIMER', margin + 3, y + 5);
  doc.setFont('helvetica', 'normal');
  doc.text(
    'Terrain IQ maps are for conceptual analysis only. Elevation, slope, and contour data are derived from public datasets',
    margin + 3, y + 10
  );
  doc.text(
    'and are not a substitute for a licensed surveyor\'s field survey or a professional engineer\'s site assessment.',
    margin + 3, y + 14
  );

  doc.save(`terrain-iq-${data.parcelId || `${data.lat.toFixed(4)}_${data.lng.toFixed(4)}`}.pdf`);
}
```

## Field Definitions

| Field | Source | Notes |
|---|---|---|
| `parcelId` | User input / `pilot_parcels.parid` | Optional |
| `address` | `pilot_parcels.situs_address` or user input | Optional |
| `lat` / `lng` | Centroid from DB or user input | Required |
| `mapImageDataUrl` | `html2canvas(mapContainerRef.current).toDataURL()` | Capture after layers load |
| `elevationMin/Max` | Sampled from Terrarium tiles via slope-analysis algorithm | Approximate |
| `slopePercent` | Computed via Horn gradient (see slope-analysis.md) | Centroid point value |
| `slopeLabel` | Derived from `classifySlope()` | Flat / Gentle / Moderate / Steep |
| `slopeImpact` | Derived from `classifySlope()` | Human-readable development note |
| `generatedAt` | `new Date().toLocaleDateString('en-US', { ... })` | Display format |
