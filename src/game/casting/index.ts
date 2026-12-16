import type { CastingFighter } from "./types";
import { story } from "./story";
import { batch as batchB } from "./batch-b";
import { batch as batchC } from "./batch-c";
import { batch as batchD } from "./batch-d";
import { batch as batchE } from "./batch-e";

export type { CastingFighter, CastingSide, CastingElement } from "./types";

export const CASTING: CastingFighter[] = [...story, ...batchB, ...batchC, ...batchD, ...batchE];
