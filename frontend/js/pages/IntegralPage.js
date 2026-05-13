// 积分运算页面

const IntegralPage = {
    name: 'IntegralPage',
    template: `
        <div class="fade-in">
            <h1 class="text-2xl font-bold mb-2" style="color: var(--accent-primary);">∫ 积分运算</h1>
            <p class="text-sm mb-6" style="color: var(--text-secondary);">不定积分、定积分、反常积分、二/三重积分、积分应用</p>

            <div class="grid grid-cols-1 lg:grid-cols-5 gap-6">
                <div class="lg:col-span-2 space-y-4">
                    <div class="card">
                        <label class="block text-sm font-medium mb-3" style="color: var(--text-secondary);">积分类型</label>
                        <div class="flex flex-wrap gap-2 mb-4">
                            <button v-for="t in integralTypes" :key="t.value"
                                    class="btn btn-sm" :class="integralType === t.value ? 'btn-primary' : 'btn-outline'"
                                    @click="integralType = t.value">{{ t.label }}</button>
                        </div>

                        <formula-input v-model="expression" label="被积函数" placeholder="x*sin(x) 或 x^2 + y^2" />

                        <!-- 通用参数 -->
                        <div class="grid grid-cols-2 gap-3 mt-4">
                            <div>
                                <label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">积分变量</label>
                                <input v-model="variable" class="input-field text-sm" placeholder="x" />
                            </div>
                            <template v-if="integralType === 'definite' || integralType === 'improper'">
                                <div>
                                    <label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">下限</label>
                                    <input v-model="lower" class="input-field text-sm" placeholder="0 (oo=无穷)" />
                                </div>
                                <div>
                                    <label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">上限</label>
                                    <input v-model="upper" class="input-field text-sm" placeholder="1 (oo=无穷)" />
                                </div>
                            </template>
                        </div>

                        <!-- 应用类型 -->
                        <template v-if="integralType === 'application'">
                            <div class="mt-3">
                                <label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">应用类型</label>
                                <select v-model="appType" class="input-field text-sm">
                                    <option value="area">面积</option>
                                    <option value="volume">旋转体体积</option>
                                    <option value="arc_length">弧长</option>
                                </select>
                            </div>
                            <div class="grid grid-cols-2 gap-3 mt-3">
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">下限</label><input v-model="lower" class="input-field text-sm" /></div>
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">上限</label><input v-model="upper" class="input-field text-sm" /></div>
                            </div>
                        </template>

                        <!-- 二重积分额外参数 -->
                        <template v-if="integralType === 'double'">
                            <div class="mt-3 p-3 rounded-lg" style="background: var(--bg-tertiary);">
                                <p class="text-xs font-medium mb-2" style="color: var(--text-secondary);">积分区域（第二个变量）</p>
                                <div class="grid grid-cols-3 gap-2">
                                    <div><label class="block text-xs mb-1" style="color: var(--text-secondary);">变量</label><input v-model="var2" class="input-field text-sm" placeholder="y" /></div>
                                    <div><label class="block text-xs mb-1" style="color: var(--text-secondary);">下限</label><input v-model="var2l" class="input-field text-sm" placeholder="0" /></div>
                                    <div><label class="block text-xs mb-1" style="color: var(--text-secondary);">上限</label><input v-model="var2u" class="input-field text-sm" placeholder="1" /></div>
                                </div>
                            </div>
                        </template>

                        <button class="btn btn-primary w-full mt-4" @click="calculate" :disabled="loading">
                            {{ loading ? '计算中...' : '▶ 计算积分' }}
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
            integralType: 'indefinite',
            integralTypes: [
                { value: 'indefinite', label: '不定积分' },
                { value: 'definite', label: '定积分' },
                { value: 'improper', label: '反常积分' },
                { value: 'double', label: '二重积分' },
                { value: 'triple', label: '三重积分' },
                { value: 'application', label: '积分应用' },
            ],
            expression: '', variable: 'x', lower: '0', upper: '1',
            var2: 'y', var2l: '0', var2u: '1',
            appType: 'area',
            steps: [], result: '', loading: false, errorMsg: '',
            examples: ['x*sin(x)', '1/(x^2+1)', 'exp(-x^2)', 'x^2*cos(x)', 'sin(x)/x', 'ln(x)'],
        };
    },
    methods: {
        async calculate() {
            if (!this.expression.trim()) { this.errorMsg = '请输入表达式'; return; }
            this.loading = true;
            this.errorMsg = '';
            this.steps = [];
            this.result = '';
            try {
                let data;
                switch (this.integralType) {
                    case 'indefinite':
                        data = await Api.postIndefiniteIntegral(this.expression, this.variable);
                        break;
                    case 'definite':
                        data = await Api.postDefiniteIntegral(this.expression, this.variable, this.lower, this.upper);
                        break;
                    case 'improper':
                        data = await Api.postImproperIntegral(this.expression, this.variable, this.lower, this.upper);
                        break;
                    case 'double':
                        data = await Api.postDoubleIntegral(this.expression, this.variable, this.lower, this.upper, this.var2, this.var2l, this.var2u);
                        break;
                    case 'triple':
                        data = await Api.postTripleIntegral(this.expression, this.variable, this.lower, this.upper, this.var2, this.var2l, this.var2u, 'z', '0', '1');
                        break;
                    case 'application':
                        data = await Api.postIntegralApplication(this.expression, this.appType, this.variable, this.lower, this.upper);
                        break;
                }
                this.steps = data.steps || [];
                this.result = data.result || '';
                Api.saveHistory({
                    category: 'integral',
                    input_expression: this.expression,
                    input_params: JSON.stringify({ type: this.integralType, variable: this.variable }),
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
