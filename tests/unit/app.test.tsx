import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import App from '../../src/App';

describe('felület', () => {
  it('eligazítással indul, majd az indítógomb a Tourinform-irodába visz', async () => {
    render(<App />);
    expect(screen.getByRole('heading', { name: 'TEMPUS' })).toBeTruthy();
    expect(screen.getByRole('heading', { name: 'Anna' })).toBeTruthy();
    await userEvent.click(screen.getByRole('button', { name: /^A hamis kalauz/ }));
    expect(screen.getByRole('heading', { name: 'A székesfehérvári Tourinform-iroda' })).toBeTruthy();
    expect(screen.getByRole('navigation', { name: 'A helyszín elemei' })).toBeTruthy();
  });

  it('a szereplő meghallgatása után a bizonyíték a tárba kerül', async () => {
    render(<App />);
    await userEvent.click(screen.getByRole('button', { name: /^A hamis kalauz/ }));
    await userEvent.click(screen.getAllByRole('button', { name: 'Szabó Réka, a kalauz fotósa' })[0]);
    expect(screen.getByText(/feliratokat valaki összekeverte/)).toBeTruthy();
    await userEvent.click(screen.getByRole('button', { name: /Bizonyítéktár/ }));
    expect(screen.getByRole('dialog', { name: /Bizonyítéktár \(1\/10\)/ })).toBeTruthy();
    expect(screen.getByRole('heading', { name: 'A kalauz fotóarchívuma' })).toBeTruthy();
  });

  it('a „Következő lépés” a megnyílt feladványhoz vezet; a képfelismerésben fotók jelennek meg', async () => {
    render(<App />);
    await userEvent.click(screen.getByRole('button', { name: /^A hamis kalauz/ }));
    await userEvent.click(screen.getAllByRole('button', { name: /^Szabó Réka/ })[0]);
    expect(screen.getByTestId('next-K2')).toBeTruthy();
    await userEvent.click(screen.getByTestId('next-K2'));
    expect(screen.getByRole('heading', { name: /Melyik fotó, melyik helyszín/ })).toBeTruthy();
    expect(screen.getAllByRole('img', { name: /^Fénykép: \d\. fotó$/ })).toHaveLength(6);
  });

  it('a tipp a mentor nevével jelenik meg', async () => {
    render(<App />);
    await userEvent.click(screen.getByRole('button', { name: /^A hamis kalauz/ }));
    await userEvent.click(screen.getAllByRole('button', { name: /^Szabó Réka/ })[0]);
    await userEvent.click(screen.getByTestId('next-K2'));
    await userEvent.click(screen.getByRole('button', { name: /Segítség kérése/ }));
    expect(screen.getByText(/Anna 1\. tippje:/)).toBeTruthy();
  });
});
