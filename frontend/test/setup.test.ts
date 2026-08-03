import { describe, it, expect } from 'vitest';

describe('Test setup', () => {
  it('vitest is configured correctly', () => {
    expect(true).toBe(true);
  });

  it('jsdom environment is available', () => {
    expect(document).toBeDefined();
    expect(window).toBeDefined();
  });

  it('IntersectionObserver mock is available', () => {
    const observer = new IntersectionObserver(() => {});
    expect(observer).toBeDefined();
    expect(observer.observe).toBeDefined();
    expect(observer.disconnect).toBeDefined();
  });

  it('matchMedia mock is available', () => {
    const mql = window.matchMedia('(prefers-reduced-motion: reduce)');
    expect(mql).toBeDefined();
    expect(mql.matches).toBe(false);
  });

  it('ResizeObserver mock is available', () => {
    const observer = new ResizeObserver(() => {});
    expect(observer).toBeDefined();
    expect(observer.observe).toBeDefined();
    expect(observer.disconnect).toBeDefined();
  });
});
