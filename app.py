<!DOCTYPE html>
<html lang="vi" class="light">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Lumina Savings — Studio Tính Lãi Tiết Kiệm</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    fontFamily: {
                        sans: ['Plus Jakarta Sans', 'system-ui', 'sans-serif'],
                        mono: ['JetBrains Mono', 'monospace'],
                    },
                    colors: {
                        editorial: {
                            bg: '#F6F5F0',
                            card: '#FFFFFF',
                            border: '#E5E2D9',
                            emerald: '#0F5132',
                            emeraldHover: '#0A3622',
                            gold: '#D97706',
                        },
                        obsidian: {
                            bg: '#0B0F17',
                            card: '#131A26',
                            border: '#222D40',
                            emerald: '#10B981',
                            gold: '#F59E0B',
                        }
                    }
                }
            }
        }
    </script>
    <style>
        .tabular-nums {
            font-variant-numeric: tabular-nums;
        }

        /* Custom Range Slider */
        input[type="range"] {
            -webkit-appearance: none;
            appearance: none;
            background: transparent;
            cursor: pointer;
        }
        input[type="range"]::-webkit-slider-runnable-track {
            height: 7px;
            border-radius: 999px;
        }
        input[type="range"]::-webkit-slider-thumb {
            -webkit-appearance: none;
            appearance: none;
            margin-top: -6.5px;
            height: 20px;
            width: 20px;
            border-radius: 50%;
            background-color: #0F5132;
            border: 3px solid #FFFFFF;
            box-shadow: 0 2px 6px rgba(15, 81, 50, 0.4);
            transition: transform 0.15s ease, background-color 0.15s ease;
        }
        html.dark input[type="range"]::-webkit-slider-thumb {
            background-color: #10B981;
            border-color: #131A26;
            box-shadow: 0 2px 8px rgba(16, 185, 129, 0.45);
        }
        input[type="range"]::-webkit-slider-thumb:hover {
            transform: scale(1.14);
        }

        /* Scrollbar styling */
        .bento-scroll::-webkit-scrollbar {
            width: 6px;
            height: 6px;
        }
        .bento-scroll::-webkit-scrollbar-track {
            background: transparent;
        }
        .bento-scroll::-webkit-scrollbar-thumb {
            background: rgba(148, 163, 184, 0.4);
            border-radius: 999px;
        }
        .bento-scroll::-webkit-scrollbar-thumb:hover {
            background: rgba(148, 163, 184, 0.65);
        }
    </style>
</head>
<body class="bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-900 dark:text-slate-100 font-sans antialiased transition-colors duration-300 min-h-screen flex flex-col selection:bg-emerald-800 selection:text-white dark:selection:bg-emerald-500 dark:selection:text-slate-950">

    <!-- 1. TOP FLOATING COMMAND HEADER -->
    <header class="sticky top-0 z-40 px-3 sm:px-6 pt-3">
        <div class="max-w-7xl mx-auto bg-white/90 dark:bg-[#131A26]/90 backdrop-blur-md border border-[#E5E2D9] dark:border-[#222D40] rounded-2xl shadow-sm px-4 sm:px-5 py-2.5 flex flex-wrap items-center justify-between gap-3">
            
            <!-- Left: Brand Logo & Title -->
            <div class="flex items-center gap-3">
                <div class="w-9 h-9 rounded-xl bg-[#0F5132] dark:bg-[#10B981] flex items-center justify-center text-white dark:text-slate-950 shadow-sm shrink-0">
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2.3" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" d="M3 17l6-6 4 4 8-8M14 7h7v7" />
                    </svg>
                </div>
                <div>
                    <div class="flex items-center gap-2">
                        <span class="font-extrabold text-base sm:text-lg tracking-tight text-stone-900 dark:text-white leading-none">Lumina Savings</span>
                        <span class="hidden sm:inline-block text-[10px] font-bold uppercase tracking-widest px-2 py-0.5 rounded-md bg-[#F6F5F0] dark:bg-slate-800 text-[#0F5132] dark:text-[#10B981] border border-[#E5E2D9] dark:border-[#222D40]">Studio</span>
                    </div>
                    <p id="header-tagline" class="text-[11px] text-stone-500 dark:text-slate-400 mt-0.5">Hoạch định tăng trưởng tiết kiệm</p>
                </div>
            </div>

            <!-- Center: Quick Scenario Chips -->
            <div class="hidden xl:flex items-center gap-1.5 bg-[#F6F5F0] dark:bg-[#0B0F17] p-1 rounded-xl border border-[#E5E2D9] dark:border-[#222D40]">
                <span id="scenario-label" class="text-[11px] font-semibold text-stone-500 dark:text-slate-400 px-2">Kịch bản nhanh:</span>
                <button type="button" data-scenario="6m" class="scenario-chip px-2.5 py-1 text-xs font-semibold rounded-lg text-stone-700 dark:text-slate-300 hover:bg-white dark:hover:bg-[#131A26] transition">6 Tháng</button>
                <button type="button" data-scenario="1y" class="scenario-chip px-2.5 py-1 text-xs font-semibold rounded-lg text-stone-700 dark:text-slate-300 hover:bg-white dark:hover:bg-[#131A26] transition">1 Năm</button>
                <button type="button" data-scenario="5y" class="scenario-chip px-2.5 py-1 text-xs font-semibold rounded-lg text-stone-700 dark:text-slate-300 hover:bg-white dark:hover:bg-[#131A26] transition">5 Năm Tích Lũy</button>
            </div>

            <!-- Right Controls: Currency + Language + Theme Toggle -->
            <div class="flex items-center gap-2 flex-wrap">
                <!-- Currency Selector (8 Currencies) -->
                <div class="relative">
                    <select id="currency-select" aria-label="Loại tiền tệ / Currency"
                            class="appearance-none bg-[#F6F5F0] dark:bg-[#0B0F17] hover:bg-stone-200/70 dark:hover:bg-slate-800 text-stone-800 dark:text-slate-100 text-xs font-mono font-bold rounded-xl pl-3 pr-7 py-2 border border-[#E5E2D9] dark:border-[#222D40] focus:outline-none focus:ring-2 focus:ring-[#0F5132] dark:focus:ring-[#10B981] transition cursor-pointer">
                        <option value="VND" selected>VND (₫)</option>
                        <option value="USD">USD ($)</option>
                        <option value="CAD">CAD (CA$)</option>
                        <option value="EUR">EUR (€)</option>
                        <option value="GBP">GBP (£)</option>
                        <option value="JPY">JPY (¥)</option>
                        <option value="SGD">SGD (S$)</option>
                        <option value="KRW">KRW (₩)</option>
                    </select>
                    <svg class="w-3.5 h-3.5 text-stone-500 dark:text-slate-400 absolute right-2.5 top-1/2 -translate-y-1/2 pointer-events-none" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7" />
                    </svg>
                </div>

                <!-- Language Switcher -->
                <div class="inline-flex items-center p-1 bg-[#F6F5F0] dark:bg-[#0B0F17] rounded-xl border border-[#E5E2D9] dark:border-[#222D40]" role="group" aria-label="Language Switcher">
                    <button type="button" id="lang-vi" data-lang="vi" class="lang-btn px-2.5 py-1 text-xs font-bold rounded-lg bg-white dark:bg-[#131A26] text-[#0F5132] dark:text-[#10B981] shadow-2xs transition">Tiếng Việt</button>
                    <button type="button" id="lang-en" data-lang="en" class="lang-btn px-2.5 py-1 text-xs font-semibold rounded-lg text-stone-600 dark:text-slate-400 hover:text-stone-900 dark:hover:text-white transition">English</button>
                </div>

                <!-- Light/Dark Theme Switcher -->
                <button type="button" id="theme-toggle-btn" title="Đổi giao diện Sáng / Tối" aria-label="Toggle Theme"
                        class="p-2 rounded-xl bg-[#F6F5F0] dark:bg-[#0B0F17] hover:bg-stone-200/70 dark:hover:bg-slate-800 text-stone-700 dark:text-amber-400 border border-[#E5E2D9] dark:border-[#222D40] transition active:scale-95">
                    <!-- Sun icon (shown in Dark Mode) -->
                    <svg id="icon-sun" class="w-4 h-4 hidden dark:block" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" d="M12 3v2.25m6.364.386l-1.591 1.591M21 12h-2.25m-.386 6.364l-1.591-1.591M12 18.75V21m-4.773-4.227l-1.591 1.591M5.25 12H3m4.227-4.773L5.636 5.636M15.75 12a3.75 3.75 0 11-7.5 0 3.75 3.75 0 017.5 0z" />
                    </svg>
                    <!-- Moon icon (shown in Light Mode) -->
                    <svg id="icon-moon" class="w-4 h-4 block dark:hidden" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" d="M21.752 15.002A9.718 9.718 0 0118 15.75c-5.385 0-9.75-4.365-9.75-9.75 0-1.33.266-2.597.748-3.752A9.753 9.753 0 003 11.25C3 16.635 7.365 21 12.75 21a9.753 9.753 0 009.002-5.998z" />
                    </svg>
                </button>
            </div>
        </div>
    </header>

    <!-- MAIN BENTO WORKSPACE -->
    <main class="flex-1 max-w-7xl w-full mx-auto px-3 sm:px-6 py-5 sm:py-6 space-y-5">

        <!-- Mobile/Tablet Scenario Bar -->
        <div class="flex xl:hidden items-center justify-between gap-2 bg-white dark:bg-[#131A26] border border-[#E5E2D9] dark:border-[#222D40] rounded-2xl px-4 py-2.5">
            <span id="scenario-label-mobile" class="text-xs font-semibold text-stone-500 dark:text-slate-400">Kịch bản nhanh:</span>
            <div class="flex items-center gap-1.5">
                <button type="button" data-scenario="6m" class="scenario-chip px-2.5 py-1 text-xs font-semibold rounded-lg bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-700 dark:text-slate-300 border border-[#E5E2D9] dark:border-[#222D40] transition">6 Tháng</button>
                <button type="button" data-scenario="1y" class="scenario-chip px-2.5 py-1 text-xs font-semibold rounded-lg bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-700 dark:text-slate-300 border border-[#E5E2D9] dark:border-[#222D40] transition">1 Năm</button>
                <button type="button" data-scenario="5y" class="scenario-chip px-2.5 py-1 text-xs font-semibold rounded-lg bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-700 dark:text-slate-300 border border-[#E5E2D9] dark:border-[#222D40] transition">5 Năm Tích Lũy</button>
            </div>
        </div>

        <!-- 2. TOP BENTO HERO SECTION (Output Display 5 cols + Interactive SVG Chart 7 cols) -->
        <section class="grid grid-cols-1 lg:grid-cols-12 gap-5 items-stretch">

            <!-- LEFT HERO CARD (5 cols): Total Received Money & Breakdown Tiles -->
            <div class="lg:col-span-5 bg-white dark:bg-[#131A26] border border-[#E5E2D9] dark:border-[#222D40] rounded-3xl p-5 sm:p-6 shadow-xs flex flex-col justify-between relative overflow-hidden">
                <!-- Subtle top accent bar -->
                <div class="absolute top-0 inset-x-0 h-1 bg-gradient-to-r from-[#0F5132] via-emerald-600 to-[#D97706] dark:from-[#10B981] dark:to-[#F59E0B]"></div>

                <div class="space-y-4">
                    <!-- Header row & Copy action -->
                    <div class="flex items-start justify-between gap-2 pt-1">
                        <div>
                            <span id="hero-eyebrow" class="text-[11px] font-bold uppercase tracking-wider text-[#0F5132] dark:text-[#10B981] block">Tổng tiền nhận được (Gốc + Lãi)</span>
                            <span id="hero-summary-pill" class="inline-block mt-1.5 text-xs font-medium px-2.5 py-0.5 rounded-full bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-600 dark:text-slate-300 border border-[#E5E2D9] dark:border-[#222D40]">
                                Lãi kép • 12 Tháng
                            </span>
                        </div>
                        <button type="button" id="copy-total-btn"
                                class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl text-xs font-semibold bg-[#F6F5F0] dark:bg-[#0B0F17] hover:bg-stone-200/70 dark:hover:bg-slate-800 text-stone-700 dark:text-slate-300 border border-[#E5E2D9] dark:border-[#222D40] transition active:scale-95 shrink-0">
                            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                                <path stroke-linecap="round" stroke-linejoin="round" d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z" />
                            </svg>
                            <span id="copy-btn-label">Sao chép</span>
                        </button>
                    </div>

                    <!-- Primary Hero Number -->
                    <div class="py-1">
                        <div id="hero-total-value" class="font-mono text-3xl sm:text-4xl xl:text-[40px] font-bold tracking-tight tabular-nums text-stone-900 dark:text-white leading-tight break-all">
                            106.697.185 ₫
                        </div>
                    </div>

                    <!-- Horizontal Stacked Proportion Bar (Principal % vs Interest %) -->
                    <div class="space-y-2 pt-1">
                        <div class="flex items-center justify-between text-xs font-semibold">
                            <span class="flex items-center gap-1.5 text-stone-700 dark:text-slate-300 tabular-nums">
                                <span class="w-2.5 h-2.5 rounded-xs bg-[#0F5132] dark:bg-[#10B981]"></span>
                                <span id="prop-principal-label">Tiền gốc: 93.7%</span>
                            </span>
                            <span class="flex items-center gap-1.5 text-[#D97706] dark:text-[#F59E0B] tabular-nums">
                                <span class="w-2.5 h-2.5 rounded-xs bg-[#D97706] dark:bg-[#F59E0B]"></span>
                                <span id="prop-interest-label">Tiền lãi: 6.3%</span>
                            </span>
                        </div>
                        <div class="w-full h-3 bg-[#F6F5F0] dark:bg-[#0B0F17] rounded-full overflow-hidden flex p-0.5 border border-[#E5E2D9] dark:border-[#222D40]">
                            <div id="prop-principal-bar" class="h-full bg-[#0F5132] dark:bg-[#10B981] rounded-l-full transition-all duration-300" style="width: 93.7%"></div>
                            <div id="prop-interest-bar" class="h-full bg-[#D97706] dark:bg-[#F59E0B] rounded-r-full transition-all duration-300" style="width: 6.3%"></div>
                        </div>
                    </div>
                </div>

                <!-- 3 Structured Stat Tiles -->
                <div class="grid grid-cols-1 sm:grid-cols-3 lg:grid-cols-1 xl:grid-cols-3 gap-2.5 mt-6 pt-5 border-t border-[#E5E2D9] dark:border-[#222D40]">
                    <!-- Tile 1: Principal -->
                    <div class="p-3 rounded-2xl bg-[#F6F5F0] dark:bg-[#0B0F17] border border-[#E5E2D9] dark:border-[#222D40]">
                        <span id="stat-principal-title" class="text-[11px] font-semibold text-stone-500 dark:text-slate-400 block">Tiền gốc</span>
                        <span id="stat-principal-val" class="font-mono text-sm font-bold tabular-nums text-stone-900 dark:text-slate-100 mt-1 block truncate">
                            100.000.000 ₫
                        </span>
                    </div>

                    <!-- Tile 2: Interest Earned -->
                    <div class="p-3 rounded-2xl bg-amber-50/70 dark:bg-amber-950/25 border border-amber-200/80 dark:border-amber-700/40">
                        <div class="flex items-center justify-between gap-1">
                            <span id="stat-interest-title" class="text-[11px] font-semibold text-amber-900 dark:text-amber-300">Tiền lãi</span>
                            <span id="stat-return-badge" class="font-mono text-[10px] font-bold px-1.5 py-0.5 rounded bg-amber-200/70 dark:bg-amber-500/20 text-amber-900 dark:text-amber-300 tabular-nums">
                                +6.70%
                            </span>
                        </div>
                        <span id="stat-interest-val" class="font-mono text-sm font-bold tabular-nums text-[#D97706] dark:text-[#F59E0B] mt-1 block truncate">
                            +6.697.185 ₫
                        </span>
                    </div>

                    <!-- Tile 3: Effective APY -->
                    <div class="p-3 rounded-2xl bg-emerald-50/70 dark:bg-emerald-950/25 border border-emerald-200/80 dark:border-emerald-700/40">
                        <span id="stat-apy-title" class="text-[11px] font-semibold text-emerald-900 dark:text-emerald-300 block">Lãi suất thực tế/năm</span>
                        <span id="stat-apy-val" class="font-mono text-sm font-bold tabular-nums text-[#0F5132] dark:text-[#10B981] mt-1 block">
                            6.70%
                        </span>
                    </div>
                </div>
            </div>

            <!-- RIGHT CHART CARD (7 cols): Interactive SVG Stacked Area & Milestone Growth Chart -->
            <div class="lg:col-span-7 bg-white dark:bg-[#131A26] border border-[#E5E2D9] dark:border-[#222D40] rounded-3xl p-5 sm:p-6 shadow-xs flex flex-col justify-between">
                <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
                    <div>
                        <h2 id="chart-heading" class="text-base font-bold text-stone-900 dark:text-white">Biểu đồ tăng trưởng tích lũy</h2>
                        <p id="chart-subheading" class="text-xs text-stone-500 dark:text-slate-400">Di chuột hoặc chạm vào từng mốc thời gian để xem chi tiết số dư</p>
                    </div>
                    <div class="flex items-center gap-3 text-xs font-semibold">
                        <span class="flex items-center gap-1.5 text-stone-700 dark:text-slate-300">
                            <span class="w-2.5 h-2.5 rounded-full bg-[#0F5132] dark:bg-[#10B981]"></span>
                            <span id="chart-legend-principal">Tiền gốc</span>
                        </span>
                        <span class="flex items-center gap-1.5 text-stone-700 dark:text-slate-300">
                            <span class="w-2.5 h-2.5 rounded-full bg-[#D97706] dark:bg-[#F59E0B]"></span>
                            <span id="chart-legend-interest">Lãi tích lũy</span>
                        </span>
                    </div>
                </div>

                <!-- Interactive Chart Container -->
                <div id="chart-wrapper" class="relative w-full h-64 sm:h-72 select-none">
                    <svg id="growth-svg" class="w-full h-full overflow-visible" viewBox="0 0 680 260" preserveAspectRatio="none" aria-label="Biểu đồ tăng trưởng tiền gửi">
                        <defs>
                            <linearGradient id="gradPrincipalLight" x1="0" y1="0" x2="0" y2="1">
                                <stop offset="0%" stop-color="#0F5132" stop-opacity="0.22" />
                                <stop offset="100%" stop-color="#0F5132" stop-opacity="0.03" />
                            </linearGradient>
                            <linearGradient id="gradInterestLight" x1="0" y1="0" x2="0" y2="1">
                                <stop offset="0%" stop-color="#D97706" stop-opacity="0.34" />
                                <stop offset="100%" stop-color="#D97706" stop-opacity="0.05" />
                            </linearGradient>
                            <linearGradient id="gradPrincipalDark" x1="0" y1="0" x2="0" y2="1">
                                <stop offset="0%" stop-color="#10B981" stop-opacity="0.25" />
                                <stop offset="100%" stop-color="#10B981" stop-opacity="0.03" />
                            </linearGradient>
                            <linearGradient id="gradInterestDark" x1="0" y1="0" x2="0" y2="1">
                                <stop offset="0%" stop-color="#F59E0B" stop-opacity="0.35" />
                                <stop offset="100%" stop-color="#F59E0B" stop-opacity="0.05" />
                            </linearGradient>
                        </defs>
                        <!-- Gridlines, Areas, Lines & Milestone Nodes rendered dynamically -->
                        <g id="svg-grid-layer"></g>
                        <g id="svg-area-layer"></g>
                        <g id="svg-line-layer"></g>
                        <g id="svg-hover-layer"></g>
                    </svg>

                    <!-- Floating Interactive Tooltip -->
                    <div id="chart-tooltip" class="hidden pointer-events-none absolute z-20 top-2 left-2 bg-stone-900/95 dark:bg-slate-950/95 text-white rounded-2xl p-3 shadow-lg border border-stone-700 dark:border-slate-700 text-xs min-w-[195px] transition-transform duration-75">
                        <div id="tt-period" class="font-bold text-emerald-400 border-b border-white/10 pb-1.5 mb-1.5">Tháng 6</div>
                        <div class="space-y-1 font-mono tabular-nums text-[11px]">
                            <div class="flex justify-between gap-4">
                                <span id="tt-label-p" class="text-slate-300 font-sans">Tiền gốc:</span>
                                <span id="tt-val-p" class="font-semibold">100.000.000 ₫</span>
                            </div>
                            <div class="flex justify-between gap-4">
                                <span id="tt-label-i" class="text-amber-300 font-sans">Lãi tích lũy:</span>
                                <span id="tt-val-i" class="font-semibold text-amber-400">+3.294.000 ₫</span>
                            </div>
                            <div class="flex justify-between gap-4 pt-1 border-t border-white/10 font-bold text-white">
                                <span id="tt-label-t" class="font-sans">Tổng số dư:</span>
                                <span id="tt-val-t">103.294.000 ₫</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- 3. MIDDLE BENTO CONTROL DECK (3-Column Input Cards) -->
        <section class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">

            <!-- CARD 1: Deposit Amount (Số tiền gửi) -->
            <div class="bg-white dark:bg-[#131A26] border border-[#E5E2D9] dark:border-[#222D40] rounded-3xl p-5 shadow-xs flex flex-col justify-between space-y-4">
                <div class="space-y-3">
                    <div class="flex items-center justify-between">
                        <div class="flex items-center gap-2">
                            <span class="w-6 h-6 rounded-lg bg-[#0F5132]/10 dark:bg-[#10B981]/15 text-[#0F5132] dark:text-[#10B981] font-mono text-xs font-bold flex items-center justify-center">01</span>
                            <label id="card1-title" for="principal-input" class="text-sm font-bold text-stone-900 dark:text-white">Số tiền gửi</label>
                        </div>
                        <button type="button" id="reset-btn" class="text-xs font-semibold text-stone-500 dark:text-slate-400 hover:text-[#0F5132] dark:hover:text-[#10B981] underline underline-offset-2 transition">
                            Đặt lại
                        </button>
                    </div>

                    <!-- Formatted Numeric Input -->
                    <div class="relative flex items-center">
                        <span id="input-currency-badge" class="absolute left-3.5 font-mono text-xs font-bold px-2 py-1 rounded-lg bg-[#F6F5F0] dark:bg-[#0B0F17] text-[#0F5132] dark:text-[#10B981] border border-[#E5E2D9] dark:border-[#222D40] select-none">₫</span>
                        <input id="principal-input" type="text" inputmode="decimal" value="100.000.000"
                               class="w-full pl-16 pr-9 py-3.5 font-mono text-lg font-bold tabular-nums bg-[#F6F5F0]/70 dark:bg-[#0B0F17] text-stone-900 dark:text-white border border-[#E5E2D9] dark:border-[#222D40] rounded-2xl focus:bg-white dark:focus:bg-[#131A26] focus:outline-none focus:ring-2 focus:ring-[#0F5132] dark:focus:ring-[#10B981] transition"
                               placeholder="0">
                        <button type="button" id="clear-amount-btn" title="Xóa" class="absolute right-3 p-1 rounded-lg text-stone-400 hover:text-stone-700 dark:hover:text-slate-200 transition">
                            <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                                <path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12" />
                            </svg>
                        </button>
                    </div>
                </div>

                <!-- 4 Currency-Aware Quick-Add Buttons -->
                <div class="space-y-1.5">
                    <span id="quick-add-caption" class="text-[11px] font-semibold text-stone-500 dark:text-slate-400 block">Cộng nhanh số tiền:</span>
                    <div class="grid grid-cols-2 gap-2" id="quick-add-grid">
                        <button type="button" data-idx="0" class="quick-add-btn py-2 px-2.5 font-mono text-xs font-semibold rounded-xl bg-[#F6F5F0] dark:bg-[#0B0F17] hover:bg-emerald-50 dark:hover:bg-emerald-950/40 text-stone-700 dark:text-slate-200 hover:text-[#0F5132] dark:hover:text-[#10B981] border border-[#E5E2D9] dark:border-[#222D40] transition active:scale-95 tabular-nums truncate">+10.000.000</button>
                        <button type="button" data-idx="1" class="quick-add-btn py-2 px-2.5 font-mono text-xs font-semibold rounded-xl bg-[#F6F5F0] dark:bg-[#0B0F17] hover:bg-emerald-50 dark:hover:bg-emerald-950/40 text-stone-700 dark:text-slate-200 hover:text-[#0F5132] dark:hover:text-[#10B981] border border-[#E5E2D9] dark:border-[#222D40] transition active:scale-95 tabular-nums truncate">+50.000.000</button>
                        <button type="button" data-idx="2" class="quick-add-btn py-2 px-2.5 font-mono text-xs font-semibold rounded-xl bg-[#F6F5F0] dark:bg-[#0B0F17] hover:bg-emerald-50 dark:hover:bg-emerald-950/40 text-stone-700 dark:text-slate-200 hover:text-[#0F5132] dark:hover:text-[#10B981] border border-[#E5E2D9] dark:border-[#222D40] transition active:scale-95 tabular-nums truncate">+100.000.000</button>
                        <button type="button" data-idx="3" class="quick-add-btn py-2 px-2.5 font-mono text-xs font-semibold rounded-xl bg-[#F6F5F0] dark:bg-[#0B0F17] hover:bg-emerald-50 dark:hover:bg-emerald-950/40 text-stone-700 dark:text-slate-200 hover:text-[#0F5132] dark:hover:text-[#10B981] border border-[#E5E2D9] dark:border-[#222D40] transition active:scale-95 tabular-nums truncate">+500.000.000</button>
                    </div>
                </div>
            </div>

            <!-- CARD 2: Term & Annual Interest Rate (Kỳ hạn & Lãi suất) -->
            <div class="bg-white dark:bg-[#131A26] border border-[#E5E2D9] dark:border-[#222D40] rounded-3xl p-5 shadow-xs flex flex-col justify-between space-y-4">
                <!-- Term Section -->
                <div class="space-y-2.5">
                    <div class="flex items-center justify-between">
                        <div class="flex items-center gap-2">
                            <span class="w-6 h-6 rounded-lg bg-[#0F5132]/10 dark:bg-[#10B981]/15 text-[#0F5132] dark:text-[#10B981] font-mono text-xs font-bold flex items-center justify-center">02</span>
                            <label id="card2-term-title" for="term-input" class="text-sm font-bold text-stone-900 dark:text-white">Kỳ hạn & Lãi suất</label>
                        </div>
                        <span id="term-equiv-text" class="font-mono text-[11px] font-medium text-stone-500 dark:text-slate-400 tabular-nums">= 1 năm</span>
                    </div>

                    <div class="flex gap-2">
                        <input id="term-input" type="number" min="1" max="600" step="1" value="12"
                               class="w-full px-3.5 py-2.5 font-mono text-base font-bold tabular-nums bg-[#F6F5F0]/70 dark:bg-[#0B0F17] text-stone-900 dark:text-white border border-[#E5E2D9] dark:border-[#222D40] rounded-xl focus:bg-white dark:focus:bg-[#131A26] focus:outline-none focus:ring-2 focus:ring-[#0F5132] dark:focus:ring-[#10B981] transition">
                        <div class="inline-flex p-1 bg-[#F6F5F0] dark:bg-[#0B0F17] rounded-xl border border-[#E5E2D9] dark:border-[#222D40] shrink-0">
                            <button type="button" id="unit-months" data-unit="months" class="unit-btn px-3 py-1 text-xs font-bold rounded-lg bg-white dark:bg-[#131A26] text-[#0F5132] dark:text-[#10B981] shadow-2xs transition">Tháng</button>
                            <button type="button" id="unit-years" data-unit="years" class="unit-btn px-3 py-1 text-xs font-semibold rounded-lg text-stone-600 dark:text-slate-400 transition">Năm</button>
                        </div>
                    </div>

                    <!-- Quick Term Chips (1, 3, 6, 12, 24, 36, 60) -->
                    <div class="flex flex-wrap gap-1.5" id="term-chips-row">
                        <button type="button" data-term="1" class="term-chip px-2 py-1 font-mono text-xs font-semibold rounded-lg border border-[#E5E2D9] dark:border-[#222D40] bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-700 dark:text-slate-300 transition">1</button>
                        <button type="button" data-term="3" class="term-chip px-2 py-1 font-mono text-xs font-semibold rounded-lg border border-[#E5E2D9] dark:border-[#222D40] bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-700 dark:text-slate-300 transition">3</button>
                        <button type="button" data-term="6" class="term-chip px-2 py-1 font-mono text-xs font-semibold rounded-lg border border-[#E5E2D9] dark:border-[#222D40] bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-700 dark:text-slate-300 transition">6</button>
                        <button type="button" data-term="12" class="term-chip px-2 py-1 font-mono text-xs font-bold rounded-lg border border-[#0F5132] dark:border-[#10B981] bg-emerald-50 dark:bg-emerald-950/40 text-[#0F5132] dark:text-[#10B981] transition">12</button>
                        <button type="button" data-term="24" class="term-chip px-2 py-1 font-mono text-xs font-semibold rounded-lg border border-[#E5E2D9] dark:border-[#222D40] bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-700 dark:text-slate-300 transition">24</button>
                        <button type="button" data-term="36" class="term-chip px-2 py-1 font-mono text-xs font-semibold rounded-lg border border-[#E5E2D9] dark:border-[#222D40] bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-700 dark:text-slate-300 transition">36</button>
                        <button type="button" data-term="60" class="term-chip px-2 py-1 font-mono text-xs font-semibold rounded-lg border border-[#E5E2D9] dark:border-[#222D40] bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-700 dark:text-slate-300 transition">60</button>
                    </div>
                </div>

                <!-- Annual Interest Rate Section -->
                <div class="space-y-2 pt-2 border-t border-[#E5E2D9] dark:border-[#222D40]">
                    <div class="flex items-center justify-between">
                        <label id="card2-rate-label" for="rate-input" class="text-xs font-bold text-stone-700 dark:text-slate-300">Lãi suất (%/năm)</label>
                        <div class="relative w-24">
                            <input id="rate-input" type="number" min="0.1" max="100" step="0.1" value="6.8"
                                   class="w-full pl-2.5 pr-6 py-1 text-right font-mono text-sm font-bold tabular-nums bg-emerald-50/70 dark:bg-emerald-950/30 text-[#0F5132] dark:text-[#10B981] border border-emerald-200 dark:border-emerald-800 rounded-lg focus:outline-none focus:ring-2 focus:ring-[#0F5132] dark:focus:ring-[#10B981]">
                            <span class="absolute right-2 top-1/2 -translate-y-1/2 font-mono text-xs font-bold text-[#0F5132] dark:text-[#10B981]">%</span>
                        </div>
                    </div>

                    <input id="rate-slider" type="range" min="0.1" max="20" step="0.1" value="6.8" class="w-full" aria-label="Interest Rate Slider">

                    <div class="flex items-center justify-between gap-1">
                        <button type="button" data-rate="4.5" class="rate-chip flex-1 py-1 font-mono text-[11px] font-semibold rounded-lg border border-[#E5E2D9] dark:border-[#222D40] bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-600 dark:text-slate-300 transition">4.5%</button>
                        <button type="button" data-rate="5.5" class="rate-chip flex-1 py-1 font-mono text-[11px] font-semibold rounded-lg border border-[#E5E2D9] dark:border-[#222D40] bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-600 dark:text-slate-300 transition">5.5%</button>
                        <button type="button" data-rate="6.8" class="rate-chip flex-1 py-1 font-mono text-[11px] font-bold rounded-lg border border-[#0F5132] dark:border-[#10B981] bg-emerald-50 dark:bg-emerald-950/40 text-[#0F5132] dark:text-[#10B981] transition">6.8%</button>
                        <button type="button" data-rate="8.5" class="rate-chip flex-1 py-1 font-mono text-[11px] font-semibold rounded-lg border border-[#E5E2D9] dark:border-[#222D40] bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-600 dark:text-slate-300 transition">8.5%</button>
                    </div>
                </div>
            </div>

            <!-- CARD 3: Interest Type & Live Formula Advantage (Hình thức tính lãi) -->
            <div class="md:col-span-2 lg:col-span-1 bg-white dark:bg-[#131A26] border border-[#E5E2D9] dark:border-[#222D40] rounded-3xl p-5 shadow-xs flex flex-col justify-between space-y-3.5">
                <div class="space-y-3">
                    <div class="flex items-center gap-2">
                        <span class="w-6 h-6 rounded-lg bg-[#0F5132]/10 dark:bg-[#10B981]/15 text-[#0F5132] dark:text-[#10B981] font-mono text-xs font-bold flex items-center justify-center">03</span>
                        <span id="card3-title" class="text-sm font-bold text-stone-900 dark:text-white">Hình thức tính lãi</span>
                    </div>

                    <!-- Two Large Interactive Selection Cards -->
                    <div class="grid grid-cols-2 gap-2.5">
                        <button type="button" id="method-simple" data-method="simple"
                                class="method-card text-left p-3 rounded-2xl border transition-all">
                            <div class="flex items-center justify-between mb-1">
                                <span id="simple-card-title" class="text-xs font-bold">Lãi đơn</span>
                                <span class="method-radio w-3.5 h-3.5 rounded-full border flex items-center justify-center">
                                    <span class="w-1.5 h-1.5 rounded-full"></span>
                                </span>
                            </div>
                            <p id="simple-card-desc" class="text-[11px] leading-snug opacity-80">Tính lãi trên tiền gốc ban đầu</p>
                        </button>

                        <button type="button" id="method-compound" data-method="compound"
                                class="method-card text-left p-3 rounded-2xl border transition-all">
                            <div class="flex items-center justify-between mb-1">
                                <span id="compound-card-title" class="text-xs font-bold">Lãi kép</span>
                                <span class="method-radio w-3.5 h-3.5 rounded-full border flex items-center justify-center">
                                    <span class="w-1.5 h-1.5 rounded-full"></span>
                                </span>
                            </div>
                            <p id="compound-card-desc" class="text-[11px] leading-snug opacity-80">Lãi nhập gốc sinh lãi tiếp</p>
                        </button>
                    </div>

                    <!-- Compounding Frequency Selector -->
                    <div id="freq-container" class="transition-all duration-200">
                        <label id="freq-label" for="compound-freq" class="block text-[11px] font-semibold text-stone-500 dark:text-slate-400 mb-1">Chu kỳ ghép lãi:</label>
                        <div class="relative">
                            <select id="compound-freq" class="w-full appearance-none bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-800 dark:text-slate-100 text-xs font-semibold rounded-xl px-3 py-2 pr-8 border border-[#E5E2D9] dark:border-[#222D40] focus:outline-none focus:ring-2 focus:ring-[#0F5132] dark:focus:ring-[#10B981] cursor-pointer">
                                <option value="12" selected>Hàng tháng (Monthly)</option>
                                <option value="4">Hàng quý (Quarterly)</option>
                                <option value="2">6 tháng (Semi-Annually)</option>
                                <option value="1">Hàng năm (Annually)</option>
                            </select>
                            <svg class="w-3.5 h-3.5 text-stone-500 dark:text-slate-400 absolute right-2.5 top-1/2 -translate-y-1/2 pointer-events-none" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                                <path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7" />
                            </svg>
                        </div>
                    </div>
                </div>

                <!-- Live Formula & Advantage Callout -->
                <div class="p-3 rounded-2xl bg-[#F6F5F0] dark:bg-[#0B0F17] border border-[#E5E2D9] dark:border-[#222D40] space-y-1.5">
                    <div id="formula-line" class="font-mono text-[11px] font-semibold text-[#0F5132] dark:text-[#10B981] overflow-x-auto whitespace-nowrap">
                        A = 100.000.000 × (1 + 0.068/12)^12
                    </div>
                    <p id="advantage-callout" class="text-[11px] text-stone-600 dark:text-slate-300 leading-snug">
                        Lãi kép giúp bạn nhận nhiều hơn <strong class="font-mono text-[#D97706] dark:text-[#F59E0B]">+215.921 ₫</strong> so với lãi đơn.
                    </p>
                </div>
            </div>
        </section>

        <!-- 4. BOTTOM TABBED SECTION (Detailed Schedule & Method Comparison) -->
        <section class="bg-white dark:bg-[#131A26] border border-[#E5E2D9] dark:border-[#222D40] rounded-3xl shadow-xs overflow-hidden">
            <!-- Tab Navigation Header -->
            <div class="px-5 sm:px-6 pt-4 pb-3 border-b border-[#E5E2D9] dark:border-[#222D40] flex flex-wrap items-center justify-between gap-3">
                <div class="inline-flex p-1 bg-[#F6F5F0] dark:bg-[#0B0F17] rounded-xl border border-[#E5E2D9] dark:border-[#222D40]" role="tablist">
                    <button type="button" id="tab-btn-schedule" data-tab="schedule" role="tab" aria-selected="true"
                            class="tab-btn px-3.5 py-1.5 text-xs font-bold rounded-lg bg-white dark:bg-[#131A26] text-[#0F5132] dark:text-[#10B981] shadow-2xs transition">
                        Bảng chi tiết từng kỳ
                    </button>
                    <button type="button" id="tab-btn-compare" data-tab="compare" role="tab" aria-selected="false"
                            class="tab-btn px-3.5 py-1.5 text-xs font-semibold rounded-lg text-stone-600 dark:text-slate-400 hover:text-stone-900 dark:hover:text-white transition">
                        So sánh Lãi đơn vs. Lãi kép
                    </button>
                </div>

                <!-- Right Action: Export CSV (visible on Schedule tab) -->
                <div id="schedule-actions" class="flex items-center gap-2">
                    <span id="schedule-granularity-pill" class="text-[11px] font-semibold px-2.5 py-1 rounded-lg bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-600 dark:text-slate-300 border border-[#E5E2D9] dark:border-[#222D40]">
                        Theo tháng
                    </span>
                    <button type="button" id="export-csv-btn"
                            class="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-xl text-xs font-bold bg-[#0F5132] dark:bg-[#10B981] hover:bg-[#0A3622] dark:hover:bg-emerald-400 text-white dark:text-slate-950 transition active:scale-95">
                        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
                        </svg>
                        <span id="export-csv-label">Xuất CSV</span>
                    </button>
                </div>
            </div>

            <!-- TAB 1 PANEL: Period-by-Period Schedule Table -->
            <div id="panel-schedule" class="overflow-x-auto max-h-80 bento-scroll">
                <table class="w-full text-left border-collapse">
                    <thead class="bg-[#F6F5F0] dark:bg-[#0B0F17] sticky top-0 z-10 border-b border-[#E5E2D9] dark:border-[#222D40] text-[11px] font-bold uppercase tracking-wider text-stone-500 dark:text-slate-400">
                        <tr>
                            <th id="th-period" class="py-3 px-5 whitespace-nowrap">Kỳ</th>
                            <th id="th-start" class="py-3 px-4 text-right whitespace-nowrap">Số dư đầu kỳ</th>
                            <th id="th-interest" class="py-3 px-4 text-right whitespace-nowrap">Lãi trong kỳ</th>
                            <th id="th-cumulative" class="py-3 px-4 text-right whitespace-nowrap">Lãi tích lũy</th>
                            <th id="th-end" class="py-3 px-5 text-right whitespace-nowrap">Tổng cuối kỳ</th>
                        </tr>
                    </thead>
                    <tbody id="schedule-tbody" class="divide-y divide-[#E5E2D9]/70 dark:divide-[#222D40] font-mono text-xs sm:text-sm tabular-nums">
                        <!-- Dynamically rendered -->
                    </tbody>
                </table>
            </div>

            <!-- TAB 2 PANEL: Simple vs. Compound Side-by-Side Comparison -->
            <div id="panel-compare" class="hidden p-5 sm:p-6">
                <div class="grid grid-cols-1 md:grid-cols-3 gap-4 items-stretch">
                    <!-- Simple Interest Card -->
                    <div id="cmp-simple-card" class="p-5 rounded-2xl bg-[#F6F5F0] dark:bg-[#0B0F17] border border-[#E5E2D9] dark:border-[#222D40] flex flex-col justify-between space-y-4">
                        <div>
                            <div class="flex items-center justify-between">
                                <span id="cmp-simple-heading" class="text-sm font-bold text-stone-900 dark:text-white">Lãi đơn (Simple)</span>
                                <span class="font-mono text-[11px] font-semibold px-2 py-0.5 rounded bg-stone-200/80 dark:bg-slate-800 text-stone-700 dark:text-slate-300">P × (1 + rt)</span>
                            </div>
                            <div class="mt-4 space-y-2.5 text-xs">
                                <div class="flex justify-between">
                                    <span id="cmp-s-p-lbl" class="text-stone-500 dark:text-slate-400">Tiền gốc:</span>
                                    <span id="cmp-s-p-val" class="font-mono font-semibold text-stone-800 dark:text-slate-200 tabular-nums">100.000.000 ₫</span>
                                </div>
                                <div class="flex justify-between">
                                    <span id="cmp-s-i-lbl" class="text-stone-500 dark:text-slate-400">Tổng tiền lãi:</span>
                                    <span id="cmp-s-i-val" class="font-mono font-bold text-[#D97706] dark:text-[#F59E0B] tabular-nums">+6.800.000 ₫</span>
                                </div>
                            </div>
                        </div>
                        <div class="pt-3 border-t border-[#E5E2D9] dark:border-[#222D40] flex items-baseline justify-between">
                            <span id="cmp-s-t-lbl" class="text-xs font-bold text-stone-700 dark:text-slate-300">Tổng nhận được:</span>
                            <span id="cmp-s-t-val" class="font-mono text-base font-extrabold text-stone-900 dark:text-white tabular-nums">106.800.000 ₫</span>
                        </div>
                    </div>

                    <!-- Compound Interest Card -->
                    <div id="cmp-compound-card" class="p-5 rounded-2xl bg-emerald-50/60 dark:bg-emerald-950/25 border-2 border-[#0F5132] dark:border-[#10B981] flex flex-col justify-between space-y-4">
                        <div>
                            <div class="flex items-center justify-between">
                                <span id="cmp-compound-heading" class="text-sm font-bold text-[#0F5132] dark:text-[#10B981]">Lãi kép (Compound)</span>
                                <span class="font-mono text-[11px] font-semibold px-2 py-0.5 rounded bg-emerald-200/70 dark:bg-emerald-900/50 text-[#0F5132] dark:text-[#10B981]">P × (1 + r/n)^nt</span>
                            </div>
                            <div class="mt-4 space-y-2.5 text-xs">
                                <div class="flex justify-between">
                                    <span id="cmp-c-p-lbl" class="text-stone-600 dark:text-slate-400">Tiền gốc:</span>
                                    <span id="cmp-c-p-val" class="font-mono font-semibold text-stone-800 dark:text-slate-200 tabular-nums">100.000.000 ₫</span>
                                </div>
                                <div class="flex justify-between">
                                    <span id="cmp-c-i-lbl" class="text-stone-600 dark:text-slate-400">Tổng tiền lãi:</span>
                                    <span id="cmp-c-i-val" class="font-mono font-bold text-[#D97706] dark:text-[#F59E0B] tabular-nums">+7.015.921 ₫</span>
                                </div>
                            </div>
                        </div>
                        <div class="pt-3 border-t border-emerald-200 dark:border-emerald-800/60 flex items-baseline justify-between">
                            <span id="cmp-c-t-lbl" class="text-xs font-bold text-[#0F5132] dark:text-[#10B981]">Tổng nhận được:</span>
                            <span id="cmp-c-t-val" class="font-mono text-base font-extrabold text-[#0F5132] dark:text-[#10B981] tabular-nums">107.015.921 ₫</span>
                        </div>
                    </div>

                    <!-- Net Difference Highlight Card -->
                    <div class="p-5 rounded-2xl bg-amber-50/70 dark:bg-amber-950/20 border border-amber-200/90 dark:border-amber-700/40 flex flex-col justify-between space-y-3">
                        <div>
                            <span id="cmp-diff-eyebrow" class="text-[11px] font-bold uppercase tracking-wider text-amber-800 dark:text-amber-300 block">Chênh lệch lợi nhuận</span>
                            <div id="cmp-diff-val" class="font-mono text-2xl font-extrabold text-[#D97706] dark:text-[#F59E0B] tabular-nums mt-2">
                                +215.921 ₫
                            </div>
                            <p id="cmp-diff-desc" class="text-xs text-stone-600 dark:text-slate-300 mt-2 leading-relaxed">
                                Tiền lãi bổ sung nhờ hiệu ứng lãi nhập gốc định kỳ trong suốt thời gian gửi tiết kiệm.
                            </p>
                        </div>
                        <div class="text-[11px] font-mono font-semibold text-amber-900 dark:text-amber-300 bg-amber-100/80 dark:bg-amber-900/30 px-3 py-1.5 rounded-xl">
                            <span id="cmp-diff-pct-label">Tăng thêm:</span> <span id="cmp-diff-pct">+3.18%</span>
                        </div>
                    </div>
                </div>
            </div>
        </section>

    </main>

    <!-- Subtle Editorial Footer -->
    <footer id="footer-note" class="max-w-7xl w-full mx-auto px-4 sm:px-6 py-5 text-center text-xs text-stone-500 dark:text-slate-500">
        Lumina Savings Studio — Công cụ mô phỏng lãi suất tiết kiệm ngân hàng. Kết quả mang tính chất tham khảo.
    </footer>

    <script>
        (() => {
            // 1. Multi-Currency Definitions (8 Currencies)
            const CURRENCIES = {
                VND: {
                    locale: 'vi-VN', code: 'VND', symbol: '₫', decimals: 0,
                    defaults: { '6m': 50000000, '1y': 100000000, '5y': 300000000 },
                    increments: [
                        { val: 10000000, text: '+10.000.000' },
                        { val: 50000000, text: '+50.000.000' },
                        { val: 100000000, text: '+100.000.000' },
                        { val: 500000000, text: '+500.000.000' }
                    ]
                },
                USD: {
                    locale: 'en-US', code: 'USD', symbol: '$', decimals: 2,
                    defaults: { '6m': 5000, '1y': 10000, '5y': 25000 },
                    increments: [
                        { val: 500, text: '+500' },
                        { val: 1000, text: '+1,000' },
                        { val: 5000, text: '+5,000' },
                        { val: 10000, text: '+10,000' }
                    ]
                },
                CAD: {
                    locale: 'en-CA', code: 'CAD', symbol: 'CA$', decimals: 2,
                    defaults: { '6m': 5000, '1y': 10000, '5y': 25000 },
                    increments: [
                        { val: 500, text: '+500' },
                        { val: 1000, text: '+1,000' },
                        { val: 5000, text: '+5,000' },
                        { val: 10000, text: '+10,000' }
                    ]
                },
                EUR: {
                    locale: 'de-DE', code: 'EUR', symbol: '€', decimals: 2,
                    defaults: { '6m': 5000, '1y': 10000, '5y': 25000 },
                    increments: [
                        { val: 500, text: '+500' },
                        { val: 1000, text: '+1.000' },
                        { val: 5000, text: '+5.000' },
                        { val: 10000, text: '+10.000' }
                    ]
                },
                GBP: {
                    locale: 'en-GB', code: 'GBP', symbol: '£', decimals: 2,
                    defaults: { '6m': 5000, '1y': 10000, '5y': 25000 },
                    increments: [
                        { val: 500, text: '+500' },
                        { val: 1000, text: '+1,000' },
                        { val: 5000, text: '+5,000' },
                        { val: 10000, text: '+10,000' }
                    ]
                },
                JPY: {
                    locale: 'ja-JP', code: 'JPY', symbol: '¥', decimals: 0,
                    defaults: { '6m': 500000, '1y': 1000000, '5y': 3000000 },
                    increments: [
                        { val: 50000, text: '+50,000' },
                        { val: 100000, text: '+100,000' },
                        { val: 500000, text: '+500,000' },
                        { val: 1000000, text: '+1,000,000' }
                    ]
                },
                SGD: {
                    locale: 'en-SG', code: 'SGD', symbol: 'S$', decimals: 2,
                    defaults: { '6m': 5000, '1y': 10000, '5y': 25000 },
                    increments: [
                        { val: 500, text: '+500' },
                        { val: 1000, text: '+1,000' },
                        { val: 5000, text: '+5,000' },
                        { val: 10000, text: '+10,000' }
                    ]
                },
                KRW: {
                    locale: 'ko-KR', code: 'KRW', symbol: '₩', decimals: 0,
                    defaults: { '6m': 5000000, '1y': 10000000, '5y': 30000000 },
                    increments: [
                        { val: 500000, text: '+500,000' },
                        { val: 1000000, text: '+1,000,000' },
                        { val: 5000000, text: '+5,000,000' },
                        { val: 10000000, text: '+10,000,000' }
                    ]
                }
            };

            // 2. Bilingual Strings (Vietnamese & English)
            const I18N = {
                vi: {
                    docTitle: 'Lumina Savings — Studio Tính Lãi Tiết Kiệm',
                    headerTagline: 'Hoạch định tăng trưởng tiết kiệm',
                    scenarioLabel: 'Kịch bản nhanh:',
                    scenarios: { '6m': '6 Tháng', '1y': '1 Năm', '5y': '5 Năm Tích Lũy' },
                    heroEyebrow: 'Tổng tiền nhận được (Gốc + Lãi)',
                    copyBtn: 'Sao chép',
                    copiedBtn: 'Đã chép!',
                    propPrincipal: 'Tiền gốc',
                    propInterest: 'Tiền lãi',
                    statPrincipalTitle: 'Tiền gốc',
                    statInterestTitle: 'Tiền lãi',
                    statApyTitle: 'Lãi suất thực tế/năm',
                    chartHeading: 'Biểu đồ tăng trưởng tích lũy',
                    chartSubheading: 'Di chuột hoặc chạm vào từng mốc thời gian để xem chi tiết số dư',
                    chartLegendPrincipal: 'Tiền gốc',
                    chartLegendInterest: 'Lãi tích lũy',
                    ttPrincipal: 'Tiền gốc:',
                    ttInterest: 'Lãi tích lũy:',
                    ttTotal: 'Tổng số dư:',
                    card1Title: 'Số tiền gửi',
                    resetBtn: 'Đặt lại',
                    quickAddCaption: 'Cộng nhanh số tiền:',
                    card2Title: 'Kỳ hạn & Lãi suất',
                    unitMonths: 'Tháng',
                    unitYears: 'Năm',
                    monthWord: 'tháng',
                    yearWord: 'năm',
                    monthCap: 'Tháng',
                    yearCap: 'Năm',
                    card2RateLabel: 'Lãi suất (%/năm)',
                    card3Title: 'Hình thức tính lãi',
                    simpleTitle: 'Lãi đơn',
                    simpleDesc: 'Tính lãi trên tiền gốc ban đầu',
                    compoundTitle: 'Lãi kép',
                    compoundDesc: 'Lãi nhập gốc sinh lãi tiếp',
                    freqLabel: 'Chu kỳ ghép lãi:',
                    freqOptions: {
                        12: 'Hàng tháng (Monthly)',
                        4: 'Hàng quý (Quarterly)',
                        2: '6 tháng (Semi-Annually)',
                        1: 'Hàng năm (Annually)'
                    },
                    advantageCompound: (diff) => `Lãi kép giúp bạn nhận nhiều hơn <strong class="font-mono text-[#D97706] dark:text-[#F59E0B]">+${diff}</strong> so với lãi đơn.`,
                    advantageSimple: (diff) => `Nếu chuyển sang lãi kép, bạn sẽ nhận thêm <strong class="font-mono text-[#D97706] dark:text-[#F59E0B]">+${diff}</strong>.`,
                    tabSchedule: 'Bảng chi tiết từng kỳ',
                    tabCompare: 'So sánh Lãi đơn vs. Lãi kép',
                    granularityMonthly: 'Theo tháng',
                    granularityYearly: 'Theo năm',
                    exportCsv: 'Xuất CSV',
                    thPeriod: 'Kỳ',
                    thStart: 'Số dư đầu kỳ',
                    thInterest: 'Lãi trong kỳ',
                    thCumulative: 'Lãi tích lũy',
                    thEnd: 'Tổng cuối kỳ',
                    periodMonth: (m) => `Tháng ${m}`,
                    periodYear: (y) => `Năm ${y}`,
                    periodYearPartial: (y, m) => `Năm ${y} (${m} tháng)`,
                    cmpSimpleHeading: 'Lãi đơn (Simple)',
                    cmpCompoundHeading: 'Lãi kép (Compound)',
                    cmpPrincipalLbl: 'Tiền gốc:',
                    cmpInterestLbl: 'Tổng tiền lãi:',
                    cmpTotalLbl: 'Tổng nhận được:',
                    cmpDiffEyebrow: 'Chênh lệch lợi nhuận',
                    cmpDiffDesc: 'Tiền lãi bổ sung nhờ hiệu ứng lãi nhập gốc định kỳ trong suốt thời gian gửi tiết kiệm.',
                    cmpDiffPctLabel: 'Lãi tăng thêm:',
                    footerNote: 'Lumina Savings Studio — Công cụ mô phỏng lãi suất tiết kiệm ngân hàng. Kết quả mang tính chất tham khảo.'
                },
                en: {
                    docTitle: 'Lumina Savings — Interactive Growth Studio',
                    headerTagline: 'Editorial Savings & Yield Planner',
                    scenarioLabel: 'Quick Scenarios:',
                    scenarios: { '6m': '6M Short Term', '1y': '1Y Standard', '5y': '5Y Wealth Builder' },
                    heroEyebrow: 'Total Received Money (Principal + Interest)',
                    copyBtn: 'Copy',
                    copiedBtn: 'Copied!',
                    propPrincipal: 'Principal',
                    propInterest: 'Interest',
                    statPrincipalTitle: 'Principal',
                    statInterestTitle: 'Interest Earned',
                    statApyTitle: 'Effective APY',
                    chartHeading: 'Cumulative Growth Trajectory',
                    chartSubheading: 'Hover or tap any milestone along the curve to inspect balance breakdown',
                    chartLegendPrincipal: 'Principal',
                    chartLegendInterest: 'Cumulative Interest',
                    ttPrincipal: 'Principal:',
                    ttInterest: 'Cumulative Interest:',
                    ttTotal: 'Total Balance:',
                    card1Title: 'Deposit Amount',
                    resetBtn: 'Reset',
                    quickAddCaption: 'Quick-add increments:',
                    card2Title: 'Term & Interest Rate',
                    unitMonths: 'Months',
                    unitYears: 'Years',
                    monthWord: 'months',
                    yearWord: 'years',
                    monthCap: 'Months',
                    yearCap: 'Years',
                    card2RateLabel: 'Annual Rate (%/yr)',
                    card3Title: 'Interest Type',
                    simpleTitle: 'Simple Interest',
                    simpleDesc: 'Earned strictly on initial principal',
                    compoundTitle: 'Compound Interest',
                    compoundDesc: 'Interest reinvested each period',
                    freqLabel: 'Compounding Frequency:',
                    freqOptions: {
                        12: 'Monthly (12x / yr)',
                        4: 'Quarterly (4x / yr)',
                        2: 'Semi-Annually (2x / yr)',
                        1: 'Annually (1x / yr)'
                    },
                    advantageCompound: (diff) => `Compound interest earns you <strong class="font-mono text-[#D97706] dark:text-[#F59E0B]">+${diff}</strong> more than simple interest.`,
                    advantageSimple: (diff) => `Switching to compound interest would yield <strong class="font-mono text-[#D97706] dark:text-[#F59E0B]">+${diff}</strong> extra.`,
                    tabSchedule: 'Period-by-Period Schedule',
                    tabCompare: 'Simple vs. Compound Comparison',
                    granularityMonthly: 'Monthly',
                    granularityYearly: 'Annual',
                    exportCsv: 'Export CSV',
                    thPeriod: 'Period',
                    thStart: 'Starting Balance',
                    thInterest: 'Period Interest',
                    thCumulative: 'Cumulative Interest',
                    thEnd: 'Ending Balance',
                    periodMonth: (m) => `Month ${m}`,
                    periodYear: (y) => `Year ${y}`,
                    periodYearPartial: (y, m) => `Year ${y} (${m} mos)`,
                    cmpSimpleHeading: 'Simple Interest',
                    cmpCompoundHeading: 'Compound Interest',
                    cmpPrincipalLbl: 'Principal:',
                    cmpInterestLbl: 'Total Interest:',
                    cmpTotalLbl: 'Total Received:',
                    cmpDiffEyebrow: 'Net Compounding Advantage',
                    cmpDiffDesc: 'Extra interest generated through periodic reinvestment of accrued earnings over your deposit term.',
                    cmpDiffPctLabel: 'Interest Boost:',
                    footerNote: 'Lumina Savings Studio — Bank savings yield simulator for financial planning. Actual bank terms may vary.'
                }
            };

            // 3. Application State
            const state = {
                theme: 'light',
                lang: 'vi',
                currency: 'VND',
                principal: 100000000,
                termValue: 12,
                termUnit: 'months',
                annualRate: 6.8,
                interestType: 'compound',
                compoundFreq: 12,
                activeTab: 'schedule',
                milestones: [],
                scheduleRows: []
            };

            // 4. Cached DOM Elements
            const $ = (id) => document.getElementById(id);

            // 5. Formatting & Parsing Utilities
            function formatCurrency(val, code = state.currency) {
                const cfg = CURRENCIES[code] || CURRENCIES.VND;
                const num = Number.isFinite(val) ? val : 0;
                return new Intl.NumberFormat(cfg.locale, {
                    style: 'currency',
                    currency: cfg.code,
                    minimumFractionDigits: cfg.decimals,
                    maximumFractionDigits: cfg.decimals
                }).format(num);
            }

            function formatPlain(val, code = state.currency) {
                const cfg = CURRENCIES[code] || CURRENCIES.VND;
                const num = Number.isFinite(val) ? val : 0;
                return new Intl.NumberFormat(cfg.locale, {
                    minimumFractionDigits: 0,
                    maximumFractionDigits: cfg.decimals
                }).format(num);
            }

            function parseInputNumber(raw, code = state.currency) {
                if (!raw) return 0;
                const cfg = CURRENCIES[code] || CURRENCIES.VND;
                let str = String(raw).trim();
                if (cfg.locale === 'vi-VN' || cfg.locale === 'de-DE') {
                    str = str.replace(/\./g, '').replace(/,/g, '.').replace(/[^0-9.]/g, '');
                } else {
                    str = str.replace(/,/g, '').replace(/[^0-9.]/g, '');
                }
                const parsed = parseFloat(str);
                if (!Number.isFinite(parsed)) return 0;
                return cfg.decimals === 0 ? Math.round(Math.max(0, parsed)) : Math.max(0, parsed);
            }

            function updateSliderFill() {
                const slider = $('rate-slider');
                const min = parseFloat(slider.min) || 0.1;
                const max = parseFloat(slider.max) || 20;
                const clamped = Math.min(Math.max(state.annualRate, min), max);
                const pct = ((clamped - min) / (max - min)) * 100;
                const activeColor = state.theme === 'dark' ? '#10B981' : '#0F5132';
                const trackColor = state.theme === 'dark' ? '#222D40' : '#E5E2D9';
                slider.style.background = `linear-gradient(to right, ${activeColor} 0%, ${activeColor} ${pct}%, ${trackColor} ${pct}%, ${trackColor} 100%)`;
            }

            // 6. Sync Labels, Controls & Styles
            function syncControlsAndText() {
                const t = I18N[state.lang];
                const cfg = CURRENCIES[state.currency];

                document.documentElement.lang = state.lang;
                document.title = t.docTitle;

                // Header
                $('header-tagline').textContent = t.headerTagline;
                $('scenario-label').textContent = t.scenarioLabel;
                $('scenario-label-mobile').textContent = t.scenarioLabel;
                document.querySelectorAll('.scenario-chip').forEach(btn => {
                    const key = btn.dataset.scenario;
                    if (t.scenarios[key]) btn.textContent = t.scenarios[key];
                });

                $('currency-select').value = state.currency;
                $('input-currency-badge').textContent = cfg.symbol;

                // Language Buttons
                const langActive = 'lang-btn px-2.5 py-1 text-xs font-bold rounded-lg bg-white dark:bg-[#131A26] text-[#0F5132] dark:text-[#10B981] shadow-2xs transition';
                const langInactive = 'lang-btn px-2.5 py-1 text-xs font-semibold rounded-lg text-stone-600 dark:text-slate-400 hover:text-stone-900 dark:hover:text-white transition';
                $('lang-vi').className = state.lang === 'vi' ? langActive : langInactive;
                $('lang-en').className = state.lang === 'en' ? langActive : langInactive;

                // Hero & Chart Labels
                $('hero-eyebrow').textContent = t.heroEyebrow;
                $('copy-btn-label').textContent = t.copyBtn;
                $('stat-principal-title').textContent = t.statPrincipalTitle;
                $('stat-interest-title').textContent = t.statInterestTitle;
                $('stat-apy-title').textContent = t.statApyTitle;
                $('chart-heading').textContent = t.chartHeading;
                $('chart-subheading').textContent = t.chartSubheading;
                $('chart-legend-principal').textContent = t.chartLegendPrincipal;
                $('chart-legend-interest').textContent = t.chartLegendInterest;
                $('tt-label-p').textContent = t.ttPrincipal;
                $('tt-label-i').textContent = t.ttInterest;
                $('tt-label-t').textContent = t.ttTotal;

                // Card 1: Deposit
                $('card1-title').textContent = t.card1Title;
                $('reset-btn').textContent = t.resetBtn;
                $('quick-add-caption').textContent = t.quickAddCaption;
                document.querySelectorAll('.quick-add-btn').forEach((btn, idx) => {
                    const item = cfg.increments[idx];
                    if (item) {
                        btn.dataset.val = item.val;
                        btn.textContent = item.text;
                    }
                });

                // Card 2: Term & Rate
                $('card2-term-title').textContent = t.card2Title;
                $('unit-months').textContent = t.unitMonths;
                $('unit-years').textContent = t.unitYears;
                $('card2-rate-label').textContent = t.card2RateLabel;

                const unitActive = 'unit-btn px-3 py-1 text-xs font-bold rounded-lg bg-white dark:bg-[#131A26] text-[#0F5132] dark:text-[#10B981] shadow-2xs transition';
                const unitInactive = 'unit-btn px-3 py-1 text-xs font-semibold rounded-lg text-stone-600 dark:text-slate-400 transition';
                $('unit-months').className = state.termUnit === 'months' ? unitActive : unitInactive;
                $('unit-years').className = state.termUnit === 'years' ? unitActive : unitInactive;

                const totalMonths = state.termUnit === 'years' ? state.termValue * 12 : state.termValue;
                if (state.termUnit === 'years') {
                    $('term-equiv-text').textContent = `= ${totalMonths} ${t.monthWord}`;
                } else {
                    const yrs = +(state.termValue / 12).toFixed(2);
                    $('term-equiv-text').textContent = `= ${yrs} ${t.yearWord}`;
                }

                // Term chips highlight
                document.querySelectorAll('.term-chip').forEach(chip => {
                    const v = Number(chip.dataset.term);
                    chip.className = v === state.termValue
                        ? 'term-chip px-2 py-1 font-mono text-xs font-bold rounded-lg border border-[#0F5132] dark:border-[#10B981] bg-emerald-50 dark:bg-emerald-950/40 text-[#0F5132] dark:text-[#10B981] transition'
                        : 'term-chip px-2 py-1 font-mono text-xs font-semibold rounded-lg border border-[#E5E2D9] dark:border-[#222D40] bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-700 dark:text-slate-300 transition';
                });

                // Rate chips highlight
                document.querySelectorAll('.rate-chip').forEach(chip => {
                    const r = parseFloat(chip.dataset.rate);
                    chip.className = Math.abs(r - state.annualRate) < 0.01
                        ? 'rate-chip flex-1 py-1 font-mono text-[11px] font-bold rounded-lg border border-[#0F5132] dark:border-[#10B981] bg-emerald-50 dark:bg-emerald-950/40 text-[#0F5132] dark:text-[#10B981] transition'
                        : 'rate-chip flex-1 py-1 font-mono text-[11px] font-semibold rounded-lg border border-[#E5E2D9] dark:border-[#222D40] bg-[#F6F5F0] dark:bg-[#0B0F17] text-stone-600 dark:text-slate-300 transition';
                });

                // Card 3: Interest Type
                $('card3-title').textContent = t.card3Title;
                $('simple-card-title').textContent = t.simpleTitle;
                $('simple-card-desc').textContent = t.simpleDesc;
                $('compound-card-title').textContent = t.compoundTitle;
                $('compound-card-desc').textContent = t.compoundDesc;
                $('freq-label').textContent = t.freqLabel;

                Array.from($('compound-freq').options).forEach(opt => {
                    if (t.freqOptions[opt.value]) opt.textContent = t.freqOptions[opt.value];
                });

                const mActive = 'method-card text-left p-3 rounded-2xl border-2 border-[#0F5132] dark:border-[#10B981] bg-emerald-50/60 dark:bg-emerald-950/30 text-stone-900 dark:text-white transition-all';
                const mInactive = 'method-card text-left p-3 rounded-2xl border border-[#E5E2D9] dark:border-[#222D40] bg-[#F6F5F0]/60 dark:bg-[#0B0F17] text-stone-600 dark:text-slate-400 hover:border-stone-300 dark:hover:border-slate-700 transition-all';

                if (state.interestType === 'simple') {
                    $('method-simple').className = mActive;
                    $('method-simple').querySelector('.method-radio').className = 'method-radio w-3.5 h-3.5 rounded-full border border-[#0F5132] dark:border-[#10B981] flex items-center justify-center';
                    $('method-simple').querySelector('.method-radio span').className = 'w-1.5 h-1.5 rounded-full bg-[#0F5132] dark:bg-[#10B981]';

                    $('method-compound').className = mInactive;
                    $('method-compound').querySelector('.method-radio').className = 'method-radio w-3.5 h-3.5 rounded-full border border-stone-400 dark:border-slate-600 flex items-center justify-center';
                    $('method-compound').querySelector('.method-radio span').className = 'w-1.5 h-1.5 rounded-full bg-transparent';

                    $('freq-container').classList.add('opacity-45', 'pointer-events-none');
                } else {
                    $('method-compound').className = mActive;
                    $('method-compound').querySelector('.method-radio').className = 'method-radio w-3.5 h-3.5 rounded-full border border-[#0F5132] dark:border-[#10B981] flex items-center justify-center';
                    $('method-compound').querySelector('.method-radio span').className = 'w-1.5 h-1.5 rounded-full bg-[#0F5132] dark:bg-[#10B981]';

                    $('method-simple').className = mInactive;
                    $('method-simple').querySelector('.method-radio').className = 'method-radio w-3.5 h-3.5 rounded-full border border-stone-400 dark:border-slate-600 flex items-center justify-center';
                    $('method-simple').querySelector('.method-radio span').className = 'w-1.5 h-1.5 rounded-full bg-transparent';

                    $('freq-container').classList.remove('opacity-45', 'pointer-events-none');
                }

                // Bottom Tabs & Table Headers
                $('tab-btn-schedule').textContent = t.tabSchedule;
                $('tab-btn-compare').textContent = t.tabCompare;
                $('export-csv-label').textContent = t.exportCsv;
                $('th-period').textContent = t.thPeriod;
                $('th-start').textContent = t.thStart;
                $('th-interest').textContent = t.thInterest;
                $('th-cumulative').textContent = t.thCumulative;
                $('th-end').textContent = t.thEnd;

                // Comparison Tab Static Labels
                $('cmp-simple-heading').textContent = t.cmpSimpleHeading;
                $('cmp-compound-heading').textContent = t.cmpCompoundHeading;
                $('cmp-s-p-lbl').textContent = t.cmpPrincipalLbl;
                $('cmp-s-i-lbl').textContent = t.cmpInterestLbl;
                $('cmp-s-t-lbl').textContent = t.cmpTotalLbl;
                $('cmp-c-p-lbl').textContent = t.cmpPrincipalLbl;
                $('cmp-c-i-lbl').textContent = t.cmpInterestLbl;
                $('cmp-c-t-lbl').textContent = t.cmpTotalLbl;
                $('cmp-diff-eyebrow').textContent = t.cmpDiffEyebrow;
                $('cmp-diff-desc').textContent = t.cmpDiffDesc;
                $('cmp-diff-pct-label').textContent = t.cmpDiffPctLabel;

                $('footer-note').textContent = t.footerNote;
                updateSliderFill();
            }

            // 7. Core Calculation & Render Pipeline
            function recalculate() {
                syncControlsAndText();
                const t = I18N[state.lang];

                const P = Math.max(0, state.principal);
                const r = Math.max(0, state.annualRate) / 100;
                const totalMonths = state.termUnit === 'years' ? state.termValue * 12 : state.termValue;
                const tYears = totalMonths / 12;
                const n = state.compoundFreq;

                const simpleTotal = P * (1 + r * tYears);
                const simpleInterest = Math.max(0, simpleTotal - P);

                const compoundTotal = P * Math.pow(1 + r / n, n * tYears);
                const compoundInterest = Math.max(0, compoundTotal - P);

                const activeTotal = state.interestType === 'simple' ? simpleTotal : compoundTotal;
                const activeInterest = state.interestType === 'simple' ? simpleInterest : compoundInterest;
                const apy = state.interestType === 'simple'
                    ? (tYears > 1 ? ((Math.pow(1 + r * tYears, 1 / tYears) - 1) * 100) : r * 100)
                    : ((Math.pow(1 + r / n, n) - 1) * 100);

                const returnPct = P > 0 ? (activeInterest / P) * 100 : 0;
                const methodText = state.interestType === 'simple' ? t.simpleTitle : t.compoundTitle;
                const unitText = state.termUnit === 'years' ? t.yearCap : t.monthCap;

                // Update Hero Card
                $('hero-summary-pill').textContent = `${methodText} • ${state.termValue} ${unitText}`;
                $('hero-total-value').textContent = formatCurrency(activeTotal);

                const pPct = activeTotal > 0 ? (P / activeTotal) * 100 : 100;
                const iPct = activeTotal > 0 ? (activeInterest / activeTotal) * 100 : 0;
                $('prop-principal-label').textContent = `${t.propPrincipal}: ${pPct.toFixed(1)}%`;
                $('prop-interest-label').textContent = `${t.propInterest}: ${iPct.toFixed(1)}%`;
                $('prop-principal-bar').style.width = `${pPct}%`;
                $('prop-interest-bar').style.width = `${iPct}%`;

                $('stat-principal-val').textContent = formatCurrency(P);
                $('stat-interest-val').textContent = `+${formatCurrency(activeInterest)}`;
                $('stat-return-badge').textContent = `+${returnPct.toFixed(2)}%`;
                $('stat-apy-val').textContent = `${apy.toFixed(2)}%`;

                // Update Live Formula & Advantage Callout
                const pPlain = formatPlain(P);
                const rStr = r.toFixed(4).replace(/\.?0+$/, '') || '0';
                const tStr = Number.isInteger(tYears) ? tYears : tYears.toFixed(3).replace(/\.?0+$/, '');
                if (state.interestType === 'simple') {
                    $('formula-line').textContent = `A = ${pPlain} × (1 + ${rStr} × ${tStr})`;
                } else {
                    $('formula-line').textContent = `A = ${pPlain} × (1 + ${rStr}/${n})^(${n}×${tStr})`;
                }

                const diffInterest = Math.max(0, compoundInterest - simpleInterest);
                $('advantage-callout').innerHTML = state.interestType === 'compound'
                    ? t.advantageCompound(formatCurrency(diffInterest))
                    : t.advantageSimple(formatCurrency(diffInterest));

                // Update Comparison Tab Values
                $('cmp-s-p-val').textContent = formatCurrency(P);
                $('cmp-s-i-val').textContent = `+${formatCurrency(simpleInterest)}`;
                $('cmp-s-t-val').textContent = formatCurrency(simpleTotal);

                $('cmp-c-p-val').textContent = formatCurrency(P);
                $('cmp-c-i-val').textContent = `+${formatCurrency(compoundInterest)}`;
                $('cmp-c-t-val').textContent = formatCurrency(compoundTotal);

                $('cmp-diff-val').textContent = `+${formatCurrency(diffInterest)}`;
                const boostPct = simpleInterest > 0 ? (diffInterest / simpleInterest) * 100 : 0;
                $('cmp-diff-pct').textContent = `+${boostPct.toFixed(2)}%`;

                // Build Schedule & Milestones
                buildScheduleAndChart(P, r, n, totalMonths);
            }

            // 8. Build Schedule Table & Interactive SVG Stacked Area Chart
            function buildScheduleAndChart(P, r, n, totalMonths) {
                const t = I18N[state.lang];
                const isMonthly = totalMonths <= 24;
                $('schedule-granularity-pill').textContent = isMonthly ? t.granularityMonthly : t.granularityYearly;

                const rows = [];
                const points = [{
                    label: state.lang === 'vi' ? 'Bắt đầu' : 'Start',
                    shortLabel: '0',
                    principal: P,
                    interest: 0,
                    total: P
                }];

                if (isMonthly) {
                    let prev = P;
                    for (let m = 1; m <= totalMonths; m++) {
                        const ty = m / 12;
                        const end = state.interestType === 'simple'
                            ? P * (1 + r * ty)
                            : P * Math.pow(1 + r / n, n * ty);
                        const pInt = Math.max(0, end - prev);
                        const cInt = Math.max(0, end - P);

                        rows.push({
                            label: t.periodMonth(m),
                            start: prev,
                            interest: pInt,
                            cumulative: cInt,
                            end
                        });
                        points.push({
                            label: t.periodMonth(m),
                            shortLabel: `${m}M`,
                            principal: P,
                            interest: cInt,
                            total: end
                        });
                        prev = end;
                    }
                } else {
                    const totalYears = Math.ceil(totalMonths / 12);
                    let prev = P;
                    for (let y = 1; y <= totalYears; y++) {
                        const effMonths = Math.min(y * 12, totalMonths);
                        const ty = effMonths / 12;
                        const end = state.interestType === 'simple'
                            ? P * (1 + r * ty)
                            : P * Math.pow(1 + r / n, n * ty);
                        const pInt = Math.max(0, end - prev);
                        const cInt = Math.max(0, end - P);
                        const partial = effMonths < y * 12;

                        rows.push({
                            label: partial ? t.periodYearPartial(y, effMonths) : t.periodYear(y),
                            start: prev,
                            interest: pInt,
                            cumulative: cInt,
                            end
                        });
                        points.push({
                            label: partial ? t.periodYearPartial(y, effMonths) : t.periodYear(y),
                            shortLabel: `${y}Y`,
                            principal: P,
                            interest: cInt,
                            total: end
                        });
                        prev = end;
                    }
                }

                state.scheduleRows = rows;
                state.milestones = points;

                // Render Schedule Table Rows
                $('schedule-tbody').innerHTML = rows.map((row, idx) => `
                    <tr class="hover:bg-[#F6F5F0]/80 dark:hover:bg-[#0B0F17]/80 transition-colors ${idx === rows.length - 1 ? 'bg-emerald-50/50 dark:bg-emerald-950/20 font-bold' : ''}">
                        <td class="py-3 px-5 font-sans font-semibold text-stone-800 dark:text-slate-200 whitespace-nowrap">${row.label}</td>
                        <td class="py-3 px-4 text-right text-stone-600 dark:text-slate-400 whitespace-nowrap">${formatCurrency(row.start)}</td>
                        <td class="py-3 px-4 text-right text-[#D97706] dark:text-[#F59E0B] font-semibold whitespace-nowrap">+${formatCurrency(row.interest)}</td>
                        <td class="py-3 px-4 text-right text-[#0F5132] dark:text-[#10B981] font-semibold whitespace-nowrap">+${formatCurrency(row.cumulative)}</td>
                        <td class="py-3 px-5 text-right text-stone-900 dark:text-white font-bold whitespace-nowrap">${formatCurrency(row.end)}</td>
                    </tr>
                `).join('');

                renderGrowthChart(points);
            }

            // 9. Render Interactive SVG Stacked Area & Milestone Chart
            function renderGrowthChart(points) {
                const svgGrid = $('svg-grid-layer');
                const svgArea = $('svg-area-layer');
                const svgLine = $('svg-line-layer');
                const svgHover = $('svg-hover-layer');

                const W = 680;
                const H = 260;
                const padLeft = 14;
                const padRight = 14;
                const padTop = 20;
                const padBottom = 28;
                const plotW = W - padLeft - padRight;
                const plotH = H - padTop - padBottom;

                const isDark = state.theme === 'dark';
                const emeraldStroke = isDark ? '#10B981' : '#0F5132';
                const goldStroke = isDark ? '#F59E0B' : '#D97706';
                const gridStroke = isDark ? '#222D40' : '#E5E2D9';
                const labelFill = isDark ? '#94A3B8' : '#78716C';
                const principalGrad = isDark ? 'url(#gradPrincipalDark)' : 'url(#gradPrincipalLight)';
                const interestGrad = isDark ? 'url(#gradInterestDark)' : 'url(#gradInterestLight)';

                const maxTotal = Math.max(...points.map(p => p.total), 1);
                const minBaseline = 0;

                const getX = (i) => padLeft + (points.length <= 1 ? plotW / 2 : (i / (points.length - 1)) * plotW);
                const getY = (val) => padTop + plotH - ((val - minBaseline) / (maxTotal - minBaseline)) * plotH;

                // Horizontal Gridlines + X-Axis Milestone Labels
                let gridHtml = '';
                for (let g = 0; g <= 4; g++) {
                    const y = padTop + (g / 4) * plotH;
                    gridHtml += `<line x1="${padLeft}" y1="${y}" x2="${W - padRight}" y2="${y}" stroke="${gridStroke}" stroke-width="1" stroke-dasharray="${g === 4 ? '' : '4 4'}" />`;
                }

                const stepLabel = Math.max(1, Math.ceil(points.length / 7));
                points.forEach((pt, idx) => {
                    if (idx === 0 || idx === points.length - 1 || idx % stepLabel === 0) {
                        const x = getX(idx);
                        gridHtml += `<text x="${x}" y="${H - 6}" text-anchor="middle" fill="${labelFill}" font-family="JetBrains Mono, monospace" font-size="10" font-weight="600">${pt.shortLabel}</text>`;
                    }
                });
                svgGrid.innerHTML = gridHtml;

                // Coordinates for Principal line & Total (Principal + Interest) line
                const coords = points.map((pt, idx) => ({
                    x: getX(idx),
                    yBase: padTop + plotH,
                    yPrincipal: getY(pt.principal),
                    yTotal: getY(pt.total),
                    data: pt
                }));

                // Principal Area Path (from baseline to Principal)
                const pTopPath = coords.map((c, i) => `${i === 0 ? 'M' : 'L'} ${c.x.toFixed(1)} ${c.yPrincipal.toFixed(1)}`).join(' ');
                const pAreaPath = `${pTopPath} L ${coords[coords.length - 1].x.toFixed(1)} ${(padTop + plotH).toFixed(1)} L ${coords[0].x.toFixed(1)} ${(padTop + plotH).toFixed(1)} Z`;

                // Stacked Interest Area Path (between Principal curve and Total curve)
                const tTopPath = coords.map((c, i) => `${i === 0 ? 'M' : 'L'} ${c.x.toFixed(1)} ${c.yTotal.toFixed(1)}`).join(' ');
                const pRevPath = [...coords].reverse().map(c => `L ${c.x.toFixed(1)} ${c.yPrincipal.toFixed(1)}`).join(' ');
                const iAreaPath = `${tTopPath} ${pRevPath} Z`;

                svgArea.innerHTML = `
                    <path d="${pAreaPath}" fill="${principalGrad}" />
                    <path d="${iAreaPath}" fill="${interestGrad}" />
                `;

                // Lines & Milestone Nodes
                let nodesHtml = '';
                const showAllDots = coords.length <= 15;
                coords.forEach((c, idx) => {
                    if (showAllDots || idx === 0 || idx === coords.length - 1 || idx % stepLabel === 0) {
                        nodesHtml += `<circle cx="${c.x.toFixed(1)}" cy="${c.yTotal.toFixed(1)}" r="3.5" fill="${goldStroke}" stroke="${isDark ? '#131A26' : '#FFFFFF'}" stroke-width="1.5" />`;
                    }
                });

                svgLine.innerHTML = `
                    <path d="${pTopPath}" fill="none" stroke="${emeraldStroke}" stroke-width="2" stroke-dasharray="4 3" />
                    <path d="${tTopPath}" fill="none" stroke="${goldStroke}" stroke-width="2.75" stroke-linecap="round" stroke-linejoin="round" />
                    ${nodesHtml}
                `;

                // Interactive Hover Cursor & Invisible Hit Slices
                const sliceW = plotW / Math.max(1, coords.length);
                let hoverHtml = `
                    <line id="hover-guide-line" x1="0" y1="${padTop}" x2="0" y2="${padTop + plotH}" stroke="${goldStroke}" stroke-width="1.5" stroke-dasharray="3 3" opacity="0" />
                    <circle id="hover-dot-total" cx="0" cy="0" r="5.5" fill="${goldStroke}" stroke="#FFFFFF" stroke-width="2" opacity="0" />
                    <circle id="hover-dot-principal" cx="0" cy="0" r="4.5" fill="${emeraldStroke}" stroke="#FFFFFF" stroke-width="2" opacity="0" />
                `;

                coords.forEach((c, idx) => {
                    const rectX = Math.max(padLeft, c.x - sliceW / 2);
                    const rectW = Math.min(W - padRight - rectX, sliceW);
                    hoverHtml += `<rect x="${rectX.toFixed(1)}" y="${padTop}" width="${Math.max(4, rectW).toFixed(1)}" height="${plotH}" fill="transparent" class="cursor-crosshair chart-hit-zone" data-idx="${idx}" />`;
                });

                svgHover.innerHTML = hoverHtml;

                // Attach Pointer / Touch Events for Tooltip
                const tooltip = $('chart-tooltip');
                const wrapper = $('chart-wrapper');
                const guideLine = $('hover-guide-line');
                const dotTotal = $('hover-dot-total');
                const dotPrincipal = $('hover-dot-principal');

                const showPoint = (idx) => {
                    const c = coords[idx];
                    if (!c) return;

                    guideLine.setAttribute('x1', c.x);
                    guideLine.setAttribute('x2', c.x);
                    guideLine.setAttribute('opacity', '1');

                    dotTotal.setAttribute('cx', c.x);
                    dotTotal.setAttribute('cy', c.yTotal);
                    dotTotal.setAttribute('opacity', '1');

                    dotPrincipal.setAttribute('cx', c.x);
                    dotPrincipal.setAttribute('cy', c.yPrincipal);
                    dotPrincipal.setAttribute('opacity', '1');

                    $('tt-period').textContent = c.data.label;
                    $('tt-val-p').textContent = formatCurrency(c.data.principal);
                    $('tt-val-i').textContent = `+${formatCurrency(c.data.interest)}`;
                    $('tt-val-t').textContent = formatCurrency(c.data.total);

                    tooltip.classList.remove('hidden');
                    const boxW = wrapper.clientWidth;
                    const ratioX = c.x / W;
                    const ttW = tooltip.offsetWidth || 200;
                    let leftPx = ratioX * boxW + 12;
                    if (leftPx + ttW > boxW - 8) {
                        leftPx = Math.max(8, ratioX * boxW - ttW - 12);
                    }
                    tooltip.style.left = `${leftPx}px`;
                };

                const hideTooltip = () => {
                    tooltip.classList.add('hidden');
                    guideLine.setAttribute('opacity', '0');
                    dotTotal.setAttribute('opacity', '0');
                    dotPrincipal.setAttribute('opacity', '0');
                };

                svgHover.querySelectorAll('.chart-hit-zone').forEach(rect => {
                    rect.addEventListener('mouseenter', () => showPoint(Number(rect.dataset.idx)));
                    rect.addEventListener('touchstart', (e) => {
                        e.preventDefault();
                        showPoint(Number(rect.dataset.idx));
                    }, { passive: false });
                });

                wrapper.addEventListener('mouseleave', hideTooltip);
            }

            // 10. Interactive Event Listeners
            // Theme Toggle (Light Editorial <-> Dark Midnight Obsidian)
            $('theme-toggle-btn').addEventListener('click', () => {
                state.theme = state.theme === 'light' ? 'dark' : 'light';
                document.documentElement.classList.toggle('dark', state.theme === 'dark');
                recalculate();
            });

            // Language Switcher
            [$('lang-vi'), $('lang-en')].forEach(btn => {
                btn.addEventListener('click', () => {
                    if (state.lang === btn.dataset.lang) return;
                    state.lang = btn.dataset.lang;
                    recalculate();
                });
            });

            // Currency Selector
            $('currency-select').addEventListener('change', (e) => {
                const newCode = e.target.value;
                if (!CURRENCIES[newCode]) return;
                state.currency = newCode;
                state.principal = CURRENCIES[newCode].defaults['1y'];
                $('principal-input').value = formatPlain(state.principal, newCode);
                recalculate();
            });

            // Quick Scenario Chips
            document.querySelectorAll('.scenario-chip').forEach(chip => {
                chip.addEventListener('click', () => {
                    const key = chip.dataset.scenario;
                    const cfg = CURRENCIES[state.currency];
                    state.principal = cfg.defaults[key];
                    $('principal-input').value = formatPlain(state.principal);

                    if (key === '6m') {
                        state.termValue = 6;
                        state.termUnit = 'months';
                        state.annualRate = 5.5;
                    } else if (key === '1y') {
                        state.termValue = 12;
                        state.termUnit = 'months';
                        state.annualRate = 6.8;
                    } else if (key === '5y') {
                        state.termValue = 5;
                        state.termUnit = 'years';
                        state.annualRate = 7.5;
                    }
                    $('term-input').value = state.termValue;
                    $('rate-input').value = state.annualRate;
                    $('rate-slider').value = state.annualRate;
                    recalculate();
                });
            });

            // Principal Input & Quick-Add Buttons
            $('principal-input').addEventListener('input', (e) => {
                state.principal = parseInputNumber(e.target.value);
                recalculate();
            });
            $('principal-input').addEventListener('blur', () => {
                $('principal-input').value = formatPlain(state.principal);
            });
            $('clear-amount-btn').addEventListener('click', () => {
                state.principal = 0;
                $('principal-input').value = '0';
                $('principal-input').focus();
                recalculate();
            });
            document.querySelectorAll('.quick-add-btn').forEach(btn => {
                btn.addEventListener('click', () => {
                    const add = Number(btn.dataset.val) || 0;
                    state.principal = Math.max(0, state.principal + add);
                    $('principal-input').value = formatPlain(state.principal);
                    recalculate();
                });
            });

            // Term Input, Unit Toggle & Quick Chips
            $('term-input').addEventListener('input', (e) => {
                const v = parseInt(e.target.value, 10);
                state.termValue = Number.isFinite(v) && v >= 1 ? Math.min(v, 600) : 1;
                recalculate();
            });
            $('term-input').addEventListener('blur', () => {
                $('term-input').value = state.termValue;
            });
            [$('unit-months'), $('unit-years')].forEach(btn => {
                btn.addEventListener('click', () => {
                    if (state.termUnit === btn.dataset.unit) return;
                    state.termUnit = btn.dataset.unit;
                    state.termValue = state.termUnit === 'years' ? 1 : 12;
                    $('term-input').value = state.termValue;
                    recalculate();
                });
            });
            document.querySelectorAll('.term-chip').forEach(chip => {
                chip.addEventListener('click', () => {
                    state.termValue = Number(chip.dataset.term);
                    $('term-input').value = state.termValue;
                    recalculate();
                });
            });

            // Rate Input, Slider & Chips
            $('rate-input').addEventListener('input', (e) => {
                const v = parseFloat(e.target.value);
                state.annualRate = Number.isFinite(v) ? Math.max(0.1, Math.min(v, 100)) : 0.1;
                $('rate-slider').value = Math.min(state.annualRate, 20);
                recalculate();
            });
            $('rate-input').addEventListener('blur', () => {
                $('rate-input').value = state.annualRate;
            });
            $('rate-slider').addEventListener('input', (e) => {
                const v = parseFloat(e.target.value);
                state.annualRate = Number.isFinite(v) ? v : 0.1;
                $('rate-input').value = state.annualRate;
                recalculate();
            });
            document.querySelectorAll('.rate-chip').forEach(chip => {
                chip.addEventListener('click', () => {
                    state.annualRate = parseFloat(chip.dataset.rate);
                    $('rate-input').value = state.annualRate;
                    $('rate-slider').value = state.annualRate;
                    recalculate();
                });
            });

            // Interest Method & Compound Frequency
            [$('method-simple'), $('method-compound')].forEach(card => {
                card.addEventListener('click', () => {
                    state.interestType = card.dataset.method;
                    recalculate();
                });
            });
            $('compound-freq').addEventListener('change', (e) => {
                state.compoundFreq = parseInt(e.target.value, 10) || 12;
                recalculate();
            });

            // Bottom Tabs (Schedule vs Comparison)
            document.querySelectorAll('.tab-btn').forEach(btn => {
                btn.addEventListener('click', () => {
                    state.activeTab = btn.dataset.tab;
                    const activeTabClass = 'tab-btn px-3.5 py-1.5 text-xs font-bold rounded-lg bg-white dark:bg-[#131A26] text-[#0F5132] dark:text-[#10B981] shadow-2xs transition';
                    const inactiveTabClass = 'tab-btn px-3.5 py-1.5 text-xs font-semibold rounded-lg text-stone-600 dark:text-slate-400 hover:text-stone-900 dark:hover:text-white transition';

                    $('tab-btn-schedule').className = state.activeTab === 'schedule' ? activeTabClass : inactiveTabClass;
                    $('tab-btn-compare').className = state.activeTab === 'compare' ? activeTabClass : inactiveTabClass;

                    if (state.activeTab === 'schedule') {
                        $('panel-schedule').classList.remove('hidden');
                        $('schedule-actions').classList.remove('hidden');
                        $('panel-compare').classList.add('hidden');
                    } else {
                        $('panel-schedule').classList.add('hidden');
                        $('schedule-actions').classList.add('hidden');
                        $('panel-compare').classList.remove('hidden');
                    }
                });
            });

            // Copy Result Button
            $('copy-total-btn').addEventListener('click', () => {
                const text = $('hero-total-value').textContent.trim();
                const ta = document.createElement('textarea');
                ta.value = text;
                ta.style.position = 'fixed';
                ta.style.opacity = '0';
                document.body.appendChild(ta);
                ta.select();
                try {
                    document.execCommand('copy');
                    $('copy-btn-label').textContent = I18N[state.lang].copiedBtn;
                    setTimeout(() => {
                        $('copy-btn-label').textContent = I18N[state.lang].copyBtn;
                    }, 1600);
                } catch (err) {}
                document.body.removeChild(ta);
            });

            // Export CSV Button
            $('export-csv-btn').addEventListener('click', () => {
                if (!state.scheduleRows.length) return;
                const t = I18N[state.lang];
                const headers = [t.thPeriod, t.thStart, t.thInterest, t.thCumulative, t.thEnd];
                const lines = [
                    headers.map(h => `"${h}"`).join(','),
                    ...state.scheduleRows.map(r => [
                        `"${r.label}"`,
                        `"${formatCurrency(r.start)}"`,
                        `"${formatCurrency(r.interest)}"`,
                        `"${formatCurrency(r.cumulative)}"`,
                        `"${formatCurrency(r.end)}"`
                    ].join(','))
                ];
                const blob = new Blob(['\uFEFF' + lines.join('\n')], { type: 'text/csv;charset=utf-8;' });
                const url = URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = `LuminaSavings_${state.currency}_${state.termValue}${state.termUnit}.csv`;
                document.body.appendChild(a);
                a.click();
                document.body.removeChild(a);
                URL.revokeObjectURL(url);
            });

            // Reset Button
            $('reset-btn').addEventListener('click', () => {
                state.principal = CURRENCIES[state.currency].defaults['1y'];
                state.termValue = 12;
                state.termUnit = 'months';
                state.annualRate = 6.8;
                state.interestType = 'compound';
                state.compoundFreq = 12;

                $('principal-input').value = formatPlain(state.principal);
                $('term-input').value = state.termValue;
                $('rate-input').value = state.annualRate;
                $('rate-slider').value = state.annualRate;
                $('compound-freq').value = '12';
                recalculate();
            });

            // Initial Render
            recalculate();
        })();
    </script>
</body>
</html>
