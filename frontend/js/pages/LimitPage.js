// 极限计算页面

const LimitPage = {
    name: 'LimitPage',
    template: `
        <div class="fade-in">
            <h1 class="text-2xl font-bold mb-2" style="color: var(--accent-primary);">∞ 极限计算</h1>
            <p class="text-sm mb-6" style="color: var(--text-secondary);">支持数列极限、函数极限、单侧极限、无穷极限、多元函数极限</p>

            <div class="grid grid-cols-1 lg:grid-cols-5 gap-6">
                <!-- 左侧输入面板 -->
                <div class="lg:col-span-2 space-y-4">
                    <div class="card">
                        <label class="block text-sm font-medium mb-3" style="color: var(--text-secondary);">极限类型</label>
                        <div class="flex flex-wrap gap-2 mb-4">
                            <button v-for="t in limitTypes" :key="t.value"
                                    class="btn btn-sm" :class="limitType === t.value ? 'btn-primary' : 'btn-outline'"
                                    @click="limitType = t.value">{{ t.label }}</button>
                        </div>

                        <formula-input v-model="expression" label="函数表达式"
                            placeholder="sin(x)/x 或 (1+1/n)^n"
                            :show-preview="true" />

                        <!-- 参数配置 -->
                        <div class="grid grid-cols-2 gap-3 mt-4">
                            <div>
                                <label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">变量</label>
                                <input v-model="variable" class="input-field text-sm" placeholder="x" />
                            </div>
                            <div>
                                <label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">趋近值</label>
                                <input v-model="point" class="input-field text-sm" placeholder="0 (oo表示正无穷)" />
                            </div>
                        </div>

                        <div v-if="limitType === 'function'" class="mt-3">
                            <label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">方向</label>
                            <select v-model="direction" class="input-field text-sm">
                                <option value="+">双侧极限</option>
                                <option value="left">左极限 (x→a⁻)</option>
                                <option value="right">右极限 (x→a⁺)</option>
                            </select>
                        </div>

                        <button class="btn btn-primary w-full mt-4" @click="calculateLimit" :disabled="loading">
                            {{ loading ? '计算中...' : '▶ 计算极限' }}
                        </button>
                    </div>

                    <!-- 快捷示例 -->
                    <div class="card">
                        <h4 class="text-sm font-medium mb-2" style="color: var(--text-secondary);">快捷示例</h4>
                        <div class="flex flex-wrap gap-1">
                            <button v-for="ex in examples" :key="ex" class="tag cursor-pointer hover:opacity-80"
                                    @click="expression = ex">{{ ex }}</button>
                        </div>
                    </div>
                </div>

                <!-- 右侧结果面板 -->
                <div class="lg:col-span-3">
                    <div class="card">
                        <step-display :steps="steps" :result="result" :loading="loading" :error="errorMsg" />
                    </div>
                </div>
            </div>
            <math-keyboard></math-keyboard>
        </div>
    `,
    data() {
        return {
            limitType: 'function',
            limitTypes: [
                { value: 'function', label: '函数极限' },
                { value: 'sequence', label: '数列极限' },
                { value: 'onesided', label: '单侧极限' },
            ],
            expression: '',
            variable: 'x',
            point: '0',
            direction: '+',
            steps: [],
            result: '',
            loading: false,
            errorMsg: '',
            examples: ['sin(x)/x', '(1-cos(x))/x^2', '(1+1/x)^x', 'tan(x)/x', 'ln(1+x)/x', '(e^x-1)/x'],
        };
    },
    methods: {
        async calculateLimit() {
            if (!this.expression.trim()) {
                this.errorMsg = '请输入表达式';
                return;
            }
            this.loading = true;
            this.errorMsg = '';
            this.steps = [];
            this.result = '';

            try {
                const data = await Api.postLimit(this.expression, this.variable, this.point, this.direction);
                this.steps = data.steps || [];
                this.result = data.result || '';

                // 自动保存到历史
                Api.saveHistory({
                    category: 'limit',
                    input_expression: this.expression,
                    input_params: JSON.stringify({ variable: this.variable, point: this.point, direction: this.direction }),
                    output_result: this.result,
                    output_steps: JSON.stringify(this.steps)
                }).catch(() => {});
            } catch (e) {
                this.errorMsg = e.message || '计算失败';
            } finally {
                this.loading = false;
            }
        }
    }
};
