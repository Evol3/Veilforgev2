import type { StoryChapter } from "./types";
import { chapter as c01 } from "./c01";
import { chapter as c02 } from "./c02";
import { chapter as c03 } from "./c03";
import { chapter as c04 } from "./c04";
import { chapter as c05 } from "./c05";
import { chapter as c06 } from "./c06";
import { chapter as c07 } from "./c07";
import { chapter as c08 } from "./c08";
import { chapter as c09 } from "./c09";
import { chapter as c10 } from "./c10";

export type { StoryChapter, StoryLevel } from "./types";

export const STORY: StoryChapter[] = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10];
