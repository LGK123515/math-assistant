// 函数绘图页面

const PlotPage = {
    name: 'PlotPage',
    template: `
        <div class="fade-in">
            <h1 class="text-2xl font-bold mb-2" style="color: var(--accent-primary);">📈 函数绘图</h1>
            <p class="text-sm mb-6" style="color: var(--text-secondary);">支持显函数、隐函数、参数方程、极坐标方程绘图，多函数对比，关键点标注</p>

            <div class="grid grid-cols-1 lg:grid-cols-5 gap-6">
                <div class="lg:col-span-2 space-y-4">
                    <div class="card">
                        <label class="block text-sm font-medium mb-3" style="color: var(--text-secondary);">图像类型</label>
                        <div class="flex flex-wrap gap-2 mb-4">
                            <button v-for="t in plotTypes" :key="t.value"
                                    class="btn btn-sm" :class="plotType === t.value ? 'btn-primary' : 'btn-outline'"
                                    @click="plotType = t.value">{{ t.label }}</button>
                        </div>

                        <div v-if="plotType === 'explicit'">
                            <label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">函数表达式（每行一个）</label>
                            <textarea v-model="expressionsText" class="input-field font-mono" rows="4"
                                placeholder="sin(x)\ncos(x)\nx^2"></textarea>
                        </div>
                        <div v-else-if="plotType === 'implicit'">
                            <formula-input v-model="implicitExpr" label="隐函数方程" placeholder="x^2 + y^2 - 1" />
                        </div>
                        <div v-else-if="plotType === 'parametric'">
                            <label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">参数方程（每行一对 x(t);y(t)）</label>
                            <textarea v-model="expressionsText" class="input-field font-mono" rows="4"
                                placeholder="cos(t);sin(t)\n2*cos(t);sin(t)"></textarea>
                            <div class="grid grid-cols-2 gap-3 mt-3">
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">t下限</label><input v-model.number="paramMin" class="input-field text-sm" type="number" /></div>
                                <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">t上限</label><input v-model.number="paramMax" class="input-field text-sm" type="number" /></div>
                            </div>
                        </div>
                        <div v-else-if="plotType === 'polar'">
                            <label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">极坐标方程（每行一个 r(theta)）</label>
                            <textarea v-model="expressionsText" class="input-field font-mono" rows="4"
                                placeholder="1 + cos(theta)\nsin(2*theta)"></textarea>
                        </div>

                        <!-- 坐标轴设置 -->
                        <div class="grid grid-cols-2 gap-3 mt-4">
                            <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">X 范围</label><input v-model.number="xmin" class="input-field text-sm" type="number" step="any" /></div>
                            <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">X 范围</label><input v-model.number="xmax" class="input-field text-sm" type="number" step="any" /></div>
                            <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">Y 范围</label><input v-model.number="ymin" class="input-field text-sm" type="number" step="any" /></div>
                            <div><label class="block text-xs font-medium mb-1" style="color: var(--text-secondary);">Y 范围</label><input v-model.number="ymax" class="input-field text-sm" type="number" step="any" /></div>
                        </div>

                        <label class="flex items-center gap-2 mt-3 text-sm cursor-pointer" style="color: var(--text-secondary);">
                            <input type="checkbox" v-model="showGrid" /> 显示网格
                        </label>

                        <button class="btn btn-primary w-full mt-4" @click="drawPlot" :disabled="loading">
                            {{ loading ? '生成中...' : '▶ 绘制图像' }}
                        </button>
                    </div>
                </div>

                <div class="lg:col-span-3">
                    <div class="card">
                        <plot-viewer :traces="traces" :layout="plotLayout" :key-points="keyPoints" :loading="loading" />
                    </div>
                </div>
            </div>
            <math-keyboard></math-keyboard>
        </div>
    `,
    data() {
        return {
            plotType: 'explicit',
            plotTypes: [
                { value: 'explicit', label: '显函数' },
                { value: 'implicit', label: '隐函数' },
                { value: 'parametric', label: '参数方程' },
                { value: 'polar', label: '极坐标' },
            ],
            expressionsText: '', implicitExpr: '',
            xmin: -10, xmax: 10, ymin: -10, ymax: 10,
            paramMin: 0, paramMax: 6.2832,
            showGrid: true,
            traces: [], keyPoints: [], plotLayout: {}, loading: false,
        };
    },
    methods: {
        async drawPlot() {
            const expressions = (this.plotType === 'implicit')
                ? [this.implicitExpr]
                : this.expressionsText.split('\n').map(s => s.trim()).filter(Boolean);

            if (expressions.length === 0) {
                AppStore.showToast('请输入至少一个表达式', 'warning');
                return;
            }

            this.loading = true;
            try {
                const data = await Api.postPlotData(
                    expressions, [this.xmin, this.xmax], [this.ymin, this.ymax],
                    this.plotType,
                    this.plotType === 'parametric' ? [this.paramMin, this.paramMax] : null,
                    this.showGrid
                );
                this.traces = data.traces || [];
                this.keyPoints = data.key_points || [];
                this.plotLayout = data.layout || {};
            } catch (e) {
                AppStore.showToast('绘图失败：' + e.message, 'error');
            } finally {
                this.loading = false;
            }
        }
    }
};
