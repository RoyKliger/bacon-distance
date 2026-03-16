import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],

  // "Sass deprecation warnings are shown when compiling source Sass
  // files with the latest versions of Dart Sass. This does not
  // prevent compilation or usage of Bootstrap. We’re working on a
  // long-term fix, but in the meantime these deprecation notices
  // can be ignored." - quote from getbootstrap.com
  //
  // For more info:
  // https://github.com/twbs/bootstrap/issues/40962
  // https://getbootstrap.com/docs/5.3/customize/sass/
  css: {
    preprocessorOptions: {
      scss: {
        silenceDeprecations: [
          "color-functions",
          "global-builtin",
          "import",
          "if-function",
        ],
      },
    },
  },
});
