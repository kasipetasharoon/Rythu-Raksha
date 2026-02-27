export const Session = {
    setUser: (data) => localStorage.setItem('farmer_session', JSON.stringify(data)),
    getUser: () => JSON.parse(localStorage.getItem('farmer_session')),
    logout: () => { localStorage.removeItem('farmer_session'); window.location.href='index.html'; }
};