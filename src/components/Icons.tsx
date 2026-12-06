// Egyszerű, egységes vonalas ikonok (emoji helyett)
const base = { width: 22, height: 22, viewBox: '0 0 24 24', fill: 'none', stroke: 'currentColor', strokeWidth: 1.8, strokeLinecap: 'round' as const, strokeLinejoin: 'round' as const, 'aria-hidden': true };

export const IconMap = () => <svg {...base}><path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2Z" /><path d="M9 4v14M15 6v14" /></svg>;
export const IconScroll = () => <svg {...base}><path d="M7 4h11a2 2 0 0 1 2 2v1H9" /><path d="M7 4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8" /><path d="M9 10h7M9 14h7M9 18h4" /></svg>;
export const IconBook = () => <svg {...base}><path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2Z" /><path d="M4 19V5M8 7h7M8 11h5" /></svg>;
export const IconLamp = () => <svg {...base}><circle cx="12" cy="12" r="9" /><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6" /><path d="M12 17.2v.1" /></svg>;
export const IconGear = () => <svg {...base}><circle cx="12" cy="12" r="3" /><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1" /></svg>;
export const IconSearch = () => <svg {...base} width={20} height={20}><circle cx="11" cy="11" r="6" /><path d="m20 20-4.5-4.5" /></svg>;
export const IconCheck = () => <svg {...base} width={20} height={20} strokeWidth={2.6}><path d="m5 12 4.5 4.5L19 7" /></svg>;
export const IconLock = () => <svg {...base} width={18} height={18}><rect x="5" y="11" width="14" height="9" rx="2" /><path d="M8 11V8a4 4 0 0 1 8 0v3" /></svg>;
export const IconArrow = () => <svg {...base} width={18} height={18}><path d="M19 12H5M11 6l-6 6 6 6" /></svg>;
export const IconGate = () => <svg {...base} width={20} height={20}><circle cx="12" cy="12" r="8" /><circle cx="12" cy="12" r="4" /><path d="M12 2v2M12 20v2M2 12h2M20 12h2" /></svg>;

export const Meander = ({ className = '' }: { className?: string }) => <div className={`meander ${className}`} aria-hidden="true" />;
