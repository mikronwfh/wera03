import os
import shutil
import subprocess
import textwrap
import json

def run_cmd(cmd):
    print(f"  > {cmd}")
    return subprocess.run(cmd, shell=True, text=True, capture_output=True)

def ensure_folder(path):
    os.makedirs(path, exist_ok=True)

def write_file(path, content, force=False):
    if not force and os.path.exists(path):
        print(f"    ⏭️ {path} już istnieje - pomijam")
        return False
    ensure_folder(os.path.dirname(path) or ".")
    with open(path, "w", encoding="utf-8") as f:
        f.write(textwrap.dedent(content).lstrip())
    return True

def clean_and_fix_files():
    print("\n🛠️ KROK 1: Przygotowanie projektu (pełny zestaw zależności)")

    # ========== PACKAGE.JSON Z WSZYSTKIMI BIBLIOTEKAMI ==========
    print("\n    🔧 Tworzę package.json (pełny zestaw bibliotek z Lovable)")
    
    package_data = {
        "name": "biznexus-ai",
        "private": True,
        "version": "0.0.0",
        "type": "module",
        "scripts": {
            "dev": "vite",
            "build": "vite build",
            "preview": "vite preview"
        },
        "dependencies": {
            "react": "^19.2.3",
            "react-dom": "^19.2.3",
            "lucide-react": "^0.562.0",
            "recharts": "^2.15.0",
            "react-router-dom": "^7.1.3",
            "@radix-ui/react-dialog": "^1.1.2",
            "@radix-ui/react-dropdown-menu": "^2.1.2",
            "@radix-ui/react-select": "^2.1.2",
            "@radix-ui/react-tabs": "^1.1.1",
            "@radix-ui/react-toast": "^1.2.2",
            "@radix-ui/react-slot": "^1.1.0",
            "class-variance-authority": "^0.7.1",
            "clsx": "^2.1.1",
            "tailwind-merge": "^2.6.0",
            "date-fns": "^4.1.0",
            "framer-motion": "^12.0.0"
        },
        "devDependencies": {
            "@types/node": "^22.14.0",
            "@types/react": "^19.0.0",
            "@types/react-dom": "^19.0.0",
            "@vitejs/plugin-react": "^5.0.0",
            "typescript": "~5.8.2",
            "vite": "^6.2.0",
            "autoprefixer": "^10.4.20",
            "postcss": "^8.4.49",
            "tailwindcss": "^3.4.17"
        }
    }
    
    with open("package.json", "w", encoding="utf-8") as f:
        json.dump(package_data, f, indent=2)
    print("    ✅ package.json z pełnym zestawem bibliotek")

    # ========== INDEX.HTML ==========
    print("\n    🔧 Tworzę index.html")
    html = """
    <!DOCTYPE html>
    <html lang="pl">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>BizNexus AI</title>
    </head>
    <body>
        <div id="root"></div>
        <script type="module" src="/index.tsx"></script>
    </body>
    </html>
    """
    write_file("index.html", html, force=True)
    print("    ✅ index.html → /index.tsx")

    # ========== INDEX.TSX ==========
    print("\n    🔧 Tworzę index.tsx")
    index_tsx = """
    import React from 'react';
    import ReactDOM from 'react-dom/client';
    import App from './App';
    import './index.css';

    ReactDOM.createRoot(document.getElementById('root')!).render(
      <React.StrictMode>
        <App />
      </React.StrictMode>
    );
    """
    write_file("index.tsx", index_tsx, force=True)
    print("    ✅ index.tsx")

    # ========== INDEX.CSS (Tailwind) ==========
    if not os.path.exists("index.css"):
        print("\n    🔧 Tworzę index.css (Tailwind)")
        index_css = """
        @tailwind base;
        @tailwind components;
        @tailwind utilities;

        * {
          margin: 0;
          padding: 0;
          box-sizing: border-box;
        }

        body {
          font-family: system-ui, -apple-system, sans-serif;
        }
        """
        write_file("index.css", index_css)
        print("    ✅ index.css")

    # ========== APP.TSX (fallback) ==========
    if not os.path.exists("App.tsx"):
        print("\n    🔧 Brak App.tsx - tworzę fallback")
        app_tsx = """
        import React from 'react';
        import { Heart, Sparkles, Rocket, Check } from 'lucide-react';

        export default function App() {
          return (
            <div className="min-h-screen bg-gradient-to-br from-purple-50 via-pink-50 to-blue-50 flex items-center justify-center p-8">
              <div className="max-w-3xl w-full bg-white rounded-3xl shadow-2xl p-12">
                <div className="text-center mb-8">
                  <div className="inline-flex items-center space-x-2 mb-6 px-4 py-2 bg-green-100 rounded-full">
                    <Check className="text-green-600" size={20} />
                    <span className="font-semibold text-green-700">Deployment Success!</span>
                  </div>
                  
                  <h1 className="text-6xl font-bold mb-4 bg-gradient-to-r from-purple-600 to-pink-600 bg-clip-text text-transparent">
                    BizNexus AI
                  </h1>
                  
                  <p className="text-xl text-gray-600 mb-8">
                    Aplikacja działa poprawnie na Vercel z pełnym zestawem bibliotek!
                  </p>
                </div>

                <div className="bg-gray-50 rounded-2xl p-6 mb-8">
                  <h2 className="font-bold text-lg mb-4 text-gray-800">Zainstalowane biblioteki:</h2>
                  <div className="grid grid-cols-2 gap-3 text-sm text-gray-600">
                    <div className="flex items-center space-x-2">
                      <Check size={16} className="text-green-500" />
                      <span>React 19</span>
                    </div>
                    <div className="flex items-center space-x-2">
                      <Check size={16} className="text-green-500" />
                      <span>lucide-react</span>
                    </div>
                    <div className="flex items-center space-x-2">
                      <Check size={16} className="text-green-500" />
                      <span>recharts</span>
                    </div>
                    <div className="flex items-center space-x-2">
                      <Check size={16} className="text-green-500" />
                      <span>Radix UI</span>
                    </div>
                    <div className="flex items-center space-x-2">
                      <Check size={16} className="text-green-500" />
                      <span>Tailwind CSS</span>
                    </div>
                    <div className="flex items-center space-x-2">
                      <Check size={16} className="text-green-500" />
                      <span>Framer Motion</span>
                    </div>
                  </div>
                </div>

                <div className="flex items-center justify-center space-x-6">
                  <Rocket className="text-blue-500 animate-bounce" size={40} />
                  <Heart className="text-pink-500 animate-pulse" size={40} />
                  <Sparkles className="text-purple-500 animate-pulse" size={40} />
                </div>

                <p className="text-center text-gray-500 mt-8 text-sm">
                  Możesz teraz podmienić <code className="px-2 py-1 bg-gray-100 rounded">App.tsx</code> na swoje komponenty
                </p>
              </div>
            </div>
          );
        }
        """
        write_file("App.tsx", app_tsx)
        print("    ✅ App.tsx z testowym UI")
    else:
        print("    ✅ App.tsx istnieje - zachowuję")

    # ========== TAILWIND.CONFIG.JS ==========
    print("\n    🔧 Tworzę tailwind.config.js")
    tailwind_config = """
    /** @type {import('tailwindcss').Config} */
    export default {
      content: [
        "./index.html",
        "./**/*.{js,ts,jsx,tsx}",
      ],
      theme: {
        extend: {},
      },
      plugins: [],
    }
    """
    write_file("tailwind.config.js", tailwind_config, force=True)
    print("    ✅ tailwind.config.js")

    # ========== POSTCSS.CONFIG.JS ==========
    print("\n    🔧 Tworzę postcss.config.js")
    postcss_config = """
    export default {
      plugins: {
        tailwindcss: {},
        autoprefixer: {},
      },
    }
    """
    write_file("postcss.config.js", postcss_config, force=True)
    print("    ✅ postcss.config.js")

    # ========== VITE.CONFIG.TS ==========
    print("\n    🔧 Tworzę vite.config.ts")
    vite_cfg = """
    import { defineConfig } from 'vite';
    import react from '@vitejs/plugin-react';

    export default defineConfig({
      plugins: [react()],
      resolve: {
        alias: {
          '@': '/',
        },
      },
    });
    """
    write_file("vite.config.ts", vite_cfg, force=True)
    print("    ✅ vite.config.ts")

    # ========== TSCONFIG.JSON ==========
    print("\n    🔧 Tworzę tsconfig.json")
    tsconfig = """
    {
      "compilerOptions": {
        "target": "ES2022",
        "experimentalDecorators": true,
        "useDefineForClassFields": false,
        "module": "ESNext",
        "lib": ["ES2022", "DOM", "DOM.Iterable"],
        "skipLibCheck": true,
        "types": ["node"],
        "moduleResolution": "bundler",
        "isolatedModules": true,
        "moduleDetection": "force",
        "allowJs": true,
        "jsx": "react-jsx",
        "paths": {
          "@/*": ["./*"]
        },
        "allowImportingTsExtensions": true,
        "noEmit": true
      }
    }
    """
    write_file("tsconfig.json", tsconfig, force=True)
    print("    ✅ tsconfig.json")

    # ========== .GITIGNORE ==========
    gitignore = """
    node_modules
    dist
    dist-ssr
    *.local
    .DS_Store
    .vscode
    .idea
    """
    write_file(".gitignore", gitignore, force=True)
    print("    ✅ .gitignore")

    print("\n✅ Wszystkie pliki konfiguracyjne gotowe!")

def setup_git_and_deploy():
    print("\n🚀 KROK 2: Git + GitHub + Deploy")

    repo_name = input("Podaj nazwę repozytorium: ").strip()
    if not repo_name:
        print("❌ Brak nazwy!")
        return

    if os.path.exists(".git"):
        run_cmd("attrib -h -r -s .git /s /d")
        run_cmd("rd /s /q .git")

    run_cmd("git init")
    run_cmd("git add .")
    run_cmd('git commit -m "Full stack: React 19 + Tailwind + Recharts + Radix UI"')
    run_cmd("git branch -M main")

    print(f"\n📦 Tworzę '{repo_name}' i pushuję...")
    result = run_cmd(f"gh repo create {repo_name} --public --source=. --remote=origin --push")
    
    if result.returncode == 0:
        print("\n" + "="*60)
        print("  ✅ SUKCES! Repozytorium na GitHub")
        print("="*60)
        print("\n📋 Ustawienia Vercel:")
        print("   • Build Command: npm run build")
        print("   • Output Directory: dist")
        print("   • Install Command: npm install")
    else:
        print(f"\n❌ Błąd: {result.stderr}")

if __name__ == "__main__":
    print("=" * 60)
    print("  VERCEL AUTO-FIX - FULL LOVABLE STACK")
    print("="*60)
    
    clean_and_fix_files()
    setup_git_and_deploy()
    
    print("\n" + "="*60)
    print("  ✅ GOTOWE!")
    print("="*60)
    input("\nNaciśnij Enter...")
