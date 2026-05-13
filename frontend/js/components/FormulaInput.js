// 公式输入框组件 - 支持实时 LaTeX 预览 + 语法校验

const FormulaInput = {
    name: 'FormulaInput',
    props: {
        modelValue: { type: String, default: '' },
        placeholder: { type: String, default: '输入数学表达式，如 sin(x)/x 或 x^2 + 2*x + 1' },
        rows: { type: Number, default: 3 },
        label: { type: String, default: '' },
        showPreview: { type: Boolean, default: true }
    },
    emits: ['update:modelValue'],
    template: `
        <div class="formula-input-wrapper">
            <label v-if="label" class="block text-sm font-medium mb-1" style="color: var(--text-secondary);">{{ label }}</label>
            <div class="relative">
                <textarea
                    :value="modelValue"
                    @input="onInput"
                    :placeholder="placeholder"
                    :rows="rows"
                    class="input-field font-mono"
                    :class="{ error: validationError }"
                    spellcheck="false"
                ></textarea>
                <!-- 输入提示 -->
                <div v-if="validationError" class="text-xs mt-1" style="color: var(--error-color);">
                    {{ validationError }}
                </div>
                <div v-else class="text-xs mt-1" style="color: var(--text-secondary); opacity: 0.7;">
                    支持: sin(x), cos(x), tan(x), exp(x), log(x), sqrt(x), pi, E, x**n（幂运算）
                </div>
            </div>
            <!-- LaTeX 预览 -->
            <div v-if="showPreview && modelValue && modelValue.trim()" class="mt-3 p-3 rounded-lg border"
                 style="background: var(--bg-tertiary); border-color: var(--border-color);">
                <span class="text-xs font-medium" style="color: var(--text-secondary);">预览：</span>
                <div class="mt-1 formula-large" v-html="previewHtml"></div>
            </div>
        </div>
    `,
    data() {
        return { validationError: '' };
    },
    computed: {
        previewHtml() {
            try {
                // 尝试将输入转为 LaTeX 友好格式后渲染
                const cleaned = this.modelValue
                    .replace(/\*\*/g, '^')
                    .replace(/\*/g, ' \\cdot ')
                    .replace(/sqrt\(/g, '\\sqrt{');
                // 简单处理：用 KaTeX 渲染
                return katex.renderToString(cleaned, { throwOnError: false, displayMode: true });
            } catch {
                return `<span style="color: var(--text-secondary);">${this.modelValue}</span>`;
            }
        }
    },
    methods: {
        onInput(e) {
            const val = e.target.value;
            this.$emit('update:modelValue', val);
            this.validate(val);
        },
        validate(val) {
            if (!val || !val.trim()) {
                this.validationError = '';
                return;
            }
            // 基础语法检查
            let depth = 0;
            for (const ch of val) {
                if (ch === '(') depth++;
                if (ch === ')') depth--;
                if (depth < 0) {
                    this.validationError = '括号不匹配：多余的右括号';
                    return;
                }
            }
            if (depth !== 0) {
                this.validationError = '括号不匹配：缺少右括号';
                return;
            }
            // 检查危险输入
            if (val.includes('__') || val.includes('import ') || val.includes('eval(')) {
                this.validationError = '表达式包含不安全内容';
                return;
            }
            this.validationError = '';
        }
    }
};
