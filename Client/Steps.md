# RepoPilot frontend setup

## Start the frontend locally

Use Node.js and npm. The initial workspace used Node.js `v20.12.2` and npm `10.5.0`. From the RepoPilot root, run these commands in PowerShell:

```powershell
node --version
npm.cmd --version
cd Client
npm.cmd ci
npm.cmd run dev
```

Open the local URL printed by Vite, usually `http://localhost:5173/`. Keep the terminal running while you work and press **Ctrl+C** to stop it. On macOS or Linux, use `npm` in place of `npm.cmd`.

`npm ci` installs the versions recorded in `package-lock.json`. If npm reports `ENOTFOUND registry.npmjs.org`, check your network or npm registry access and retry. The initial install attempt encountered this error. The workspace now has a lockfile and installed dependencies.

## How the starter app was created

1. Checked the repository layout, frontend execution roadmap, and installed Node.js and npm versions.
2. Created the `Client` folder and wrote the React and Vite scaffold directly. The files below show where each piece lives.
3. Declared React and React DOM as runtime dependencies and Vite as a development dependency. Used `npm install` to attempt the initial dependency setup. New contributors can use `npm ci` with the current lockfile.
4. Built the first interactive page with an input, suggested questions, and a conversation history. It uses sample responses for a repository overview, pull requests, and workflow runs.
5. Configured Vite's automatic JSX transform so components can use JSX with named React imports.

| File | Purpose |
| --- | --- |
| `package.json` and `package-lock.json` | npm dependencies, resolved versions, and the development, build, and preview commands |
| `index.html` | HTML entry point and React root element |
| `src/main.jsx` | Mounts the React app and loads the stylesheet |
| `src/App.jsx` | Chat interface, suggested questions, and local sample replies |
| `src/styles.css` | Page layout, responsive styles, and keyboard focus indicators |
| `vite.config.js` | Vite configuration for JSX |
| `.gitignore` | Excludes installed dependencies, build output, and local-only files |

## Update and verify the frontend

1. Start the dev server and edit files under `src/`. Update `App.jsx` for page behavior and sample replies, and `styles.css` for layout and appearance.
2. Try a suggested question and confirm the conversation shows both the question and the matching reply. Submit a typed question with **Enter**, try an unrecognized question to check the fallback, and confirm **Send** is disabled for blank input.
3. Run the production build from `Client`. To check the generated site, start the preview server and open the URL it prints.

   ```powershell
   npm.cmd run build
   npm.cmd run preview
   ```

4. When adding or updating an npm dependency, review and commit both `package.json` and `package-lock.json` with the change. Use `npm ci` to verify a clean install from the updated lockfile.
5. Update this guide when setup commands, required configuration, or verification steps change.

## Continue with the project roadmap

The current demo runs with local sample data. Start the connection and repository selection screens with sample API responses while the FastAPI contracts are being agreed. Once the endpoints are available, connect those screens and then integrate chat, pull requests, and workflow views. The browser will call FastAPI, which communicates with the MCP server. See the [RepoPilot execution roadmap](../Docs/04_Execution_Roadmap.md) for the implementation order and dependencies.
