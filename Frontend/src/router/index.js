import { createRouter, createWebHistory } from "vue-router"

import Home from "../views/home.vue"
import Login from "../views/login.vue"
import Register from "../views/register.vue"

import adminRoutes from "./admin"
import staffRoutes from "./staff"
import trekkerRoutes from "./trekker"

const routes = [

    {
        path: "/",
        component: Home
    },

    {
        path: "/login",
        component: Login
    },

    {
        path: "/register",
        component: Register
    },

    // Admin routes
    ...adminRoutes,

    ...staffRoutes,

    ...trekkerRoutes

]

const router = createRouter({

    history: createWebHistory(),
    routes,

    scrollBehavior() {
        return {
            top: 0
        }
    }
})


// Protect dashboard routes
router.beforeEach((to, from, next) => {

    const token = localStorage.getItem("token")
    const role = localStorage.getItem("role")

    // Public pages
    if (
        to.path === "/" ||
        to.path === "/login" ||
        to.path === "/register"
    ) {
        next()
        return
    }

    // User must login first
    if (!token) {
        next("/login")
        return
    }

    // Protect all admin pages
    if (to.path.startsWith("/admin") && role !== "admin"){
        next("/login")
        return
    }

    
    if (to.path.startsWith("/staff") && role !== "staff"){
        next("/login")
        return
    }

    if (to.path.startsWith("/trekker") && role !== "trekker"){
        next("/login")
        return
    }

    next()
})
export default router