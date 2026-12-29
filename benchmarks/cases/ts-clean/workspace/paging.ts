export const DEFAULT_PAGE_SIZE = 20;
export const MAX_PAGE_SIZE = 100;
export const MAX_PAGE = 10_000;

export class PagingError extends Error {}

export interface Paging {
  offset: number;
  limit: number;
}

function parseBounded(name: string, value: string | null, fallback: number, max: number): number {
  if (value === null) {
    return fallback;
  }
  const parsed = Number(value);
  if (!/^[1-9][0-9]*$/.test(value) || parsed > max) {
    throw new PagingError(`${name} must be an integer from 1 to ${max}`);
  }
  return parsed;
}

export function parsePaging(query: URLSearchParams): Paging {
  const page = parseBounded("page", query.get("page"), 1, MAX_PAGE);
  const limit = parseBounded("pageSize", query.get("pageSize"), DEFAULT_PAGE_SIZE, MAX_PAGE_SIZE);
  return { offset: (page - 1) * limit, limit };
}
