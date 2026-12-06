import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import App from '../../src/App';
import { ReadingProvider } from '../../src/components/Reading';
import { DEFAULT_PREFS, applyPrefs, loadPrefs, savePrefs } from '../../src/reading';

describe('olvasássegítő (diszlexia)', () => {
  it('alapállapot, mentés, visszatöltés; hibás értékek kijavítva', () => {
    expect(loadPrefs()).toEqual(DEFAULT_PREFS);
    savePrefs({ ...DEFAULT_PREFS, font: 'opendyslexic', size: 3, bg: 'krem', ruler: true });
    expect(loadPrefs()).toMatchObject({ font: 'opendyslexic', size: 3, bg: 'krem', ruler: true });
    localStorage.setItem('tempus.olvasas', JSON.stringify({ font: 'comic', size: 9, bg: 'piros' }));
    expect(loadPrefs()).toEqual(DEFAULT_PREFS);
    localStorage.setItem('tempus.olvasas', '{nem json');
    expect(loadPrefs()).toEqual(DEFAULT_PREFS);
  });
  it('a beállítások a <html> data-attribútumain érvényesülnek', () => {
    applyPrefs({ ...DEFAULT_PREFS, font: 'lexend', size: 2, spacing: true, bg: 'kek' });
    const d = document.documentElement.dataset;
    expect([d.font, d.size, d.spacing, d.bg]).toEqual(['lexend', '2', 'on', 'kek']);
  });
  it('az eligazításról megnyitható, és a betűtípus, méret, háttér, sorvezető azonnal érvényes', async () => {
    render(<ReadingProvider><App /></ReadingProvider>);
    await userEvent.click(screen.getByRole('button', { name: /Olvasássegítő \(diszlexia\)/ }));
    expect(screen.getByRole('dialog', { name: 'Olvasássegítő' })).toBeTruthy();
    await userEvent.click(screen.getByRole('radio', { name: /OpenDyslexic/ }));
    await userEvent.click(screen.getByRole('button', { name: /Legnagyobb/ }));
    await userEvent.click(screen.getByRole('radio', { name: /Krém/ }));
    await userEvent.click(screen.getByRole('checkbox', { name: /Sorvezető/ }));
    await userEvent.click(screen.getByRole('checkbox', { name: /Tágabb/ }));
    const d = document.documentElement.dataset;
    expect([d.font, d.size, d.bg, d.spacing]).toEqual(['opendyslexic', '3', 'krem', 'on']);
    expect(screen.getByTestId('ruler')).toBeTruthy();
    expect(JSON.parse(localStorage.getItem('tempus.olvasas')!)).toMatchObject({ font: 'opendyslexic', size: 3, bg: 'krem', ruler: true, spacing: true });
    await userEvent.click(screen.getByRole('button', { name: 'Alapbeállítások visszaállítása' }));
    expect(document.documentElement.dataset.font).toBe('alap');
    expect(screen.queryByTestId('ruler')).toBeNull();
  });
});
