<script setup>

import { ref, computed, onMounted } from "vue"
import api from "../../services/api"
import TrekkerNavbar from "../../components/trekkernavbar.vue"

const bookings = ref([])
const search = ref("")

// Used to disable button while export is running
const exporting = ref(false)

// Load my bookings
async function loadBookings() {
    try {
        const response = await api.get("/trekker/bookings")
        bookings.value = response.data

    } catch (error) {
        console.log(error)
    }
}

// Search bookings
const filteredBookings = computed(() => {
    return bookings.value.filter((booking) => {
        return (
            booking.trek.toLowerCase().includes(search.value.toLowerCase()) ||
            booking.location.toLowerCase().includes(search.value.toLowerCase()) ||
            booking.booking_status.toLowerCase().includes(search.value.toLowerCase()) ||
            booking.trek_status.toLowerCase().includes(search.value.toLowerCase())
        )
    })
})

async function exportCSV() {
    try {
        exporting.value = true

        // Request backend to start CSV generation
        const response = await api.post("/trekker/export")

        const taskId = response.data.task_id

        // Start checking task status
        checkStatus(taskId)

    } catch (error) {
        console.log(error)
        exporting.value = false
    }
}

async function checkStatus(taskId) {

    // Poll backend every 2 seconds
    const interval = setInterval(async () => {
        const response = await api.get(
            `/trekker/export/status/${taskId}`
        )

        if (response.data.status === "SUCCESS") {
            clearInterval(interval)
            exporting.value = false

            const filename = response.data.filename

            // Open download URL once file is ready
            window.open(
                `${api.defaults.baseURL}/trekker/export/download/${filename}`,
                "_blank"
            )
        }

    }, 2000)
}

// Load data on page open
onMounted(() => {

    loadBookings()
})

</script>

<template>

    <TrekkerNavbar />

    <div class="container py-5" style="margin-top: 60px;">
        <h1 class="text-center text-white mb-5">

            My Bookings
        </h1>

        <!-- Export booking history -->
        <div class="d-flex justify-content-end mb-4">
            <button class="btn btn-success" @click="exportCSV" :disabled="exporting">
                {{ exporting ? "Generating..." : "Export CSV" }}
            </button>

        </div>

        <!-- Search -->

        <div class="mb-4">
            <input type="text" class="form-control" placeholder="Search by Trek, Location or Status..."
                v-model="search">
        </div>

        <!-- Bookings Table -->

        <div class="card bg-dark text-white border-secondary shadow-lg">
            <div class="card-body">
                <table class="table table-dark table-hover align-middle">
                    <thead>

                        <tr>

                            <th>Booking ID</th>
                            <th>Trek</th>
                            <th>Location</th>
                            <th>Booking Date</th>
                            <th>Trek Status</th>
                            <th>Booking Status</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-for="booking in filteredBookings" :key="booking.booking_id">

                            <td>
                                {{ booking.booking_id }}
                            </td>

                            <td>
                                {{ booking.trek }}
                            </td>
                            <td>
                                {{ booking.location }}
                            </td>
                            <td>

                                {{ booking.booking_date }}
                            </td>
                            <td>

                                <span class="badge" :class="booking.trek_status === 'Open'
                                    ? 'bg-success'
                                    : booking.trek_status === 'Ongoing'
                                        ? 'bg-warning text-dark'
                                        : booking.trek_status === 'Completed'
                                            ? 'bg-secondary'
                                            : 'bg-danger'">

                                    {{ booking.trek_status }}
                                </span>

                            </td>

                            <td>

                                <span class="badge" :class="booking.booking_status === 'Booked'
                                    ? 'bg-primary'
                                    : booking.booking_status === 'Completed'
                                        ? 'bg-success'
                                        : 'bg-danger'">

                                    {{ booking.booking_status }}
                                </span>
                            </td>

                        </tr>

                        <tr v-if="filteredBookings.length === 0">

                            <td colspan="6" class="text-center text-secondary">

                                No bookings found.

                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</template>