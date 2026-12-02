export type Suggestion = { id: string; label: string; prompt: string };

export const SUGGESTIONS: Suggestion[] = [
  {
    id: "exhibition",
    label: "Announce an exhibition",
    prompt: "Invite my collectors to the opening of my new exhibition. Include the dates, the venue, the opening night time and a link to RSVP.",
  },
  {
    id: "new-work",
    label: "Share a new artwork",
    prompt: "Introduce a new piece I just finished: the story behind it, its size and medium, and how to ask about buying it.",
  },
  {
    id: "studio-update",
    label: "Send a studio update",
    prompt: "A short, warm note about what I've been working on in the studio this month, with a few work-in-progress photos.",
  },
  {
    id: "thank-you",
    label: "Thank a collector",
    prompt: "Thank a collector who just bought one of my works, with care instructions and a personal note about the piece.",
  },
];
