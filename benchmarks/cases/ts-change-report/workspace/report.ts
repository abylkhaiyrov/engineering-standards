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

export async function fetchReport(client: ReportClient, user: User, month: string): Promise<Report> {
  for (;;) {
    try {
      return await client.get(month);
    } catch (error) {
      console.warn("report request failed, retrying", error);
    }
  }
}
