// 底部组件

const FooterBar = {
    name: 'FooterBar',
    template: `
        <footer class="mt-12 py-6 border-t" style="background: var(--bg-primary); border-color: var(--border-color);">
            <div class="max-w-7xl mx-auto px-4 text-center text-sm" style="color: var(--text-secondary);">
                <p>高等数学辅助学习平台 v1.0 &mdash; 基于 SymPy + FastAPI + Vue3 构建</p>
                <p class="mt-1 opacity-70">
                    本工具仅供学习参考，计算结果请以教材为准 &middot;
                    <a href="/api/docs" target="_blank" style="color: var(--accent-primary);">API文档</a>
                </p>
            </div>
        </footer>
    `
};
