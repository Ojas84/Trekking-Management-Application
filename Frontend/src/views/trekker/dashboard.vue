<script setup>

import { ref, onMounted } from "vue"
import api from "../../services/api"

import TrekkerNavbar from "../../components/trekkernavbar.vue"

const availableTreks = ref(0)
const myBookings = ref(0)
const upcomingTreks = ref(0)
const completedTreks = ref(0)

const recentBookings = ref([])
const upcomingTrekList = ref([])

// Load dashboard data
async function loadDashboard() {

    try {

        const response = await api.get("/trekker/dashboard")

        availableTreks.value = response.data.available_treks
        myBookings.value = response.data.my_bookings
        upcomingTreks.value = response.data.upcoming_treks
        completedTreks.value = response.data.completed_treks
        recentBookings.value = response.data.recent_bookings
        upcomingTrekList.value = response.data.upcoming
    }
    catch (error) {

        console.log(error)
    }
}

onMounted(() => {
    loadDashboard()
})
</script>

<template>

    <TrekkerNavbar />

    <div class="container py-5" style="margin-top: 60px;">

        <h1 class="text-center text-white mb-5">
            Trekker Dashboard
        </h1>

        <!-- Statistics -->

        <div class="row">

            <div class="col-md-3 mb-4">
                <div class="card bg-dark text-white border-secondary shadow-lg">
                    <div class="card-body text-center">
                        <h5>Available Treks</h5>
                        <h2>{{ availableTreks }}</h2>
                    </div>
                </div>
            </div>

            <div class="col-md-3 mb-4">
                <div class="card bg-dark text-white border-secondary shadow-lg">
                    <div class="card-body text-center">
                        <h5>My Bookings</h5>
                        <h2>{{ myBookings }}</h2>
                    </div>
                </div>
            </div>

            <div class="col-md-3 mb-4">

                <div class="card bg-dark text-white border-secondary shadow-lg">
                    <div class="card-body text-center">

                        <h5>Upcoming Treks</h5>
                        <h2>{{ upcomingTreks }}</h2>
                    </div>
                </div>
            </div>

            <div class="col-md-3 mb-4">
                <div class="card bg-dark text-white border-secondary shadow-lg">
                    <div class="card-body text-center">

                        <h5>Completed Treks</h5>
                        <h2>{{ completedTreks }}</h2>
                    </div>
                </div>
            </div>
        </div>


        <!-- Quick Actions -->

        <div class="row justify-content-center mt-5">
            <div class="col-lg-4 col-md-6 mb-4">
                <div class="card bg-dark text-white border-secondary shadow-lg h-100">
                    <div class="card-body text-center">
                        <h4>Browse Treks</h4>
                        <p class="text-secondary">
                            Explore available trekking routes.
                        </p>
                        <RouterLink
                            to="/trekker/treks"
                            class="btn btn-success"
                        >
                            View Treks
                        </RouterLink>
                    </div>
                </div>
            </div>


            <div class="col-lg-4 col-md-6 mb-4">
                <div class="card bg-dark text-white border-secondary shadow-lg h-100">
                    <div class="card-body text-center">
                        <h4>My Bookings</h4>

                        <p class="text-secondary">
                            View your booked trekking trips.
                        </p>

                        <RouterLink
                            to="/trekker/bookings"
                            class="btn btn-primary"
                        >
                            View Bookings
                        </RouterLink>
                    </div>
                </div>
            </div>
        </div>

        <!-- Recent Bookings -->

        <div class="card bg-dark text-white border-secondary shadow-lg mt-4">

            <div class="card-header">
                Recent Bookings
            </div>

            <div class="card-body">
                <table class="table table-dark table-hover">
                    <thead>
                        <tr>

                            <th>Trek</th>
                            <th>Booking Date</th>
                            <th>Status</th>

                        </tr>
                    </thead>
                    <tbody>

                        <tr
                            v-for="booking in recentBookings"
                            :key="booking.booking_id"
                        >
                            <td>{{ booking.trek }}</td>
                            <td>{{ booking.booking_date }}</td>
                            <td>{{ booking.status }}</td>
                        </tr>

                        <tr
                            v-if="recentBookings.length === 0"
                        >
                            <td
                                colspan="3"
                                class="text-center text-secondary"
                            >
                                No bookings found.
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>


        <!-- Upcoming Treks -->

        <div class="card bg-dark text-white border-secondary shadow-lg mt-4">

            <div class="card-header">
                Upcoming Treks
            </div>

            <div class="card-body">
                <table class="table table-dark table-hover">
                    <thead>
                        <tr>
                            <th>Trek</th>
                            <th>Location</th>
                            <th>Start Date</th>
                            <th>Status</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr
                            v-for="trek in upcomingTrekList"
                            :key="trek.name"
                        >
                            <td>{{ trek.name }}</td>
                            <td>{{ trek.location }}</td>
                            <td>{{ trek.start_date }}</td>
                            <td>{{ trek.status }}</td>
                        </tr>

                        <tr
                            v-if="upcomingTrekList.length === 0"
                        >
                            <td
                                colspan="4"
                                class="text-center text-secondary"
                            >
                                No upcoming treks.

                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</template>