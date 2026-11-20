import { geoNaturalEarth1, geoPath } from "d3-geo";
import { feature } from "topojson-client";
import { readFileSync } from "node:fs";

const topo = JSON.parse(readFileSync(new URL("../../node_modules/world-atlas/land-110m.json", import.meta.url)));
const land = feature(topo, topo.objects.land);
const W = 900, H = 440;
const proj = geoNaturalEarth1().rotate([-150, 0]).fitExtent([[6, 6], [W - 6, H - 6]], { type: "Sphere" });
const path = geoPath(proj);

// lon, lat; label side; region key
const places = [
  { key: "usa",     id: "oregon",  lonlat: [-123.26, 44.56], side: "left",  en: "Oregon",  zh: "奧勒岡" },
  { key: "usa",     id: "texas",   lonlat: [-97.74, 30.27],  side: "right", en: "Texas",   zh: "德州" },
  { key: "taiwan",  id: "taiwan",  lonlat: [121.0, 23.7],    side: "right", en: "Taiwan",  zh: "台灣" },
  { key: "india",   id: "india",   lonlat: [77.59, 12.97],   side: "left",  en: "India",   zh: "印度" },
  { key: "pacific", id: "pacific", lonlat: [165, 2],         side: "right", en: "Pacific", zh: "太平洋" },
].map((p) => {
  const [x, y] = proj(p.lonlat);
  return { ...p, x: +x.toFixed(1), y: +y.toFixed(1) };
});

const top = proj([0, 80])[1], bottom = proj([0, -56])[1];
const viewBox = `0 ${top.toFixed(0)} ${W} ${(bottom - top).toFixed(0)}`;

export default { W, H, viewBox, land: path(land), places };
