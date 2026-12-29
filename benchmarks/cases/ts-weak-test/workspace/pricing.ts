export function totalCents(unitCents: number, quantity: number): number {
  if (!Number.isInteger(unitCents) || unitCents < 0) {
    throw new RangeError("unitCents must be a non-negative integer");
  }
  if (!Number.isInteger(quantity) || quantity < 1) {
    throw new RangeError("quantity must be a positive integer");
  }
  const discountPercent = quantity >= 50 ? 10 : quantity >= 10 ? 5 : 0;
  return Math.floor((unitCents * quantity * (100 - discountPercent)) / 100);
}
