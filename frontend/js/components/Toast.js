// Toast 消息提示组件

const ToastContainer = {
    name: 'ToastContainer',
    template: `
        <div class="toast-container">
            <div v-for="toast in AppStore.toasts" :key="toast.id"
                 class="flex items-center gap-2 px-4 py-3 rounded-lg shadow-lg fade-in cursor-pointer"
                 :class="toastClass(toast.type)"
                 @click="AppStore.removeToast(toast.id)"
                 style="min-width: 280px; max-width: 420px;">
                <span v-html="toastIcon(toast.type)"></span>
                <span class="text-sm flex-1">{{ toast.message }}</span>
                <button class="text-lg opacity-50 hover:opacity-100" @click.stop="AppStore.removeToast(toast.id)">&times;</button>
            </div>
        </div>
    `,
    methods: {
        toastClass(type) {
            const map = {
                success: 'bg-green-600 text-white',
                error: 'bg-red-600 text-white',
                warning: 'bg-yellow-500 text-white',
                info: 'bg-blue-600 text-white'
            };
            return map[type] || map.info;
        },
        toastIcon(type) {
            const icons = {
                success: '✓',
                error: '✗',
                warning: '⚠',
                info: 'ℹ'
            };
            return icons[type] || icons.info;
        }
    }
};
