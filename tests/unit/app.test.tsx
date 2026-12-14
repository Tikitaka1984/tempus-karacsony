import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import App from '../../src/App';

const start = async () => { render(<App />); await userEvent.click(screen.getByRole('button', { name: /^Az összekevert kiállítás/ })); };

describe('felület', () => {
  it('eligazítással indul, majd az indítógomb a kiállítóterembe visz', async () => {
    render(<App />);
    expect(screen.getByRole('heading', { name: 'TEMPUS' })).toBeTruthy();
    expect(screen.getByRole('heading', { name: 'Éva' })).toBeTruthy();
    await userEvent.click(screen.getByRole('button', { name: /^Az összekevert kiállítás/ }));
    expect(screen.getByRole('heading', { name: 'Kiállítóterem – „A karácsony története”' })).toBeTruthy();
  });

  it('a szereplő meghallgatása után a bizonyíték a tárba kerül', async () => {
    await start();
    await userEvent.click(screen.getAllByRole('button', { name: 'Fekete Márton, restaurátor' })[0]);
    expect(screen.getByText(/leszedte a feliratokat/)).toBeTruthy();
    await userEvent.click(screen.getByRole('button', { name: /Bizonyítéktár/ }));
    expect(screen.getByRole('dialog', { name: /Bizonyítéktár \(1\/19\)/ })).toBeTruthy();
    expect(screen.getByRole('heading', { name: 'Márton leltára' })).toBeTruthy();
  });

  it('a „Következő lépés” a megnyílt feladványhoz vezet; a képfelismerésben képek jelennek meg', async () => {
    await start();
    await userEvent.click(screen.getAllByRole('button', { name: /^Fekete Márton/ })[0]);
    await userEvent.click(screen.getByTestId('next-K2'));
    expect(screen.getByRole('heading', { name: /Melyik kép, melyik tárgy/ })).toBeTruthy();
    expect(screen.getAllByRole('img', { name: /^Fénykép: \d\. kép$/ })).toHaveLength(6);
  });

  it('a tipp a mentor nevével jelenik meg', async () => {
    await start();
    await userEvent.click(screen.getAllByRole('button', { name: /^Fekete Márton/ })[0]);
    await userEvent.click(screen.getByTestId('next-K2'));
    await userEvent.click(screen.getByRole('button', { name: /Segítség kérése/ }));
    expect(screen.getByText(/Éva 1\. tippje:/)).toBeTruthy();
  });
});
