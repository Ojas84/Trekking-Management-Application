<script setup>
import { RouterLink, useRouter } from "vue-router"

const router = useRouter()

function logout() {
    localStorage.clear()
    router.push("/login")
}
</script>

<template>
<nav class="navbar navbar-dark bg-dark fixed-top shadow">
    <div class="container-fluid">
        <RouterLink
            to="/trekker"
            class="navbar-brand fw-bold"
        >
            Trekking Management
        </RouterLink>

        <button
            class="navbar-toggler"
            type="button"
            data-bs-toggle="offcanvas"
            data-bs-target="#offcanvasNavbar"
        >
            <span class="navbar-toggler-icon"></span>
        </button>

        <div
            class="offcanvas offcanvas-end text-bg-dark"
            tabindex="-1"
            id="offcanvasNavbar"
        >
            <div class="offcanvas-header">
                <h5 class="offcanvas-title">
                    Welcome Trekker
                </h5>

                <button
                    type="button"
                    class="btn-close btn-close-white"
                    data-bs-dismiss="offcanvas"
                >
                </button>
            </div>

            <div class="offcanvas-body">
                <ul class="navbar-nav flex-grow-1">
                    <li class="nav-item">
                        <RouterLink
                            class="nav-link"
                            to="/trekker"
                        
                        >
                            Dashboard
                        </RouterLink>
                    </li>

                    <li class="nav-item">
                        <RouterLink
                            class="nav-link"
                            to="/trekker/treks"
                            
                        >
                            Browse Treks
                        </RouterLink>
                    </li>

                    <li class="nav-item">
                        <RouterLink
                            class="nav-link"
                            to="/trekker/bookings"
                            
                        >
                            My Bookings
                        </RouterLink>
                    </li>
                </ul>

                <div class="mt-4">
                    <button
                        class="btn btn-outline-danger w-100"
                        @click="logout"
                    >
                        Logout
                    </button>
                </div>
            </div>
        </div>
    </div>
</nav>
</template>