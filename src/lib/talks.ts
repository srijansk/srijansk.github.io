import type { CollectionEntry } from 'astro:content';

/** Named only when it is not an ordinary talk. */
const TYPE_LABEL: Record<string, string> = {
  keynote: 'Keynote',
  panel: 'Panel',
  tutorial: 'Tutorial',
  'pc-service': 'Program committee',
  webinar: 'Webinar',
};

const monthYear = new Intl.DateTimeFormat('en-US', { year: 'numeric', month: 'short', timeZone: 'UTC' });

/** The line under a talk in any list. The type is skipped when the venue already says it. */
export function talkMeta(talk: CollectionEntry<'talks'>, { location = false } = {}): string {
  const { type, venue, date } = talk.data;
  const label = TYPE_LABEL[type];
  const parts = [
    label && !venue.toLowerCase().includes(label.toLowerCase()) ? label : undefined,
    venue,
    location ? talk.data.location : undefined,
    monthYear.format(date),
  ];
  return parts.filter(Boolean).join(', ');
}
