// 无穷级数页面

const SeriesPage = {
    name: 'SeriesPage',
    template: `
        <div class="fade-in">
            <h1 class="text-2xl font-bold mb-2" style="color: var(--accent-primary);">∑ 无穷级数</h1>
            <p class="text-sm mb-6" style="color: var(--text-secondary);">敛散性判断、幂级数收敛域与和函数、泰勒/麦克劳林/傅里叶展开</p>

            <div class="grid grid-cols-1 lg:grid-cols-5 gap-6">
                <div class="lg:col-span-2 space-y-4">
                    <div class="card">
                        <label class="block text-sm font-medium mb-3" style="color: var(--text-secondary);">级数操作</label>
                        <div class="flex flex-wrap gap-2 mb-4">
                            <button v-for="t in seriesOps" :key="t.value"
                                    class="btn btn-sm" :class="opType === t.value ? 'btn-primary' : 'btn-outline'"
                                    @click="opType = t.value">{{ t.label }}</button>
                        </div>

                        <formula-input v-model="expression" label="表达式"
                            :placeholder="opType === 'convergence' ? '通项如 1/n^2' : opType === 'power' ? 'x^n/n' : 'sin(x)'" />

                        <template v-if="opType === 'convergence'">
                            <div class="grid grid-cols-2 gap-3 mt-3">
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">指标变量</label><input v-model="indexVar" class="input-field text-sm" placeholder="n" /></div>
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">判别法</label>
                                    <select v-model="testMethod" class="input-field text-sm">
                                        <option value="auto">自动判断</option>
                                        <option value="ratio">比值判别法</option>
                                        <option value="root">根值判别法</option>
                                        <option value="comparison">比较判别法</option>
                                        <option value="leibniz">莱布尼茨判别法</option>
                                    </select>
                                </div>
                            </div>
                        </template>

                        <template v-if="opType === 'power'">
                            <div class="grid grid-cols-2 gap-3 mt-3">
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">变量</label><input v-model="variable" class="input-field text-sm" placeholder="x" /></div>
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">中心点</label><input v-model="center" class="input-field text-sm" placeholder="0" /></div>
                            </div>
                        </template>

                        <template v-if="opType === 'expand'">
                            <div class="grid grid-cols-2 gap-3 mt-3">
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">变量</label><input v-model="variable" class="input-field text-sm" placeholder="x" /></div>
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">展开点</label><input v-model="point" class="input-field text-sm" placeholder="0" /></div>
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">阶数</label><input v-model.number="order" class="input-field text-sm" type="number" min="1" max="20" /></div>
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">类型</label>
                                    <select v-model="expandType" class="input-field text-sm">
                                        <option value="taylor">泰勒级数</option>
                                        <option value="maclaurin">麦克劳林级数</option>
                                        <option value="fourier">傅里叶级数</option>
                                    </select>
                                </div>
                            </div>
                        </template>

                        <button class="btn btn-primary w-full mt-4" @click="calculate" :disabled="loading">
                            {{ loading ? '计算中...' : '▶ 计算' }}
                        </button>
                    </div>
                    <div class="card">
                        <h4 class="text-sm font-medium mb-2" style="color: var(--text-secondary);">快捷示例</h4>
                        <div class="flex flex-wrap gap-1">
                            <button v-for="ex in examples" :key="ex" class="tag cursor-pointer" @click="expression = ex">{{ ex }}</button>
                        </div>
                    </div>
                </div>
                <div class="lg:col-span-3">
                    <div class="card"><step-display :steps="steps" :result="result" :loading="loading" :error="errorMsg" /></div>
                </div>
            </div>
            <math-keyboard></math-keyboard>
        </div>
    `,
    data() {
        return {
            opType: 'convergence',
            seriesOps: [
                { value: 'convergence', label: '敛散性判断' },
                { value: 'power', label: '幂级数' },
                { value: 'expand', label: '级数展开' },
            ],
            expression: '', indexVar: 'n', testMethod: 'auto',
            variable: 'x', center: '0', point: '0', order: 6, expandType: 'taylor',
            steps: [], result: '', loading: false, errorMsg: '',
            examples: ['1/n^2', '(-1)^n/n', 'exp(x)', 'sin(x)', 'cos(x)', '1/(1-x)'],
        };
    },
    methods: {
        async calculate() {
            if (!this.expression.trim()) { this.errorMsg = '请输入表达式'; return; }
            this.loading = true; this.errorMsg = ''; this.steps = []; this.result = '';
            try {
                let data;
                if (this.opType === 'convergence') {
                    data = await Api.postConvergenceTest(this.expression, this.indexVar, this.testMethod);
                    this.result = data.converges === true ? '级数收敛' : data.converges === false ? '级数发散' : '结果不明确';
                } else if (this.opType === 'power') {
                    data = await Api.postPowerSeries(this.expression, this.variable, this.center);
                    this.result = data.sum_function || '';
                } else {
                    data = await Api.postSeriesExpand(this.expression, this.variable, this.point, this.order, this.expandType);
                    this.result = data.expansion || '';
                }
                this.steps = data.steps || [];
                Api.saveHistory({ category: 'series', input_expression: this.expression, input_params: JSON.stringify({ op: this.opType }), output_result: this.result, output_steps: JSON.stringify(this.steps) }).catch(() => {});
            } catch (e) { this.errorMsg = e.message || '计算失败'; } finally { this.loading = false; }
        }
    }
};
