/** Diákváltozat (`vite build --mode diak`): nincs tanári nézet, a tartalom lepecsételt (lásd secure.ts). */
export const STUDENT = import.meta.env.MODE === 'diak';
