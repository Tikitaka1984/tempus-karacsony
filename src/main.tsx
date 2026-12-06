import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import App from './App';
import '@fontsource/cinzel/600.css';
import '@fontsource/cinzel/700.css';
import '@fontsource/source-sans-3/400.css';
import '@fontsource/source-sans-3/600.css';
import '@fontsource/source-sans-3/700.css';
import './fonts.css';
import './styles.css';
import { ReadingProvider } from './components/Reading';

createRoot(document.getElementById('root')!).render(<StrictMode><ReadingProvider><App /></ReadingProvider></StrictMode>);
