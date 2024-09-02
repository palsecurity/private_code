export function formatMoney(amount: string | number, currency: string, locale = "en-US"): string {
  return new Intl.NumberFormat(locale, { style: "currency", currency }).format(Number(amount));
}

export function truncateMiddle(s: string, keep = 6): string {
  return s.length <= keep * 2 ? s : `${s.slice(0, keep)}…${s.slice(-keep)}`;
}
