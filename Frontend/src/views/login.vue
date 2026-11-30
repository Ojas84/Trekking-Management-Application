<script setup>

import { ref } from "vue"
import { useRouter } from "vue-router"

import api from "../services/api"

const router = useRouter()

const email = ref("")
const password = ref("")

//handles user login
async function loginUser() {

    try {

        const response = await api.post("/auth/login", {
            email: email.value,
            password: password.value
        })

        const token = response.data.access_token
        const role = response.data.user.role

        // Save login details
        localStorage.setItem("token", token)
        localStorage.setItem("role", role)

        alert("Login Successful")

        // redirect user according to role
        if (role === "admin") {

            router.push("/admin")

        } else if (role === "staff") {

            router.push("/staff")

        } else {

            router.push("/trekker")

        }

    }
    catch (error) {

        // Show backend error if available
        if (error.response) {

            alert(error.response.data.message)

        }
        else {

            alert("Unable to connect to server.")

        }

    }

}

</script>

<template>

    <Navbar />

    <div class="container py-5">
        <div class="row justify-content-center">
            <div class="col-md-5">
                <div class="card bg-dark text-white border border-secondary shadow-lg p-4">

                    <h1 class="text-center mb-4">
                        Login
                    </h1>

                    <form @submit.prevent="loginUser">

                        <div class="mb-3">

                            <label class="form-label">
                                Email
                                <sup class="text-danger">*</sup>
                            </label>

                            <input
                                type="email"
                                class="form-control"
                                placeholder="Enter your email"
                                v-model="email"
                            >

                        </div>

                        <div class="mb-4">

                            <label class="form-label">
                                Password
                                <sup class="text-danger">*</sup>
                            </label>

                            <input
                                type="password"
                                class="form-control"
                                placeholder="Enter your password"
                                v-model="password"
                            >
                        </div>

                        <button
                            type="submit"
                            class="btn btn-success w-100">

                            Login

                        </button>
                    </form>

                    <div class="text-center mt-4">

                        <RouterLink to="/register">

                            Don't have an account? Register

                        </RouterLink>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>