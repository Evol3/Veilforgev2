export type StoryLevel = {
  id: string;
  title: string;
  body: string;
};

export type StoryChapter = {
  id: string;
  number: number;
  title: string;
  region: string;
  summary: string;
  joins: string[];
  levels: StoryLevel[];
};
