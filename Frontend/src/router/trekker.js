import Dashboard from "../views/trekker/dashboard.vue"
import Treks from "../views/trekker/treks.vue"
import Bookings from "../views/trekker/bookings.vue"

const trekkerRoutes = [
    {
        path: "/trekker",
        component: Dashboard
    },

    {
        path: "/trekker/treks",
        component: Treks
    },

    {
        path: "/trekker/bookings",
        component: Bookings
    }

]

export default trekkerRoutes