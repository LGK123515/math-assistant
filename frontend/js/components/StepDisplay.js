// 分步解析展示组件 - 可折叠步骤列表 + LaTeX 渲染 + 一键复制

const StepDisplay = {
    name: 'StepDisplay',
    props: {
        steps: { type: Array, default: () => [] },
        result: { type: String, default: '' },
        loading: { type: Boolean, default: false },
        error: { type: String, default: '' }
    },
    template: `
        <div class="step-display">
            <!-- 加载状态 -->
            <loading-spinner v-if="loading" message="正在计算，请稍候..." />

            <!-- 错误提示 -->
            <div v-if="error" class="p-4 rounded-lg border" style="background: #fef2f2; border-color: #fecaca; color: var(--error-color);">
                <div class="flex items-start gap-2">
                    <span class="text-lg">⚠</span>
                    <div>
                        <p class="font-medium">计算出错</p>
                        <p class="text-sm mt-1">{{ error }}</p>
                    </div>
                </div>
            </div>

            <!-- 步骤列表 -->
            <div v-if="!loading && steps.length > 0" class="fade-in">
                <div class="flex items-center justify-between mb-3">
                    <h3 class="text-lg font-semibold" style="color: var(--accent-primary);">求解步骤</h3>
                    <button class="btn btn-outline btn-sm" @click="copyAllSteps">
                        <span>📋</span> 复制全部步骤
                    </button>
                </div>

                <div class="space-y-3">
                    <div v-for="(step, idx) in steps" :key="idx"
                         class="card cursor-pointer hover:shadow-md transition-shadow"
                         :class="{ 'border-l-4 border-l-blue-500': idx === steps.length - 1 }">
                        <div class="flex items-start gap-3" @click="toggleStep(idx)">
                            <span class="flex-shrink-0 w-7 h-7 rounded-full flex items-center justify-center text-xs font-bold text-white"
                                  :style="{ background: idx === steps.length - 1 ? 'var(--success-color)' : 'var(--accent-primary)' }">
                                {{ idx + 1 }}
                            </span>
                            <div class="flex-1 min-w-0">
                                <p class="text-xs mb-2" style="color: var(--text-secondary);">{{ step.description }}</p>
                                <div class="formula-large" v-html="renderLatex(step.latex)"></div>
                                <button class="mt-2 text-xs flex items-center gap-1 hover:underline"
                                        style="color: var(--accent-light);"
                                        @click.stop="copyStep(step)">
                                    📋 复制此步
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- 空状态 -->
            <div v-if="!loading && steps.length === 0 && !error"
                 class="text-center py-8" style="color: var(--text-secondary);">
                <p class="text-lg">📖</p>
                <p class="mt-2">输入表达式并点击计算，查看分步求解过程</p>
            </div>
        </div>
    `,
    data() {
        return { collapsed: {} };
    },
    methods: {
        renderLatex(latex) {
            try {
                return katex.renderToString(latex, {
                    throwOnError: false,
                    displayMode: true,
                    trust: true
                });
            } catch {
                return `<span>${latex}</span>`;
            }
        },
        toggleStep(idx) {
            // 步骤默认展开，点击可折叠（保留为扩展功能）
        },
        async copyStep(step) {
            const text = `${step.description}\n${step.latex}`;
            const ok = await Utils.copyToClipboard(text);
            if (ok) {
                AppStore.showToast('已复制到剪贴板', 'success', 1500);
            }
        },
        async copyAllSteps() {
            const text = this.steps.map((s, i) =>
                `步骤${i+1}：${s.description}\n${s.latex}`
            ).join('\n\n') + (this.result ? `\n\n结果：${this.result}` : '');
            const ok = await Utils.copyToClipboard(text);
            if (ok) {
                AppStore.showToast('全部步骤已复制到剪贴板', 'success', 2000);
            }
        }
    }
};
