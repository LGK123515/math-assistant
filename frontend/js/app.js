// 高等数学辅助学习平台 - Vue 3 应用初始化
// 全局组件注册、store初始化、应用挂载

const { createApp } = Vue;

// 根组件定义
const App = {
    name: 'App',
    template: `
        <div :class="['min-h-screen flex flex-col', AppStore.theme === 'dark' ? 'dark' : '']"
             :style="{ backgroundColor: 'var(--bg-secondary)' }">
            <navbar></navbar>
            <main class="flex-1 max-w-7xl mx-auto w-full px-4 py-6">
                <router-view :key="$route.fullPath"></router-view>
            </main>
            <footer-bar></footer-bar>
            <toast-container></toast-container>
            <modal-dialog></modal-dialog>
        </div>
    `,
    setup() {
        // 应用启动时加载设置
        AppStore.loadSettings();
        return { AppStore };
    }
};

// 创建 Vue 应用
const app = createApp(App);

// 注册全局属性（让所有组件模板都能访问 AppStore）
app.config.globalProperties.AppStore = AppStore;

// 注册全局组件
app.component('navbar', NavBar);
app.component('footer-bar', FooterBar);
app.component('loading-spinner', LoadingSpinner);
app.component('toast-container', ToastContainer);
app.component('modal-dialog', ModalDialog);
app.component('formula-input', FormulaInput);
app.component('step-display', StepDisplay);
app.component('plot-viewer', PlotViewer);
app.component('math-keyboard', MathKeyboard);

// 安装路由
app.use(router);

// 挂载应用
app.mount('#app');

// 应用启动完成
console.log('%c高等数学辅助学习平台 v1.0 已启动',
    'color: #1a237e; font-size: 16px; font-weight: bold;');
console.log('%c基于 Vue3 + FastAPI + SymPy 构建',
    'color: #5c6bc0; font-size: 12px;');
