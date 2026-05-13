// 导数与微分页面

const DerivativePage = {
    name: 'DerivativePage',
    template: `
        <div class="fade-in">
            <h1 class="text-2xl font-bold mb-2" style="color: var(--accent-primary);">Δ 导数与微分</h1>
            <p class="text-sm mb-6" style="color: var(--text-secondary);">一阶/高阶导数、隐函数求导、参数方程求导、偏导数、方向导数、切线法线</p>

            <div class="grid grid-cols-1 lg:grid-cols-5 gap-6">
                <div class="lg:col-span-2 space-y-4">
                    <div class="card">
                        <label class="block text-sm font-medium mb-3" style="color: var(--text-secondary);">求导类型</label>
                        <div class="flex flex-wrap gap-2 mb-4">
                            <button v-for="t in derivTypes" :key="t.value"
                                    class="btn btn-sm" :class="derivType === t.value ? 'btn-primary' : 'btn-outline'"
                                    @click="derivType = t.value">{{ t.label }}</button>
                        </div>

                        <!-- 常规求导 -->
                        <template v-if="derivType === 'normal'">
                            <formula-input v-model="expression" label="函数表达式" placeholder="x^3 + 2*x^2 - sin(x)" />
                            <div class="grid grid-cols-2 gap-3 mt-3">
                                <div>
                                    <label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">变量</label>
                                    <input v-model="variable" class="input-field text-sm" placeholder="x" />
                                </div>
                                <div>
                                    <label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">阶数</label>
                                    <input v-model.number="order" class="input-field text-sm" type="number" min="1" max="10" />
                                </div>
                            </div>
                        </template>

                        <!-- 隐函数 -->
                        <template v-if="derivType === 'implicit'">
                            <formula-input v-model="equation" label="隐函数方程" placeholder="x^2 + y^2 - 1 = 0" />
                            <div class="grid grid-cols-2 gap-3 mt-3">
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">因变量</label><input v-model="depVar" class="input-field text-sm" placeholder="y" /></div>
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">自变量</label><input v-model="indepVar" class="input-field text-sm" placeholder="x" /></div>
                            </div>
                        </template>

                        <!-- 参数方程 -->
                        <template v-if="derivType === 'parametric'">
                            <formula-input v-model="xExpr" label="x(t) 表达式" placeholder="cos(t)" />
                            <formula-input v-model="yExpr" label="y(t) 表达式" placeholder="sin(t)" />
                            <div class="mt-3">
                                <label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">参数</label>
                                <input v-model="paramVar" class="input-field text-sm" placeholder="t" />
                            </div>
                        </template>

                        <!-- 偏导数 -->
                        <template v-if="derivType === 'partial'">
                            <formula-input v-model="expression" label="多元函数表达式" placeholder="x^2 + y^2 + x*y" />
                            <div class="mt-3">
                                <label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">变量列表（逗号分隔）</label>
                                <input v-model="multiVars" class="input-field text-sm" placeholder="x, y" />
                            </div>
                        </template>

                        <!-- 方向导数 -->
                        <template v-if="derivType === 'directional'">
                            <formula-input v-model="expression" label="多元函数表达式" placeholder="x^2 + y^2" />
                            <div class="grid grid-cols-2 gap-3 mt-3">
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">求导点</label><input v-model="ptStr" class="input-field text-sm" placeholder="1, 2" /></div>
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">方向向量</label><input v-model="dirStr" class="input-field text-sm" placeholder="1, 1" /></div>
                            </div>
                        </template>

                        <!-- 切线法线 -->
                        <template v-if="derivType === 'tangent'">
                            <formula-input v-model="expression" label="函数表达式" placeholder="x^2" />
                            <div class="grid grid-cols-2 gap-3 mt-3">
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">变量</label><input v-model="variable" class="input-field text-sm" placeholder="x" /></div>
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">切点x₀</label><input v-model.number="x0" class="input-field text-sm" type="number" step="any" /></div>
                            </div>
                        </template>

                        <button class="btn btn-primary w-full mt-4" @click="calculate" :disabled="loading">
                            {{ loading ? '计算中...' : '▶ 计算' }}
                        </button>
                    </div>
                    <div class="card">
                        <h4 class="text-sm font-medium mb-2" style="color: var(--text-secondary);">快捷示例</h4>
                        <div class="flex flex-wrap gap-1">
                            <button v-for="ex in examples" :key="ex" class="tag cursor-pointer" @click="loadExample(ex)">{{ ex.split(':')[0] }}</button>
                        </div>
                    </div>
                </div>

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
            derivType: 'normal',
            derivTypes: [
                { value: 'normal', label: '常规求导' },
                { value: 'implicit', label: '隐函数' },
                { value: 'parametric', label: '参数方程' },
                { value: 'partial', label: '偏导数' },
                { value: 'directional', label: '方向导数' },
                { value: 'tangent', label: '切线法线' },
            ],
            expression: '', equation: '', xExpr: '', yExpr: '', paramVar: 't', depVar: 'y', indepVar: 'x',
            variable: 'x', order: 1, multiVars: 'x, y', ptStr: '0, 0', dirStr: '1, 0', x0: 0,
            steps: [], result: '', loading: false, errorMsg: '',
            examples: ['x^3+2x^2:x^3+2*x^2', 'sin(x)*cos(x):sin(x)*cos(x)', 'exp(x^2):exp(x^2)']
        };
    },
    methods: {
        async calculate() {
            this.loading = true;
            this.errorMsg = '';
            this.steps = [];
            this.result = '';
            try {
                let data;
                switch (this.derivType) {
                    case 'normal':
                        data = await Api.postDerivative(this.expression, this.variable, this.order);
                        break;
                    case 'implicit':
                        data = await Api.postImplicitDerivative(this.equation, this.depVar, this.indepVar);
                        break;
                    case 'parametric':
                        data = await Api.postParametricDerivative(this.xExpr, this.yExpr, this.paramVar);
                        this.result = data.dy_dx || '';
                        break;
                    case 'partial':
                        data = await Api.postPartialDerivative(this.expression, this.multiVars.split(',').map(s => s.trim()));
                        break;
                    case 'directional':
                        const pt = this.ptStr.split(',').map(Number);
                        const dir = this.dirStr.split(',').map(Number);
                        data = await Api.postDirectionalDerivative(this.expression, pt, dir);
                        break;
                    case 'tangent':
                        data = await Api.postTangentNormal(this.expression, this.variable, this.x0);
                        break;
                }
                this.steps = data.steps || [];
                if (!this.result) this.result = data.result || '';
                Api.saveHistory({
                    category: 'derivative',
                    input_expression: this.expression || this.equation,
                    input_params: JSON.stringify({ type: this.derivType }),
                    output_result: this.result,
                    output_steps: JSON.stringify(this.steps)
                }).catch(() => {});
            } catch (e) {
                this.errorMsg = e.message || '计算失败';
            } finally {
                this.loading = false;
            }
        },
        loadExample(ex) {
            const [label, expr] = ex.split(':');
            this.expression = expr || label;
        }
    }
};
