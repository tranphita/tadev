import en from "./locales/en.json";
import vi from "./locales/vi.json";

const dictionaries = { en, vi } as const;

export type StartupLocale = keyof typeof dictionaries;
export type StartupCopyKey = keyof typeof en;

export const startupLocale = resolveStartupLocale(navigator.languages ?? [navigator.language]);

export function getStartupText(
  key: StartupCopyKey,
  values: Record<string, string | number> = {},
): string {
  let value: string = dictionaries[startupLocale][key];
  for (const [name, replacement] of Object.entries(values)) {
    value = value.replaceAll(`{{${name}}}`, String(replacement));
  }
  return value;
}

function resolveStartupLocale(languages: readonly string[]): StartupLocale {
  for (const language of languages) {
    const normalized = language.toLowerCase().replaceAll("_", "-");
    if (normalized === "vi" || normalized.startsWith("vi-")) return "vi";
  }
  return "en";
}
