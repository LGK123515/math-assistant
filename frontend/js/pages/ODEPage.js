// 微分方程页面

const ODEPage = {
    name: 'ODEPage',
    template: `
        <div class="fade-in">
            <h1 class="text-2xl font-bold mb-2" style="color: var(--accent-primary);">∂ 微分方程</h1>
            <p class="text-sm mb-6" style="color: var(--text-secondary);">一阶可分离/齐次/线性方程、高阶常系数线性方程，通解特解推导</p>

            <div class="grid grid-cols-1 lg:grid-cols-5 gap-6">
                <div class="lg:col-span-2 space-y-4">
                    <div class="card">
                        <label class="block text-sm font-medium mb-3" style="color: var(--text-secondary);">方程阶数</label>
                        <div class="flex gap-2 mb-4">
                            <button class="btn btn-sm" :class="odeOrder === 'first' ? 'btn-primary' : 'btn-outline'"
                                    @click="odeOrder = 'first'">一阶方程</button>
                            <button class="btn btn-sm" :class="odeOrder === 'higher' ? 'btn-primary' : 'btn-outline'"
                                    @click="odeOrder = 'higher'">高阶方程</button>
                        </div>

                        <formula-input v-model="equation" label="微分方程"
                            placeholder="Derivative(y(x), x) - y(x) 或 y' - y = x" />

                        <div class="grid grid-cols-3 gap-3 mt-3">
                            <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">自变量</label><input v-model="indepVar" class="input-field text-sm" placeholder="x" /></div>
                            <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">因变量</label><input v-model="depVar" class="input-field text-sm" placeholder="y" /></div>
                            <div v-if="odeOrder === 'first'">
                                <label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">方程类型</label>
                                <select v-model="odeType" class="input-field text-sm">
                                    <option value="auto">自动判断</option>
                                    <option value="separable">可分离变量</option>
                                    <option value="homogeneous">齐次方程</option>
                                    <option value="linear">一阶线性</option>
                                </select>
                            </div>
                        </div>

                        <button class="btn btn-primary w-full mt-4" @click="solve" :disabled="loading">
                            {{ loading ? '求解中...' : '▶ 求解方程' }}
                        </button>
                    </div>
                    <div class="card">
                        <h4 class="text-sm font-medium mb-2" style="color: var(--text-secondary);">快捷示例</h4>
                        <div class="flex flex-wrap gap-1">
                            <button v-for="ex in examples" :key="ex" class="tag cursor-pointer" @click="equation = ex">{{ ex }}</button>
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
            odeOrder: 'first', equation: '', indepVar: 'x', depVar: 'y', odeType: 'auto',
            steps: [], result: '', loading: false, errorMsg: '',
            examples: ['Derivative(y(x), x) - y(x)', 'y\' - 2*y - exp(x)', 'y\'\' + y\' - 2*y', 'y\'\' + 4*y\' + 4*y'],
        };
    },
    methods: {
        async solve() {
            if (!this.equation.trim()) { this.errorMsg = '请输入微分方程'; return; }
            this.loading = true; this.errorMsg = ''; this.steps = []; this.result = '';
            try {
                let data;
                if (this.odeOrder === 'first') {
                    data = await Api.postFirstOrderODE(this.equation, this.indepVar, this.depVar, this.odeType);
                } else {
                    data = await Api.postHigherOrderODE(this.equation, this.indepVar, this.depVar);
                }
                this.steps = data.steps || [];
                this.result = data.general_solution || '';
                Api.saveHistory({ category: 'ode', input_expression: this.equation, input_params: JSON.stringify({ order: this.odeOrder }), output_result: this.result, output_steps: JSON.stringify(this.steps) }).catch(() => {});
            } catch (e) { this.errorMsg = e.message || '求解失败'; } finally { this.loading = false; }
        }
    }
};
