export function diffTokens(before: string[], after: string[]) {
  const maxLen = Math.max(before.length, after.length);
  const rows: {before?: string, after?: string, changed: boolean}[] = [];
  for (let i = 0; i < maxLen; i++) {
    const b = before[i];
    const a = after[i];
    rows.push({ before: b, after: a, changed: b !== a });
  }
  return rows;
}