<script setup>

import { ref, computed, onMounted } from "vue"
import { Modal } from "bootstrap"
import api from "../../services/api"
import AdminNavbar from "../../components/adminnavbar.vue"


// Form Fields
const name = ref("")
const email = ref("")
const password = ref("")
const role = ref("trekker")

// Table Data
const users = ref([])

// Search
const search = ref("")

// Edit Mode
const isEditing = ref(false)
const selectedUserId = ref(null)

// Load all users
async function loadUsers() {
    try {
        const response= await api.get("/admin/users")
        users.value = response.data

    } catch (error) {
        console.log(error)
    }
}

// Search users
const filteredUsers = computed(() => {
    return users.value.filter(user =>
        user.name.toLowerCase().includes(search.value.toLowerCase()) ||
        user.email.toLowerCase().includes(search.value.toLowerCase()) ||
        user.role.toLowerCase().includes(search.value.toLowerCase())
    )
})

// Open add user modal
function openAddModal() {
    clearForm()

    const modal= new Modal(document.getElementById("userModal"))
    modal.show()
}

// Load selected user in modal
function editUser(user) {
    clearForm()

    isEditing.value= true
    selectedUserId.value = user.user_id

    name.value = user.name
    email.value= user.email
    password.value = ""
    role.value = user.role

    const modal = new Modal(document.getElementById("userModal"))
    modal.show()
}

// Add or update user
async function saveUser() {
    if (
        !name.value ||
        !email.value ||
        (!isEditing.value && !password.value)
    ) {
        alert("Please fill all required fields.")
        return
    }

    try {
        if (isEditing.value) {
            await api.put(`/admin/users/${selectedUserId.value}`, {
                name: name.value,
                email: email.value,
                password: password.value,
                role: role.value
            })

            alert("User updated successfully.")

        } else {
            await api.post("/admin/users", {
                name: name.value,
                email: email.value,
                password: password.value,
                role: role.value
            })

            alert("User created successfully.")
        }

        await loadUsers()
        clearForm()
        document.querySelector("#userModal .btn-close").click()

    } catch (error) {
        if (error.response) {
            alert(error.response.data.message)
        } else {
            alert("Unable to connect to server.")
        }
    }
}

// Deactivate user
async function deleteUser(id) {
    if (!confirm("Deactivate this user?")) return

    try {
        await api.delete(`/admin/users/${id}`)

        alert("User deactivated successfully.")

        // Refresh table
        await loadUsers()

    } catch (error) {
        console.log(error)
    }
}

// Reset form values
function clearForm() {
    name.value = ""
    email.value = ""
    password.value = ""
    role.value= "trekker"

    isEditing.value = false
    selectedUserId.value = null
}

// Load users when page opens
onMounted(() => {

    loadUsers()

})

</script>

<template>
<AdminNavbar />
    <div class="container py-5" style="margin-top: 60px;">

        <h1 class="text-center text-white mb-5">
            Manage Users
        </h1>

        <!-- Search & Add -->

        <div class="d-flex justify-content-between align-items-center mb-4">

            <input type="text" class="form-control w-50" placeholder="Search Users..." v-model="search">
            <button class="btn btn-success" @click="openAddModal">

                + Add User

            </button>
        </div>


        <!-- Users Table -->

        <div class="card bg-dark text-white border-secondary shadow-lg">
            <div class="card-body">
                <table class="table table-dark table-hover align-middle">
                    <thead>
                        <tr>

                            <th>User ID</th>
                            <th>Name</th>
                            <th>Email</th>
                            <th>Role</th>
                            <th>Status</th>
                            <th>Actions</th>
                        </tr>

                    </thead>

                    <tbody>

                        <tr v-for="user in filteredUsers" :key="user.user_id">

                            <td>
                                {{ user.user_id }}
                            </td>

                            <td>
                                {{ user.name }}
                            </td>

                            <td>
                                {{ user.email }}
                            </td>

                            <td>

                                <span class="badge" :class="{

                                    'bg-danger': user.role == 'admin',
                                    'bg-warning text-dark': user.role == 'staff',
                                    'bg-primary': user.role == 'trekker'

                                }">

                                    {{ user.role }}
                                </span>

                            </td>

                            <td>

                                <span class="badge" :class="user.is_active ? 'bg-success' : 'bg-secondary'">
                                    {{ user.is_active ? "Active" : "Inactive" }}
                                </span>

                            </td>

                            <td>

                                <button class="btn btn-warning btn-sm me-2" @click="editUser(user)">
                                    Edit
                                </button>

                                <button class="btn btn-danger btn-sm" @click="deleteUser(user.user_id)">

                                    Deactivate

                                </button>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>


        <!-- Add / Edit Modal -->

        <div class="modal fade" id="userModal" tabindex="-1">
            <div class="modal-dialog">
                <div class="modal-content bg-dark text-white">
                    <div class="modal-header">
                        <h4>
                            {{ isEditing ? "Edit User" : "Add User" }}
                        </h4>

                        <button class="btn-close btn-close-white" data-bs-dismiss="modal">

                        </button>

                    </div>

                    <div class="modal-body">

                        <div class="mb-3">

                            <label class="form-label">
                                Name
                            </label>

                            <input type="text" class="form-control" v-model="name">

                        </div>

                        <div class="mb-3">

                            <label class="form-label">
                                Email
                            </label>

                            <input type="email" class="form-control" v-model="email">
                        </div>
                        <div class="mb-3">

                            <label class="form-label">
                                Password
                            </label>
                            <input type="password" class="form-control" v-model="password" :placeholder="isEditing

                                ? 'Leave blank to keep existing password'
                                : ''
                                ">
                        </div>

                        <div class="mb-3">

                            <label class="form-label">
                                Role
                            </label>

                            <select class="form-select" v-model="role">

                                <option value="admin">
                                    Admin
                                </option>

                                <option value="staff">
                                    Staff
                                </option>

                                <option value="trekker">
                                    Trekker
                                </option>

                            </select>

                        </div>

                    </div>

                    <div class="modal-footer">

                        <button class="btn btn-success" @click="saveUser">
                            {{ isEditing ? "Update" : "Create" }}
                        </button>

                        <button class="btn btn-secondary" data-bs-dismiss="modal">
                            Cancel
                        </button>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>