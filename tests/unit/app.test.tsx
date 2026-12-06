import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import App from '../../src/App';

describe('felület', () => {
  it('eligazítással indul, majd az első kapu a Nagy-Trianon kastélyba visz', async () => {
    render(<App />);
    expect(screen.getByRole('heading', { name: 'TEMPUS' })).toBeTruthy();
    await userEvent.click(screen.getByRole('button', { name: /^Talpra állás/ }));
    expect(screen.getByRole('heading', { name: 'A Nagy-Trianon kastély' })).toBeTruthy();
    expect(screen.getByRole('navigation', { name: 'A helyszín elemei' })).toBeTruthy();
  });

  it('a tanú meghallgatása után a bizonyíték a tárba kerül', async () => {
    render(<App />);
    await userEvent.click(screen.getByRole('button', { name: /^Talpra állás/ }));
    await userEvent.click(screen.getAllByRole('button', { name: 'Fazekas Ödön, a küldöttség titkára' })[0]);
    expect(screen.getByText(/Apponyi Albert gróf vezette/)).toBeTruthy();
    await userEvent.click(screen.getByRole('button', { name: /Bizonyítéktár/ }));
    expect(screen.getByRole('dialog', { name: /Bizonyítéktár \(1\/23\)/ })).toBeTruthy();
    expect(screen.getByRole('heading', { name: 'Jegyzőkönyv a megszállt területekről' })).toBeTruthy();
  });

  it('a „Következő lépés” jelzi a hiányzó nyomot, majd a megnyílt feladványokhoz vezet', async () => {
    render(<App />);
    await userEvent.click(screen.getByRole('button', { name: /^Talpra állás/ }));
    await userEvent.click(screen.getAllByRole('button', { name: /^Claire Dubois/ })[0]);
    expect(screen.getByRole('region', { name: 'Következő lépés' }).textContent).toMatch(/többi elemét/);
    await userEvent.click(screen.getAllByRole('button', { name: /^Táblázat a falon/ })[0]);
    expect(screen.getByTestId('next-T01-1')).toBeTruthy();
    await userEvent.click(screen.getAllByRole('button', { name: /^Szilágyi Gerő/ })[0]);
    expect(screen.getByRole('region', { name: 'Következő lépés' }).textContent).toMatch(/2 feladvány vár rád/);
    await userEvent.click(screen.getByTestId('next-T01-3'));
    expect(screen.getByRole('heading', { name: /Az új határ térképe/ })).toBeTruthy();
  });

  it('a második kapu a világválság idejére, a vásártérre visz', async () => {
    render(<App />);
    await userEvent.click(screen.getByRole('button', { name: /^Jobbratolódás/ }));
    expect(screen.getByRole('heading', { name: 'Vásártér egy alföldi mezővárosban' })).toBeTruthy();
  });
});
