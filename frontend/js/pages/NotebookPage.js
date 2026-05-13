// 错题本与计算历史页面

const NotebookPage = {
    name: 'NotebookPage',
    template: `
        <div class="fade-in">
            <div class="flex items-center justify-between mb-6">
                <div>
                    <h1 class="text-2xl font-bold" style="color: var(--accent-primary);">📝 错题本 & 计算历史</h1>
                    <p class="text-sm" style="color: var(--text-secondary);">自动保存计算记录，手动管理错题</p>
                </div>
                <button class="btn btn-primary btn-sm" @click="showAddModal = true">+ 添加错题</button>
            </div>

            <!-- 标签页切换 -->
            <div class="flex gap-1 mb-6 border-b pb-2" style="border-color: var(--border-color);">
                <button v-for="tab in tabs" :key="tab.value"
                        class="px-4 py-2 text-sm rounded-t-lg transition-colors"
                        :style="activeTab === tab.value ? { background: 'var(--bg-tertiary)', color: 'var(--accent-primary)', fontWeight: '600' } : { color: 'var(--text-secondary)' }"
                        @click="activeTab = tab.value; loadData()">
                    {{ tab.label }}
                </button>
            </div>

            <!-- 计算历史列表 -->
            <div v-if="activeTab === 'history'">
                <div class="flex flex-wrap gap-2 mb-4">
                    <button v-for="cat in categoryFilters" :key="cat.value"
                            class="btn btn-sm" :class="historyFilter === cat.value ? 'btn-primary' : 'btn-outline'"
                            @click="historyFilter = cat.value; loadData()">{{ cat.label }}</button>
                </div>

                <div v-if="loading" class="py-8"><loading-spinner /></div>
                <div v-else-if="items.length === 0" class="text-center py-8" style="color: var(--text-secondary);">
                    <p>暂无计算记录</p>
                </div>
                <div v-else class="space-y-3">
                    <div v-for="item in items" :key="item.id" class="card">
                        <div class="flex justify-between items-start">
                            <div class="flex-1">
                                <div class="flex items-center gap-2 mb-2">
                                    <span class="tag text-xs">{{ getCategoryLabel(item.category) }}</span>
                                    <span class="text-xs" style="color: var(--text-secondary);">{{ formatDate(item.created_at) }}</span>
                                </div>
                                <p class="font-mono text-sm mb-1">{{ item.input_expression }}</p>
                                <p class="text-sm" style="color: var(--accent-light);" v-html="renderKatex(item.output_result)"></p>
                            </div>
                            <button class="btn btn-sm text-xs opacity-50 hover:opacity-100"
                                    style="color: var(--error-color);"
                                    @click="deleteItem(item.id)">🗑 删除</button>
                        </div>
                    </div>
                </div>

                <!-- 历史操作 -->
                <div v-if="items.length > 0" class="mt-4 flex gap-2">
                    <button class="btn btn-outline btn-sm" @click="exportData">导出JSON</button>
                    <button class="btn btn-danger btn-sm" @click="clearAll">清空全部</button>
                </div>
            </div>

            <!-- 错题本列表 -->
            <div v-if="activeTab === 'notebook'">
                <div class="flex flex-wrap gap-2 mb-4">
                    <button v-for="cat in categoryFilters" :key="cat.value"
                            class="btn btn-sm" :class="notebookFilter === cat.value ? 'btn-primary' : 'btn-outline'"
                            @click="notebookFilter = cat.value; loadData()">{{ cat.label }}</button>
                </div>

                <div v-if="loading" class="py-8"><loading-spinner /></div>
                <div v-else-if="items.length === 0" class="text-center py-8" style="color: var(--text-secondary);">
                    <p>暂无错题记录</p>
                </div>
                <div v-else class="space-y-3">
                    <div v-for="item in items" :key="item.id" class="card">
                        <h4 class="font-medium mb-1">{{ item.title }}</h4>
                        <div class="text-sm mb-2" style="color: var(--accent-light);" v-html="renderKatex(item.problem)"></div>
                        <div v-if="item.error_reason" class="text-sm mb-1" style="color: var(--error-color);">
                            错误原因：{{ item.error_reason }}
                        </div>
                        <div v-if="item.correct_solution" class="text-sm" style="color: var(--success-color);" v-html="renderKatex(item.correct_solution)"></div>
                        <div class="flex justify-between items-center mt-3">
                            <span class="tag text-xs">{{ getCategoryLabel(item.category) }}</span>
                            <button class="btn btn-sm text-xs opacity-50 hover:opacity-100"
                                    style="color: var(--error-color);"
                                    @click="deleteNotebookItem(item.id)">🗑 删除</button>
                        </div>
                    </div>
                </div>
            </div>

            <!-- 添加错题模态框 -->
            <div v-if="showAddModal" class="fixed inset-0 z-50 flex items-center justify-center p-4"
                 style="background: rgba(0,0,0,0.5);" @click.self="showAddModal = false">
                <div class="card max-w-lg w-full fade-in" style="max-height: 80vh; overflow-y: auto;">
                    <h3 class="font-semibold mb-4">添加错题</h3>
                    <div class="space-y-3">
                        <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">标题</label><input v-model="newError.title" class="input-field text-sm" /></div>
                        <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">分类</label>
                            <select v-model="newError.category" class="input-field text-sm">
                                <option v-for="cat in categoryFilters.slice(0,6)" :key="cat.value" :value="cat.value">{{ cat.label }}</option>
                            </select>
                        </div>
                        <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">题目（LaTeX）</label><textarea v-model="newError.problem" class="input-field text-sm" rows="3"></textarea></div>
                        <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">错误原因</label><textarea v-model="newError.error_reason" class="input-field text-sm" rows="2"></textarea></div>
                        <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">正确解法（LaTeX）</label><textarea v-model="newError.correct_solution" class="input-field text-sm" rows="3"></textarea></div>
                    </div>
                    <div class="flex justify-end gap-2 mt-4">
                        <button class="btn btn-outline btn-sm" @click="showAddModal = false">取消</button>
                        <button class="btn btn-primary btn-sm" @click="addError">保存</button>
                    </div>
                </div>
            </div>
        </div>
    `,
    data() {
        return {
            activeTab: 'history', showAddModal: false,
            tabs: [{ value: 'history', label: '计算历史' }, { value: 'notebook', label: '错题本' }],
            categoryFilters: [
                { value: '', label: '全部' }, { value: 'limit', label: '极限' },
                { value: 'derivative', label: '导数' }, { value: 'integral', label: '积分' },
                { value: 'series', label: '级数' }, { value: 'ode', label: '微分方程' },
            ],
            historyFilter: '', notebookFilter: '',
            items: [], loading: false,
            newError: { title: '', category: 'limit', problem: '', error_reason: '', correct_solution: '' },
        };
    },
    mounted() { this.loadData(); },
    methods: {
        async loadData() {
            this.loading = true;
            try {
                const filter = this.activeTab === 'history' ? this.historyFilter : this.notebookFilter;
                if (this.activeTab === 'history') {
                    const data = await Api.getHistory(filter || null);
                    this.items = data.items || [];
                } else {
                    const data = await Api.getNotebook(filter || null);
                    this.items = data.items || [];
                }
            } catch (e) { AppStore.showToast('加载失败', 'error'); }
            finally { this.loading = false; }
        },
        async deleteItem(id) {
            try { await Api.deleteHistory(id); this.loadData(); AppStore.showToast('已删除', 'success', 1500); }
            catch (e) { AppStore.showToast('删除失败', 'error'); }
        },
        async deleteNotebookItem(id) {
            try { await Api.deleteNotebook(id); this.loadData(); AppStore.showToast('已删除', 'success', 1500); }
            catch (e) { AppStore.showToast('删除失败', 'error'); }
        },
        async clearAll() {
            AppStore.showModal('确认清空', '<p>确定要清空所有计算历史吗？此操作不可撤销。</p>', async () => {
                try { await Api.clearHistory(); this.items = []; AppStore.showToast('已清空', 'success'); }
                catch (e) { AppStore.showToast('清空失败', 'error'); }
            });
        },
        async addError() {
            if (!this.newError.title || !this.newError.problem) {
                AppStore.showToast('请填写标题和题目', 'warning'); return;
            }
            try {
                await Api.addNotebook(this.newError);
                this.showAddModal = false;
                this.newError = { title: '', category: 'limit', problem: '', error_reason: '', correct_solution: '' };
                this.loadData();
                AppStore.showToast('错题已添加', 'success');
            } catch (e) { AppStore.showToast('添加失败', 'error'); }
        },
        exportData() {
            const json = JSON.stringify(this.items, null, 2);
            Utils.copyToClipboard(json).then(() => AppStore.showToast('数据已复制到剪贴板', 'success'));
        },
        formatDate(d) { return Utils.formatDate(d); },
        getCategoryLabel(k) { return Utils.getCategoryLabel(k); },
        renderKatex(latex) {
            try { return katex.renderToString(latex, { throwOnError: false, displayMode: false }); }
            catch { return latex; }
        }
    }
};
