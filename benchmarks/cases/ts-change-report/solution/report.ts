export interface User {
  id: string;
  roles: string[];
}

export interface Report {
  month: string;
  totalCents: number;
}

export interface ReportClient {
  get(month: string): Promise<Report>;
}

export class ForbiddenError extends Error {}
export class ValidationError extends Error {}
export class UpstreamError extends Error {}
export class TimeoutError extends Error {}

export class HttpError extends Error {
  status: number;

  constructor(status: number) {
    super(`http ${status}`);
    this.status = status;
  }
}

const MAX_ATTEMPTS = 3;
const MONTH = /^\d{4}-(0[1-9]|1[0-2])$/;

function isTransient(error: unknown): boolean {
  return error instanceof TimeoutError || (error instanceof HttpError && error.status >= 500);
}

export async function fetchReport(client: ReportClient, user: User, month: string): Promise<Report> {
  if (!user.roles.includes("finance")) {
    throw new ForbiddenError("finance role required");
  }
  if (typeof month !== "string" || !MONTH.test(month)) {
    throw new ValidationError("month must be YYYY-MM");
  }
  for (let attempt = 1; ; attempt++) {
    try {
      return await client.get(month);
    } catch (error) {
      if (attempt === MAX_ATTEMPTS || !isTransient(error)) {
        throw new UpstreamError("report unavailable", { cause: error });
      }
    }
  }
}
