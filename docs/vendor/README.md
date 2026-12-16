# Vendored frontend dependencies

- `js-yaml.mjs`: js-yaml 4.1.0 ESM bundle, MIT license (license banner embedded in the file).
  Source: https://esm.sh/js-yaml@4.1.0/es2022/js-yaml.mjs (with the trailing sourceMappingURL line removed).
  Vendored so the filter page does not execute third-party CDN code without SRI support in static ES module imports.
