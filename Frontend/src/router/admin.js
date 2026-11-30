import Dashboard from "../views/admin/dashboard.vue"
import Treks from "../views/admin/treks.vue"
import Staff from "../views/admin/staff.vue"
import Users from "../views/admin/users.vue"
import Bookings from "../views/admin/bookings.vue"



const adminRoutes = [

    {
        path: "/admin",
        component: Dashboard
    },

    {
        path: "/admin/treks",
        component: Treks
    },

    {
        path: "/admin/staff",
        component: Staff
    },

    {
        path: "/admin/users",
        component: Users
    },

    {
        path: "/admin/bookings",
        component: Bookings
    },
    


]


export default adminRoutes