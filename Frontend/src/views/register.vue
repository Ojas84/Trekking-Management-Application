<script setup>

import { ref } from "vue"
import { useRouter } from "vue-router"


import api from "../services/api"

const router = useRouter()

const name = ref("")
const email = ref("")
const password = ref("")

// Handles new user registration
async function registerUser() {

    try {

        const response = await api.post("/auth/register", {
            name: name.value,
            email: email.value,
            password: password.value
        })

        alert(response.data.message)

        // After successful registration, redirect to login
        router.push("/login")

    }

    catch (error) {

        // Show backend error if request reaches server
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
                        Register
                    </h1>

                    <form @submit.prevent="registerUser">

                        <div class="mb-4">
                            <label class="form-label">
                                Name <sup class="text-danger">*</sup>
                            </label>

                            <input
                                type="text"
                                class="form-control"
                                placeholder="Enter your name"
                                v-model="name"
                            >
                        </div>

                        <div class="mb-4">
                            <label class="form-label">
                                Email <sup class="text-danger">*</sup>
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
                                Password <sup class="text-danger">*</sup>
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

                            Register
                        </button>

                    </form>

                    <div class="text-center mt-4">
                        <RouterLink to="/login">

                            Already have an account? Login

                        </RouterLink>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>