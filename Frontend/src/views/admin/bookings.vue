<script setup>

import { ref, computed, onMounted } from "vue"

import api from "../../services/api"
import AdminNavbar from "../../components/adminnavbar.vue"

// Store all bookings
const bookings= ref([])
const search = ref("")

// Might be useful later if edit modal is added
const selectedBookingId = ref(null)
const bookingStatus=  ref("Booked")

// Load bookings from backend
async function loadBookings() {

    try {
        const response= await api.get("/admin/bookings")
        bookings.value = response.data
    } catch (error) {
        console.log(error)

    }

}

// Filter bookings based on search input
const filteredBookings =computed(() => {

    return bookings.value.filter(booking =>

        booking.user.toLowerCase().includes(search.value.toLowerCase()) ||
        booking.trek.toLowerCase().includes(search.value.toLowerCase()) ||
        booking.booking_status.toLowerCase().includes(search.value.toLowerCase())
    )
})

// Update booking status
async function updateBooking(booking) {
    try {

        await  api.put(`/admin/bookings/${booking.booking_id}`,  {
            booking_status: booking.booking_status
        })

        alert("Booking updated successfully.")
        await loadBookings()

    } catch (error) {

        if (error.response) {
            alert(error.response.data.message)

        } else {
            alert("Unable to connect to server.")
        }

    }
}

// Cancel selected booking
async function cancelBooking(id) {

    if (!confirm("Cancel this booking?")) return

    try {

        await api.delete(`/admin/bookings/${id}`)

        alert("Booking cancelled successfully.")

        // Refresh table after update
        await loadBookings()

    } catch (error) {
        console.log(error)
    }

}

// Load data when page opens
onMounted(() => {
    loadBookings()
})
</script>

<template>
    <AdminNavbar />

    <div class="container py-5">
        <h1 class="text-center text-white mb-5">
            Manage Bookings
        </h1>

        <!-- Search booking -->
        <div class="mb-4">

            <input
                type="text"
                class="form-control"
                placeholder="Search by User, Trek or Status..."
                v-model="search">
        </div>

        <!-- Bookings table -->
        <div class="card bg-dark text-white border-secondary shadow-lg">
            <div class="card-body">
                <table class="table table-dark table-hover align-middle">
                    <thead>
                        <tr>
                            <th>Booking ID</th>
                            <th>User</th>
                            <th>Trek</th>
                            <th>Booking Date</th>
                            <th>Status</th>
                            <th>Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr
                            v-for="booking in filteredBookings"
                            :key="booking.booking_id"
                        >
                            <td>{{ booking.booking_id }}</td>
                            <td>{{ booking.user }}</td>
                            <td>{{ booking.trek }}</td>
                            <td>{{ booking.booking_date }}</td>

                            <td>
                                <select
                                    class="form-select"
                                    v-model="booking.booking_status"
                                >
                                    <option value="Booked">Booked</option>
                                    <option value="Completed">Completed</option>
                                    <option value="Cancelled">Cancelled</option>
                                </select>
                            </td>
                            <td>
                                <button
                                    class="btn btn-warning btn-sm me-2"
                                    @click="updateBooking(booking)"
                                >
                                    Save
                                </button>

                                <button
                                    class="btn btn-danger btn-sm"
                                    @click="cancelBooking(booking.booking_id)"
                                >
                                    Cancel
                                </button>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</template>