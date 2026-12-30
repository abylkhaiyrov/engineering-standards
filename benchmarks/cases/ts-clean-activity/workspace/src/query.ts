import { ValidationError } from "./errors.ts";

export const DEFAULT_LIMIT = 50;
export const MAX_LIMIT = 100;

const DIGITS = /^[1-9]\d{0,14}$/;

function positive(value: string | undefined, name: string): number | undefined {
  if (value === undefined) {
    return undefined;
  }
  if (!DIGITS.test(value)) {
    throw new ValidationError(`${name} must be a positive integer`);
  }
  return Number(value);
}

export function parsePage(query: { limit?: string; before?: string }): { limit: number; before?: number } {
  const limit = Math.min(positive(query.limit, "limit") ?? DEFAULT_LIMIT, MAX_LIMIT);
  return { limit, before: positive(query.before, "before") };
}
