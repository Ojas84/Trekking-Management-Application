<script setup>
import { RouterLink, useRouter } from "vue-router"
import { ref, onMounted } from "vue"
import { Modal } from "bootstrap"
import api from "../../services/api"
import AdminNavbar from "../../components/adminnavbar.vue"

const router = useRouter()

// Form fields for creating staff
const name= ref("")
const email = ref("")
const password= ref("")
const confirmPassword = ref("")

// Dashboard stats and table data
const dashboard= ref({
    total_treks: 0,
    total_staff: 0,
    total_users: 0,
    total_bookings: 0,
    recent_activity: [],
    trek_availability: []
})

function logout() {
    localStorage.clear()
    router.push("/login")
}

// Open create staff modal
function openStaffModal() {
    name.value = ""
    email.value = ""
    password.value = ""
    confirmPassword.value = ""

    const modal= new Modal(
        document.getElementById("staffModal")
    )

    modal.show()
}

// Load dashboard details
async function loadDashboard() {

    try {
        const response= await api.get("/admin/dashboard")
        dashboard.value = response.data
    }catch (error){
        console.log(error)

    }
}

// Create a new staff member
async function createStaff() {

    if (

        !name.value ||
        !email.value ||
        !password.value ||
        !confirmPassword.value) {
        alert("Please fill all fields.")
        return}

    if (password.value !== confirmPassword.value) 
    {
        alert("Passwords do not match.")
        return
    }

    try {
        const response = await api.post("/admin/staff", {
            name: name.value,
            email: email.value,
            password: password.value})

        alert(response.data.message)

        // Clear form after succesfull creation
        name.value = ""
        email.value = ""
        password.value = ""
        confirmPassword.value = ""

        await loadDashboard()

    } catch (error) {


        console.log(error)
        console.log(error.response)
    }
}



// Load data once page opens
onMounted(() => {
    loadDashboard()
})
</script>

<template>
    <AdminNavbar />
    <div class="container py-5" style="margin-top: 60px;">
        <h1 class="text-center text-white mb-5">
            Admin Dashboard
        </h1>

        <!-- Dashboard stat cards -->
        <div class="row">
            <div class="col-md-3 mb-4">
                <div class="card bg-dark text-white border-secondary shadow-lg">
                    <div class="card-body text-center">

                        <h5>Total Treks</h5>
                        <h2>{{ dashboard.total_treks }}</h2>

                    </div>
                </div>
            </div>

            <div class="col-md-3 mb-4">
                <div class="card bg-dark text-white border-secondary shadow-lg">
                    <div class="card-body text-center">

                        <h5>Total Staff</h5>
                        <h2>{{ dashboard.total_staff }}</h2>

                    </div>
                </div>
            </div>

            <div class="col-md-3 mb-4">
                <div class="card bg-dark text-white border-secondary shadow-lg">
                    <div class="card-body text-center">
                        <h5>Total Users</h5>
                        <h2>{{ dashboard.total_users }}</h2>
                    </div>
                </div>
            </div>

            <div class="col-md-3 mb-4">
                <div class="card bg-dark text-white border-secondary shadow-lg">
                    <div class="card-body text-center">

                        <h5>Total Bookings</h5>
                        <h2>{{ dashboard.total_bookings }}</h2>

                    </div>
                </div>
            </div>
        </div>

        <!-- Quick actions -->

        <div class="row justify-content-center mt-5">
            <div class="col-lg-4 col-md-6 mb-4">
                <div class="card bg-dark text-white border-secondary shadow-lg h-100">
                    <div class="card-body text-center">

                        <h4>Create New Trek</h4>
                        <p class="text-secondary">
                            Add a new trekking route to the system.
                        </p>

                        <RouterLink
                            to="/admin/treks"
                            class="btn btn-success"
                        >
                            Create Trek
                        </RouterLink>
                    </div>
                </div>
            </div>

            <div class="col-lg-4 col-md-6 mb-4">
                <div class="card bg-dark text-white border-secondary shadow-lg h-100">
                    <div class="card-body text-center">

                        <h4>Create Staff</h4>
                        <p class="text-secondary">
                            Register a new staff member.
                        </p>

                        <button
                            class="btn btn-warning"
                            @click="openStaffModal"
                        >
                            Create Staff
                        </button>
                    </div>
                </div>
            </div>

            <div class="col-lg-4 col-md-6 mb-4">
                <div class="card bg-dark text-white border-secondary shadow-lg h-100">
                    <div class="card-body text-center">
                        <h4>Manage Users</h4>
                        <p class="text-secondary">
                            View and manage registered users.
                        </p>

                        <RouterLink
                            to="/admin/users"
                            class="btn btn-primary"
                        >
                            View Users
                        </RouterLink>
                    </div>
                </div>
            </div>

            <!-- Staff creation modal -->

            <div class="modal fade" id="staffModal" tabindex="-1">
                <div class="modal-dialog">
                    <div class="modal-content bg-dark text-white">
                        <div class="modal-header">

                            <h4 class="modal-title">
                                Create Staff
                            </h4>

                            <button
                                type="button"
                                class="btn-close btn-close-white"
                                data-bs-dismiss="modal"
                            ></button>

                        </div>

                        <div class="modal-body">
                            <div class="mb-3">
                                <label class="form-label">Name</label>
                                <input
                                    type="text"
                                    class="form-control"
                                    v-model="name"
                                >
                            </div>
                            <div class="mb-3">
                                <label class="form-label">Email</label>
                                <input
                                    type="email"
                                    class="form-control"
                                    v-model="email"
                                >
                            </div>

                            <div class="mb-3">
                                <label class="form-label">Password</label>
                                <input
                                    type="password"
                                    class="form-control"
                                    v-model="password"
                                >
                            </div>
                            <div class="mb-3">
                                <label class="form-label">
                                    Confirm Password
                                </label>

                                <input
                                    type="password"
                                    class="form-control"
                                    v-model="confirmPassword"
                                >
                            </div>
                        </div>

                        <div class="modal-footer">
                            <button
                                class="btn btn-success"
                                @click="createStaff"
                            >
                                Create Staff
                            </button>

                            <button
                                class="btn btn-secondary"
                                data-bs-dismiss="modal"
                            >
                                Cancel
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Recent booking activites -->

        <div class="card bg-dark text-white border-secondary shadow-lg mt-4">
            <div class="card-header">
                Recent Activity
            </div>

            <div class="card-body">
                <table class="table table-dark table-hover mb-0">
                    <thead>
                        <tr>
                            <th>User</th>
                            <th>Trek</th>
                            <th>Status</th>
                            <th>Date</th>
                        </tr>

                    </thead>
                    <tbody>

                        <tr
                            v-for="activity in dashboard.recent_activity"
                            :key="activity.user + activity.date"
                        >
                            <td>{{ activity.user }}</td>
                            <td>{{ activity.trek }}</td>
                            <td>{{ activity.status }}</td>
                            <td>{{ activity.date }}</td>
                        </tr>

                        <tr v-if="dashboard.recent_activity.length === 0">
                            <td
                                colspan="4"
                                class="text-center text-secondary"
                            >
                                No recent activity available.
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>

        <!-- Trek slot details -->
        <div class="card bg-dark text-white border-secondary shadow-lg mt-4">
            <div class="card-header">
                Trek Availability
            </div>

            <div class="card-body">
                <table class="table table-dark table-hover mb-0">
                    <thead>
                        <tr>
                            <th>Trek</th>
                            <th>Total Slots</th>
                            <th>Available Slots</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr
                            v-for="trek in dashboard.trek_availability"
                            :key="trek.name"
                        >
                            <td>{{ trek.name }}</td>
                            <td>{{ trek.total_slots }}</td>
                            <td>{{ trek.available_slots }}</td>
                        </tr>

                        <tr v-if="dashboard.trek_availability.length === 0">
                            <td
                                colspan="3"
                                class="text-center text-secondary"
                            >
                                No treks available.

                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</template>