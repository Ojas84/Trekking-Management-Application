<script setup>
import { ref, computed, onMounted } from "vue"
import api from "../../services/api"
import TrekkerNavbar from "../../components/trekkernavbar.vue"

const treks = ref([])

const search = ref("")
const difficulty = ref("")
const location = ref("")
const duration = ref("")

    // Load available treks
    async function loadTreks() {
        try {
    const response = await api.get("/trekker/treks")
    treks.value = response.data
}
catch (error) {
    console.log(error)
}
    }

// Apply search and filters
const filteredTreks = computed(() => {
    return treks.value.filter(trek => {

        const matchSearch =
            trek.name.toLowerCase().includes(search.value.toLowerCase()) ||
            trek.location.toLowerCase().includes(search.value.toLowerCase())

        const matchDifficulty =
            difficulty.value === "" ||
            trek.difficulty === difficulty.value

        const matchLocation =
            location.value === "" ||
            trek.location === location.value

        let matchDuration = true

        if (duration.value === "1-3") {
            matchDuration = trek.duration >= 1 && trek.duration <= 3
        }

        else if (duration.value === "4-6") {
            matchDuration = trek.duration >= 4 && trek.duration <= 6

        }
        else if (duration.value === "7+") {

            matchDuration = trek.duration >= 7

        }

        return (
            matchSearch &&
            matchDifficulty &&
            matchLocation &&
            matchDuration
        )
    })
})

// Book selected trek
async function bookTrek(id) {
    try {
        const response = await api.post(
            "/trekker/bookings",
            {
                trek_id: id
            }
        )

        alert(response.data.message)
        await loadTreks()
    }
    catch (error) {
        if (error.response) {
            alert(error.response.data.message)
        }
        else {
            alert("Unable to connect to server.")
        }
    }
}

onMounted(() => {
    loadTreks()
})

</script>

<template>

    <TrekkerNavbar />

    <div class="container py-5" style="margin-top: 60px;">
        <h1 class="text-center text-white mb-5">
            Browse Treks

        </h1>
        <!-- Search & Filters -->

        <div class="row mb-4">
            <div class="col-md-3 mb-2">

                <input
                    type="text"
                    class="form-control"
                    placeholder="Search Trek..."
                    v-model="search"
                >

            </div>

            <div class="col-md-3 mb-2">
                <select
                    class="form-select"
                    v-model="difficulty"
                >

                    <option value="">
                        All Difficulty
                    </option>

                    <option value="Easy">
                        Easy
                    </option>

                    <option value="Moderate">
                        Moderate
                    </option>

                    <option value="Difficult">

                        Difficult
                    </option>
                </select>
            </div>

            <div class="col-md-3 mb-2">

                <select
                    class="form-select"
                    v-model="location"
                >

                    <option value="">
                        All Locations
                    </option>

                    <option
                        v-for="trek in treks"
                        :key="trek.id"
                        :value="trek.location"
                    >
                        {{ trek.location }}
                    </option>
                </select>
            </div>

            <div class="col-md-3 mb-2">

                <select
                    class="form-select"
                    v-model="duration"
                >

                    <option value="">
                        All Durations
                    </option>

                    <option value="1-3">
                        1 - 3 Days
                    </option>
                    <option value="4-6">
                        4 - 6 Days
                    </option>

                    <option value="7+">
                        7+ Days
                    </option>

                </select>
            </div>
        </div>

        <!-- Trek Table -->

        <div class="card bg-dark text-white border-secondary shadow-lg">
            <div class="card-body">
                <table class="table table-dark table-hover align-middle">
                    <thead>
                        <tr>
                            <th>Trek</th>
                            <th>Location</th>
                            <th>Difficulty</th>
                            <th>Duration</th>
                            <th>Available Slots</th>
                            <th>Status</th>
                            <th>Action</th>
                        </tr>
                    </thead>

                    <tbody>

                        <tr
                            v-for="trek in filteredTreks"
                            :key="trek.id"
                        >

                            <td>{{ trek.name }}</td>
                            <td>{{ trek.location }}</td>
                            <td>{{ trek.difficulty }}</td>
                            <td>{{ trek.duration }} Days</td>
                            <td>{{ trek.available_slots }}</td>
                            <td>
                                <span class="badge bg-success">
                                    {{ trek.status }}
                                </span>
                            </td>

                            <td>

                                <button
                                    class="btn btn-success btn-sm"
                                    @click="bookTrek(trek.id)"
                                >
                                    Book
                                </button>

                            </td>

                        </tr>
                        <tr
                            v-if="filteredTreks.length === 0"
                        >
                            <td
                                colspan="7"
                                class="text-center text-secondary"
                            >
                                No treks found.
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</template>