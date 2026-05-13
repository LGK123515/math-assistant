// Plotly 函数图像渲染组件

const PlotViewer = {
    name: 'PlotViewer',
    props: {
        traces: { type: Array, default: () => [] },
        layout: { type: Object, default: () => ({}) },
        keyPoints: { type: Array, default: () => [] },
        loading: { type: Boolean, default: false }
    },
    template: `
        <div class="plot-viewer">
            <div v-if="loading" class="flex justify-center py-12">
                <loading-spinner message="生成图像中..." />
            </div>
            <div v-else-if="traces.length === 0" class="text-center py-12" style="color: var(--text-secondary);">
                <p class="text-3xl">📈</p>
                <p class="mt-2">输入函数表达式并设置参数，点击绘图</p>
            </div>
            <div v-else>
                <div ref="plotContainer" style="width: 100%; min-height: 450px;" class="rounded-lg border"
                     :style="{ borderColor: 'var(--border-color)' }"></div>
                <!-- 关键点标注 -->
                <div v-if="keyPoints.length > 0" class="mt-4">
                    <h4 class="text-sm font-medium mb-2" style="color: var(--text-secondary);">关键点</h4>
                    <div class="flex flex-wrap gap-2">
                        <span v-for="(pt, i) in keyPoints" :key="i" class="tag text-xs">
                            {{ pt.label }}
                        </span>
                    </div>
                </div>
                <!-- 操作按钮 -->
                <div class="flex gap-2 mt-4">
                    <button class="btn btn-outline btn-sm" @click="resetZoom">重置缩放</button>
                    <button class="btn btn-outline btn-sm" @click="downloadImage">保存图片</button>
                </div>
            </div>
        </div>
    `,
    watch: {
        traces: {
            handler() { this.$nextTick(() => this.renderPlot()); },
            deep: true
        }
    },
    mounted() {
        if (this.traces.length > 0) {
            this.$nextTick(() => this.renderPlot());
        }
    },
    methods: {
        renderPlot() {
            if (!this.$refs.plotContainer) return;
            if (this.traces.length === 0) return;

            const layoutConfig = {
                ...this.layout,
                template: 'plotly_white',
                paper_bgcolor: 'transparent',
                plot_bgcolor: 'rgba(0,0,0,0.02)',
                font: { color: '#1a1a2e', size: 13 },
                margin: { l: 60, r: 30, t: 30, b: 60 },
                autosize: true,
                responsive: true,
                hovermode: 'closest',
                legend: { x: 0, y: 1.1, orientation: 'h' },
            };

            const config = {
                responsive: true,
                displayModeBar: true,
                modeBarButtonsToRemove: ['lasso2d', 'select2d'],
                displaylogo: false,
                toImageButtonOptions: {
                    format: 'png',
                    filename: 'math_plot',
                    scale: 2
                }
            };

            try {
                Plotly.react(this.$refs.plotContainer, this.traces, layoutConfig, config);
            } catch (e) {
                console.error('Plot rendering error:', e);
            }
        },
        resetZoom() {
            if (this.$refs.plotContainer) {
                Plotly.relayout(this.$refs.plotContainer, {
                    'xaxis.autorange': true,
                    'yaxis.autorange': true
                });
            }
        },
        downloadImage() {
            if (this.$refs.plotContainer) {
                Plotly.downloadImage(this.$refs.plotContainer, {
                    format: 'png',
                    width: 1200,
                    height: 800,
                    filename: 'math_function_plot'
                });
            }
        }
    }
};
