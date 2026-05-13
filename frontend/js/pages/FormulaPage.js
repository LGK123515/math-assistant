// 公式手册页面

const FormulaPage = {
    name: 'FormulaPage',
    template: `
        <div class="fade-in">
            <h1 class="text-2xl font-bold mb-2" style="color: var(--accent-primary);">📖 公式手册</h1>
            <p class="text-sm mb-6" style="color: var(--text-secondary);">分类整理的高数/数分公式，支持搜索、复制LaTeX、收藏</p>

            <!-- 搜索栏 -->
            <div class="flex flex-col sm:flex-row gap-3 mb-6">
                <div class="relative flex-1">
                    <input v-model="searchText" class="input-field pl-10" placeholder="搜索公式名称、LaTeX代码..."
                           @input="onSearchInput" />
                    <span class="absolute left-3 top-1/2 -translate-y-1/2" style="color: var(--text-secondary);">🔍</span>
                </div>
                <select v-model="selectedCategory" class="input-field w-auto" @change="searchFormulas">
                    <option value="">全部分类</option>
                    <option v-for="cat in categories" :key="cat.id" :value="cat.id">{{ cat.name }}</option>
                </select>
            </div>

            <!-- 公式卡片列表 -->
            <div v-if="loading" class="py-8"><loading-spinner message="加载公式中..." /></div>

            <div v-else-if="formulas.length === 0" class="text-center py-8" style="color: var(--text-secondary);">
                <p>未找到相关公式</p>
            </div>

            <div v-else class="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div v-for="formula in formulas" :key="formula.id" class="card group">
                    <div class="flex justify-between items-start mb-2">
                        <span class="tag text-xs">{{ getCategoryName(formula.category) }}</span>
                        <button class="text-lg hover:scale-110 transition-transform"
                                :style="{ color: AppStore.isFavorite(formula.id) ? '#f57f17' : 'var(--text-secondary)' }"
                                @click="AppStore.toggleFavorite(formula.id); $forceUpdate()">
                            {{ AppStore.isFavorite(formula.id) ? '★' : '☆' }}
                        </button>
                    </div>
                    <h3 class="font-medium mb-2" style="color: var(--accent-primary);">{{ formula.name }}</h3>
                    <div class="formula-large p-3 rounded-lg mb-2" style="background: var(--bg-tertiary);"
                         v-html="renderLatex(formula.latex)"></div>
                    <p class="text-xs mb-3" style="color: var(--text-secondary);">{{ formula.description }}</p>
                    <div class="flex items-center gap-2">
                        <div class="flex-1 flex flex-wrap gap-1">
                            <span v-for="tag in (formula.tags || [])" :key="tag" class="tag text-xs opacity-70">{{ tag }}</span>
                        </div>
                        <button class="btn btn-outline btn-sm text-xs" @click="copyLatex(formula)">📋 复制LaTeX</button>
                    </div>
                </div>
            </div>

            <!-- 分页 -->
            <div v-if="totalPages > 1" class="flex justify-center gap-2 mt-6">
                <button class="btn btn-outline btn-sm" :disabled="page <= 1" @click="page--; searchFormulas()">上一页</button>
                <span class="self-center text-sm" style="color: var(--text-secondary);">{{ page }} / {{ totalPages }}</span>
                <button class="btn btn-outline btn-sm" :disabled="page >= totalPages" @click="page++; searchFormulas()">下一页</button>
            </div>
        </div>
    `,
    data() {
        return {
            searchText: '', selectedCategory: '',
            categories: [], formulas: [],
            page: 1, total: 0, totalPages: 0, loading: false,
        };
    },
    mounted() {
        this.searchFormulas();
        // 创建防抖搜索函数
        let timer = null;
        this._doSearch = () => {
            clearTimeout(timer);
            timer = setTimeout(() => {
                this.page = 1;
                this.searchFormulas();
            }, 400);
        };
    },
    methods: {
        onSearchInput() {
            this._doSearch();
        },
        async searchFormulas() {
            this.loading = true;
            try {
                const data = await Api.getFormulas(this.selectedCategory || null, this.searchText || null, this.page, 20);
                this.formulas = data.items || [];
                this.total = data.total || 0;
                this.totalPages = data.total_pages || 0;
                this.categories = data.categories || [];
            } catch (e) {
                AppStore.showToast('加载公式失败', 'error');
            } finally { this.loading = false; }
        },
        renderLatex(latex) {
            try { return katex.renderToString(latex, { throwOnError: false, displayMode: true }); }
            catch { return latex; }
        },
        getCategoryName(catId) {
            const cat = this.categories.find(c => c.id === catId);
            return cat ? cat.name : catId;
        },
        async copyLatex(formula) {
            const ok = await Utils.copyToClipboard(formula.latex);
            if (ok) AppStore.showToast('LaTeX代码已复制', 'success', 1500);
        }
    }
};
