// 设置页面

const SettingsPage = {
    name: 'SettingsPage',
    template: `
        <div class="fade-in max-w-2xl mx-auto">
            <h1 class="text-2xl font-bold mb-6" style="color: var(--accent-primary);">⚙ 设置</h1>

            <!-- 主题切换 -->
            <div class="card mb-4">
                <h3 class="font-semibold mb-3">主题模式</h3>
                <div class="flex gap-3">
                    <button class="btn flex-1 py-3" :class="AppStore.theme === 'light' ? 'btn-primary' : 'btn-outline'"
                            @click="AppStore.setTheme('light')">
                        ☀ 亮色模式
                    </button>
                    <button class="btn flex-1 py-3" :class="AppStore.theme === 'dark' ? 'btn-primary' : 'btn-outline'"
                            @click="AppStore.setTheme('dark')">
                        ☾ 暗黑模式
                    </button>
                </div>
            </div>

            <!-- 字体大小 -->
            <div class="card mb-4">
                <h3 class="font-semibold mb-3">页面字体大小</h3>
                <div class="flex gap-3">
                    <button v-for="size in fontSizes" :key="size.value"
                            class="btn flex-1" :class="AppStore.fontSize === size.value ? 'btn-primary' : 'btn-outline'"
                            @click="AppStore.setFontSize(size.value)">
                        {{ size.label }}
                    </button>
                </div>
            </div>

            <div class="card mb-4">
                <h3 class="font-semibold mb-3">公式字体大小</h3>
                <div class="flex gap-3">
                    <button v-for="size in fontSizes" :key="size.value"
                            class="btn flex-1" :class="AppStore.formulaFontSize === size.value ? 'btn-primary' : 'btn-outline'"
                            @click="AppStore.setFormulaFontSize(size.value)">
                        {{ size.label }}
                    </button>
                </div>
            </div>

            <!-- 数据管理 -->
            <div class="card mb-4">
                <h3 class="font-semibold mb-3">数据管理</h3>
                <div class="space-y-3">
                    <div>
                        <button class="btn btn-outline w-full" @click="syncSettings">🔄 同步设置到后端</button>
                    </div>
                    <div>
                        <button class="btn btn-danger w-full" @click="clearAllData">🗑 清除所有本地数据</button>
                        <p class="text-xs mt-1" style="color: var(--text-secondary);">包括历史记录、错题本、收藏公式、设置</p>
                    </div>
                </div>
            </div>

            <!-- 关于 -->
            <div class="card">
                <h3 class="font-semibold mb-2">关于</h3>
                <div class="text-sm space-y-1" style="color: var(--text-secondary);">
                    <p>高等数学辅助学习平台 v1.0.0</p>
                    <p>技术栈：Vue 3 + Tailwind CSS + KaTeX + Plotly.js + FastAPI + SymPy</p>
                    <p>仅支持高等数学 / 数学分析核心内容</p>
                    <p class="mt-2">
                        <a href="/api/docs" target="_blank" style="color: var(--accent-primary);">API 文档 (Swagger)</a>
                        &middot;
                        <a href="/api/redoc" target="_blank" style="color: var(--accent-primary);">API 文档 (ReDoc)</a>
                    </p>
                </div>
            </div>
        </div>
    `,
    data() {
        return {
            fontSizes: [
                { value: 'small', label: '小' },
                { value: 'medium', label: '中' },
                { value: 'large', label: '大' },
            ]
        };
    },
    methods: {
        syncSettings() {
            AppStore.saveSettings();
            AppStore.showToast('设置已同步', 'success');
        },
        clearAllData() {
            AppStore.showModal('确认清除', '<p>此操作将清除所有本地存储数据（包括历史记录、错题本、收藏、设置）。</p><p class="mt-2 font-medium text-red-500">此操作不可撤销！</p>', () => {
                Api.clearHistory().catch(() => {});
                AppStore.clearAllData();
            });
        }
    }
};
