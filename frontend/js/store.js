// 高等数学辅助学习平台 - 全局响应式状态管理
// 使用 Vue.reactive 实现简洁的全局状态

const AppStore = Vue.reactive({
    // 主题设置
    theme: localStorage.getItem('math_theme') || 'light',
    fontSize: localStorage.getItem('math_font_size') || 'medium',
    formulaFontSize: localStorage.getItem('math_formula_font_size') || 'medium',

    // 公式收藏（本地缓存 + 后端同步）
    formulaFavorites: new Set(
        JSON.parse(localStorage.getItem('math_favorites') || '[]')
    ),

    // Toast 消息队列
    toasts: [],

    // Modal 状态
    modal: {
        visible: false,
        title: '',
        content: '',
        onConfirm: null,
        onCancel: null,
    },

    // ===== 主题操作 =====
    toggleTheme() {
        this.theme = this.theme === 'light' ? 'dark' : 'light';
        this.applyTheme();
        this.saveSettings();
    },

    setTheme(theme) {
        this.theme = theme;
        this.applyTheme();
        this.saveSettings();
    },

    applyTheme() {
        document.documentElement.setAttribute('data-theme', this.theme);
        localStorage.setItem('math_theme', this.theme);
    },

    // ===== 字体大小 =====
    setFontSize(size) {
        this.fontSize = size;
        localStorage.setItem('math_font_size', size);
        this.applyFontSize();
    },

    setFormulaFontSize(size) {
        this.formulaFontSize = size;
        localStorage.setItem('math_formula_font_size', size);
        this.applyFontSize();
    },

    applyFontSize() {
        const sizes = { small: '14px', medium: '16px', large: '18px' };
        document.documentElement.style.fontSize = sizes[this.fontSize] || '16px';
    },

    // ===== 设置持久化 =====
    saveSettings() {
        // 异步同步到后端
        Api.updateSettings({
            theme: this.theme,
            font_size: this.fontSize,
            formula_font_size: this.formulaFontSize,
        }).catch(() => {});
    },

    loadSettings() {
        // 从后端加载
        Api.getSettings().then(data => {
            if (data.theme) this.setTheme(data.theme);
            if (data.font_size) this.setFontSize(data.font_size);
            if (data.formula_font_size) this.setFormulaFontSize(data.formula_font_size);
        }).catch(() => {});

        // 同步公式收藏
        Api.getFormulaFavorites().then(data => {
            if (data.favorites) {
                this.formulaFavorites = new Set(data.favorites);
                localStorage.setItem('math_favorites', JSON.stringify([...this.formulaFavorites]));
            }
        }).catch(() => {});
    },

    // ===== 公式收藏操作 =====
    isFavorite(formulaId) {
        return this.formulaFavorites.has(formulaId);
    },

    toggleFavorite(formulaId) {
        if (this.formulaFavorites.has(formulaId)) {
            this.formulaFavorites.delete(formulaId);
            Api.removeFormulaFavorite(formulaId).catch(() => {});
        } else {
            this.formulaFavorites.add(formulaId);
            Api.addFormulaFavorite(formulaId).catch(() => {});
        }
        localStorage.setItem('math_favorites', JSON.stringify([...this.formulaFavorites]));
    },

    // ===== Toast 消息 =====
    showToast(message, type = 'info', duration = 3000) {
        const id = Date.now() + Math.random();
        this.toasts.push({ id, message, type, duration });
        if (duration > 0) {
            setTimeout(() => this.removeToast(id), duration);
        }
    },

    removeToast(id) {
        const idx = this.toasts.findIndex(t => t.id === id);
        if (idx > -1) this.toasts.splice(idx, 1);
    },

    // ===== Modal 弹窗 =====
    showModal(title, content, onConfirm) {
        this.modal.visible = true;
        this.modal.title = title;
        this.modal.content = content;
        this.modal.onConfirm = onConfirm;
    },

    hideModal() {
        this.modal.visible = false;
    },

    confirmModal() {
        if (this.modal.onConfirm) this.modal.onConfirm();
        this.hideModal();
    },

    // ===== 清除所有数据 =====
    clearAllData() {
        localStorage.clear();
        this.formulaFavorites = new Set();
        this.toasts = [];
        this.showToast('所有本地数据已清除', 'success');
    },
});

// 初始化主题
AppStore.applyTheme();
AppStore.applyFontSize();

// 挂载到全局
window.AppStore = AppStore;
