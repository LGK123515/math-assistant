// 数学符号虚拟键盘组件
// 追踪最后聚焦的输入框，点击符号插入到光标位置

const MathKeyboard = {
    name: 'MathKeyboard',
    template: `
        <div class="math-keyboard card" :class="{ collapsed: !open }" style="position:sticky;bottom:0;z-index:30;margin-top:1rem;">
            <!-- 标题栏 -->
            <div class="flex items-center justify-between mb-2 cursor-pointer"
                 @click="open = !open"
                 style="user-select:none;">
                <span class="text-sm font-medium" style="color: var(--accent-primary);">
                    ⌨ 数学符号键盘
                    <span class="text-xs ml-2" style="color: var(--text-secondary);">{{ open ? '点击收起' : '点击展开' }}</span>
                </span>
                <span class="text-xs" style="color: var(--text-secondary);">{{ open ? '▲' : '▼' }}</span>
            </div>

            <div v-show="open">
                <!-- 分类标签 -->
                <div class="flex flex-wrap gap-1 mb-2 border-b pb-2" style="border-color: var(--border-color);">
                    <button v-for="tab in tabs" :key="tab.id"
                            class="px-2 py-1 text-xs rounded transition-colors"
                            :style="activeTab === tab.id
                                ? { background: 'var(--accent-primary)', color: 'white' }
                                : { background: 'var(--bg-tertiary)', color: 'var(--text-secondary)' }"
                            @click.stop="activeTab = tab.id">{{ tab.label }}</button>
                </div>

                <!-- 符号按钮网格 -->
                <div class="grid grid-cols-6 sm:grid-cols-8 md:grid-cols-10 gap-1">
                    <button v-for="sym in currentSymbols" :key="sym.label"
                            class="sym-btn"
                            :title="sym.tip || ''"
                            @click="insertSymbol(sym)">
                        <span v-if="sym.html" v-html="sym.html"></span>
                        <span v-else>{{ sym.label }}</span>
                    </button>
                </div>

                <!-- 已记住的输入框提示 -->
                <div v-if="lastInput" class="text-xs mt-2 flex items-center gap-2" style="color: var(--text-secondary);">
                    <span>输入目标：{{ lastInput.placeholder || lastInput.tagName }}</span>
                    <button class="underline" @click="clearLastInput">清除</button>
                </div>
            </div>
        </div>
    `,
    data() {
        return {
            open: true,
            activeTab: 'greek',
            lastInput: null,
        };
    },
    computed: {
        tabs() {
            return [
                { id: 'greek', label: '希腊字母' },
                { id: 'func', label: '常用函数' },
                { id: 'calc', label: '微积分' },
                { id: 'op', label: '运算符' },
                { id: 'bracket', label: '括号' },
                { id: 'misc', label: '其他' },
            ];
        },
        currentSymbols() {
            const map = {
                greek: [
                    { label: 'α', insert: 'alpha', tip: 'alpha' },
                    { label: 'β', insert: 'beta', tip: 'beta' },
                    { label: 'γ', insert: 'gamma', tip: 'gamma' },
                    { label: 'θ', insert: 'theta', tip: 'theta' },
                    { label: 'π', insert: 'pi', tip: 'pi' },
                    { label: 'σ', insert: 'sigma', tip: 'sigma' },
                    { label: 'ω', insert: 'omega', tip: 'omega' },
                    { label: '∞', insert: 'oo', tip: '无穷大' },
                    { label: 'ε', insert: 'epsilon', tip: 'epsilon' },
                    { label: 'Δ', insert: 'Delta', tip: 'Delta' },
                ],
                func: [
                    { label: 'sin', insert: 'sin()', html: 'sin(<i>x</i>)' },
                    { label: 'cos', insert: 'cos()', html: 'cos(<i>x</i>)' },
                    { label: 'tan', insert: 'tan()', html: 'tan(<i>x</i>)' },
                    { label: 'cot', insert: 'cot()' },
                    { label: 'sec', insert: 'sec()' },
                    { label: 'csc', insert: 'csc()' },
                    { label: 'exp', insert: 'exp()', html: 'e<sup>x</sup>' },
                    { label: 'ln', insert: 'log()', html: 'ln(<i>x</i>)' },
                    { label: 'log₂', insert: 'log(,2)', html: 'log<sub>2</sub>' },
                    { label: '√', insert: 'sqrt()', html: '√' },
                    { label: '|x|', insert: 'Abs()' },
                    { label: 'arcsin', insert: 'asin()' },
                    { label: 'arccos', insert: 'acos()' },
                    { label: 'arctan', insert: 'atan()' },
                ],
                calc: [
                    { label: 'lim', insert: 'limit()', tip: '极限' },
                    { label: 'd/dx', insert: 'Derivative(, x)', html: '<i>d/dx</i>', tip: '求导' },
                    { label: '∂/∂x', insert: 'Derivative(, x)', html: '∂/∂<i>x</i>', tip: '偏导' },
                    { label: '∫', insert: 'Integral(, x)', tip: '积分' },
                    { label: '∫ₐᵇ', insert: 'Integral(, (x, a, b))', tip: '定积分' },
                    { label: 'Σ', insert: 'Sum(, (n,1,oo))', tip: '求和' },
                    { label: 'Π', insert: 'Product(, (n,1,oo))', tip: '求积' },
                    { label: 'O()', insert: 'O()', tip: '大O记号' },
                    { label: '∞', insert: 'oo', tip: '无穷' },
                    { label: '∂', insert: 'Derivative(, x)' },
                ],
                op: [
                    { label: '+', insert: '+' },
                    { label: '−', insert: '-' },
                    { label: '×', insert: '*' },
                    { label: '÷', insert: '/' },
                    { label: '=', insert: '=' },
                    { label: '≠', insert: '!=' },
                    { label: '<', insert: '<' },
                    { label: '>', insert: '>' },
                    { label: '≤', insert: '<=' },
                    { label: '≥', insert: '>=' },
                    { label: '±', insert: '+-' },
                    { label: '^', insert: '**', html: '<i>x<sup>n</sup></i>' },
                    { label: '!', insert: 'factorial()', tip: '阶乘' },
                    { label: '%', insert: '%' },
                ],
                bracket: [
                    { label: '(', insert: '(' },
                    { label: ')', insert: ')' },
                    { label: '[', insert: '[' },
                    { label: ']', insert: ']' },
                    { label: '{', insert: '{' },
                    { label: '}', insert: '}' },
                    { label: '|x|', insert: 'Abs()' },
                    { label: '⌊x⌋', insert: 'floor()', tip: '向下取整' },
                    { label: '⌈x⌉', insert: 'ceiling()', tip: '向上取整' },
                ],
                misc: [
                    { label: 'e', insert: 'E', tip: '自然常数 e' },
                    { label: 'π', insert: 'pi', tip: '圆周率 π' },
                    { label: 'i', insert: 'I', tip: '虚数单位' },
                    { label: '∞', insert: 'oo', tip: '无穷大' },
                    { label: '°', insert: 'deg', tip: '度数' },
                    { label: '⋅', insert: '*' },
                    { label: '¹', insert: '**1' },
                    { label: '²', insert: '**2', html: '<i>x</i><sup>2</sup>' },
                    { label: '³', insert: '**3', html: '<i>x</i><sup>3</sup>' },
                    { label: '⁻¹', insert: '**(-1)', html: '<i>x</i><sup>-1</sup>' },
                ],
            };
            return map[this.activeTab] || [];
        }
    },
    mounted() {
        // 追踪页面上最后一个获得焦点的输入框
        this._focusHandler = (e) => {
            const tag = e.target.tagName;
            if (tag === 'INPUT' || tag === 'TEXTAREA') {
                this.lastInput = e.target;
            }
        };
        document.addEventListener('focusin', this._focusHandler);
    },
    beforeUnmount() {
        document.removeEventListener('focusin', this._focusHandler);
    },
    methods: {
        insertSymbol(sym) {
            const el = this.lastInput;
            if (!el) {
                // 尝试找当前页面的第一个输入框
                const firstInput = document.querySelector('input:not([type=checkbox]), textarea');
                if (firstInput) {
                    this.lastInput = firstInput;
                } else {
                    AppStore.showToast('请先点击输入框，再选择符号', 'warning', 2000);
                    return;
                }
            }

            const text = sym.insert || sym.label;
            const start = el.selectionStart;
            const end = el.selectionEnd;
            const val = el.value;

            // 在光标位置插入
            el.value = val.substring(0, start) + text + val.substring(end);

            // 将光标移到插入文本后
            const newPos = start + text.length;
            el.setSelectionRange(newPos, newPos);

            // 触发 input 事件，让 v-model 同步
            el.dispatchEvent(new Event('input', { bubbles: true }));

            // 重新聚焦
            el.focus();
        },
        clearLastInput() {
            this.lastInput = null;
        }
    }
};

// CSS 注入
const style = document.createElement('style');
style.textContent = `
    .sym-btn {
        padding: 6px 4px;
        border-radius: 6px;
        font-size: 14px;
        cursor: pointer;
        transition: all 0.15s;
        border: 1px solid var(--border-color);
        background: var(--bg-primary);
        color: var(--text-primary);
        text-align: center;
        min-width: 2.2rem;
    }
    .sym-btn:hover {
        background: var(--accent-light);
        color: white;
        border-color: var(--accent-light);
        transform: scale(1.05);
    }
    .sym-btn:active {
        transform: scale(0.95);
    }
    .math-keyboard.collapsed {
        padding: 0.6rem 1rem;
    }
`;
document.head.appendChild(style);
