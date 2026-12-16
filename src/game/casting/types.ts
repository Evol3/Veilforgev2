export type CastingSide = "vesper" | "caldera" | "stray";
export type CastingElement = "flame" | "tide" | "storm" | "void" | "bloom";

export type CastingFighter = {
  id: string;
  name: string;
  title: string;
  side: CastingSide;
  element: CastingElement;
  sex: "woman" | "man";
  weapon: string;
  stance: string;
  combo: string;
  hurt: string;
  status: string;
  slice: string;
  ult: string;
  note: string;
};
