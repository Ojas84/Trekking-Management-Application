<script setup>
import { ref, onMounted } from "vue"
import { RouterLink } from "vue-router"
import api from  "../../services/api"
import StaffNavbar from "../../components/staffnavbar.vue"

// Dashboard data
const dashboard = ref({

    assigned_treks: 0,
    active_treks: 0,
    registered_trekkers: 0,
    completed_treks: 0,
    recent_activity: [],
    assigned_trek_list: []
})

// Load dashboard details
async function loadDashboard() {

    try {
        const response = await api.get("/staff/dashboard")
        dashboard.value = response.data
    }
    catch (error) {
        console.log(error)
    }
}

// Load dashboard on page open
onMounted(() => {
    loadDashboard()
})
</script>

<template>

    <StaffNavbar />
    <div class="container py-5" style="margin-top: 60px;">
        <h1 class="text-center text-white mb-5">

            Staff Dashboard
        </h1>

        <!-- Statistics -->
        <div class="row">
            <div class="col-md-3 mb-4">

                <div class="card bg-dark text-white border-secondary shadow-lg">
                    <div class="card-body text-center">
                        <h5>Assigned Treks</h5>
                        <h2>
                            {{ dashboard.assigned_treks }}

                        </h2>
                    </div>
                </div>
            </div>

            <div class="col-md-3 mb-4">

                <div class="card bg-dark text-white border-secondary shadow-lg">

                    <div class="card-body text-center">

                        <h5>Active Treks</h5>
                        <h2>

                            {{ dashboard.active_treks }}

                        </h2>
                    </div>
                </div>
            </div>

            <div class="col-md-3 mb-4">

                <div class="card bg-dark text-white border-secondary shadow-lg">

                    <div class="card-body text-center">

                        <h5>Registered Trekkers</h5>
                        <h2>
                            {{ dashboard.registered_trekkers }}
                        </h2>
                    </div>
                </div>
            </div>

            <div class="col-md-3 mb-4">

                <div class="card bg-dark text-white border-secondary shadow-lg">

                    <div class="card-body text-center">

                        <h5>Completed Treks</h5>
                        <h2>
                            {{ dashboard.completed_treks }}
                        </h2>
                    </div>
                </div>
            </div>
        </div>


        <!-- Quick Actions -->

        <div class="row justify-content-center mt-5">
            <div class="col-lg-5 col-md-6 mb-4">
                <div class="card bg-dark text-white border-secondary shadow-lg h-100">
                    <div class="card-body text-center">

                        <h4>Manage My Treks</h4>
                        <p class="text-secondary">
                            View and manage your assigned treks.

                        </p>

                        <RouterLink
                            to="/staff/treks"
                            class="btn btn-success"
                        >

                            View Treks
                        </RouterLink>
                    </div>
                </div>

            </div>
        </div>


        <!-- Recent Activity -->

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

                        <tr
                            v-if="dashboard.recent_activity.length === 0"
                        >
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


        <!-- Assigned Treks -->

        <div class="card bg-dark text-white border-secondary shadow-lg mt-4">

            <div class="card-header">

                Assigned Treks

            </div>

            <div class="card-body">

                <table class="table table-dark table-hover mb-0">

                    <thead>

                        <tr>

                            <th>Trek</th>
                            <th>Total Slots</th>
                            <th>Available Slots</th>
                            <th>Status</th>

                        </tr>

                    </thead>

                    <tbody>

                        <tr
                            v-for="trek in dashboard.assigned_trek_list"
                            :key="trek.name"
                        >

                            <td>{{ trek.name }}</td>
                            <td>{{ trek.total_slots }}</td>
                            <td>{{ trek.available_slots }}</td>
                            <td>{{ trek.status }}</td>

                        </tr>

                        <tr
                            v-if="dashboard.assigned_trek_list.length === 0"
                        >

                            <td
                                colspan="4"
                                class="text-center text-secondary"
                            >

                                No assigned treks available.
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</template>