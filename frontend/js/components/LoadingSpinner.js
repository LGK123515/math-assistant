// 加载动画组件 - 深蓝脉冲旋转圆环

const LoadingSpinner = {
    name: 'LoadingSpinner',
    props: {
        message: { type: String, default: '计算中...' },
        size: { type: String, default: 'md' }
    },
    template: `
        <div class="flex flex-col items-center justify-center py-8 fade-in">
            <div class="spinner rounded-full border-4 border-gray-200"
                 :class="sizeClass"
                 style="border-top-color: var(--accent-primary);">
            </div>
            <p class="mt-3 text-sm" style="color: var(--text-secondary);">{{ message }}</p>
        </div>
    `,
    computed: {
        sizeClass() {
            const sizes = { sm: 'w-8 h-8', md: 'w-12 h-12', lg: 'w-16 h-16' };
            return sizes[this.size] || sizes.md;
        }
    }
};
