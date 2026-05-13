// 高等数学辅助学习平台 - 工具函数库
// 提供通用功能：防抖、复制、日期格式化、表达式验证、LaTeX 辅助

const Utils = {
    // 防抖函数
    debounce(fn, delay = 300) {
        let timer = null;
        return function (...args) {
            clearTimeout(timer);
            timer = setTimeout(() => fn.apply(this, args), delay);
        };
    },

    // 节流函数
    throttle(fn, delay = 300) {
        let last = 0;
        return function (...args) {
            const now = Date.now();
            if (now - last >= delay) {
                last = now;
                fn.apply(this, args);
            }
        };
    },

    // 复制到剪贴板
    async copyToClipboard(text) {
        try {
            await navigator.clipboard.writeText(text);
            return true;
        } catch (e) {
            // 降级方案
            const ta = document.createElement('textarea');
            ta.value = text;
            ta.style.position = 'fixed';
            ta.style.opacity = '0';
            document.body.appendChild(ta);
            ta.select();
            document.execCommand('copy');
            document.body.removeChild(ta);
            return true;
        }
    },

    // 格式化日期
    formatDate(dateStr) {
        if (!dateStr) return '';
        try {
            const d = new Date(dateStr);
            const pad = (n) => String(n).padStart(2, '0');
            return `${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
        } catch {
            return dateStr;
        }
    },

    // 基础表达式验证
    validateExpression(expr) {
        if (!expr || !expr.trim()) {
            return { valid: false, message: '表达式不能为空' };
        }
        // 检查括号匹配
        let depth = 0;
        for (const ch of expr) {
            if (ch === '(') depth++;
            if (ch === ')') depth--;
            if (depth < 0) return { valid: false, message: '括号不匹配：多余的右括号' };
        }
        if (depth !== 0) return { valid: false, message: '括号不匹配：缺少右括号' };

        // 检查连续运算符
        if (/[+\-*/^]{2,}/.test(expr.replace(/\s+/g, ''))) {
            return { valid: false, message: '存在连续运算符，请检查表达式' };
        }

        return { valid: true, message: '' };
    },

    // KaTeX 渲染（安全包装）
    renderKatex(latex, options = {}) {
        try {
            return katex.renderToString(latex, {
                throwOnError: false,
                displayMode: options.displayMode || false,
                ...options
            });
        } catch (e) {
            return `<span class="text-red-500">公式渲染错误: ${latex}</span>`;
        }
    },

    // 批量渲染页面中的LaTeX
    renderAllKatex(container) {
        if (container) {
            renderMathInElement(container, {
                delimiters: [
                    { left: '$$', right: '$$', display: true },
                    { left: '$', right: '$', display: false },
                    { left: '\\(', right: '\\)', display: false },
                    { left: '\\[', right: '\\]', display: true },
                ],
                throwOnError: false
            });
        }
    },

    // 生成唯一ID
    generateId() {
        return Date.now().toString(36) + Math.random().toString(36).substr(2);
    },

    // 分类名称映射
    categoryLabels: {
        'limit': '极限计算',
        'derivative': '导数与微分',
        'integral': '积分运算',
        'series': '无穷级数',
        'ode': '微分方程',
        'plot': '函数绘图'
    },

    getCategoryLabel(key) {
        return this.categoryLabels[key] || key;
    },

    // 安全的JSON解析
    safeJsonParse(str, fallback = null) {
        try {
            return JSON.parse(str);
        } catch {
            return fallback;
        }
    }
};

// 挂载到全局
window.Utils = Utils;
