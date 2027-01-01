import { ValidationError } from "./errors.ts";

export function text(value: unknown, name: string, max: number): string {
  if (typeof value !== "string" || value.trim().length === 0 || value.length > max) {
    throw new ValidationError(`${name} must be 1 to ${max} characters`);
  }
  return value;
}
