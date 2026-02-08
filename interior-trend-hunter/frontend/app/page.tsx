'use client';

import React, { useEffect, useState } from 'react';
import BrandCard from '../components/BrandCard';

interface Brand {
  name: string;
  mentions: number;
  sentiment_score: number;
  growth_rate: number;
  rising_score: number;
  related_keywords: string[];
  sources: string[];
}

export default function Home() {
  const [brands, setBrands] = useState<Brand[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('/api/brands')
      .then((res) => res.json())
      .then((data) => {
        if (data.brands) {
          setBrands(data.brands);
        }
        setLoading(false);
      })
      .catch((err) => {
        console.error(err);
        setLoading(false);
      });
  }, []);

  return (
    <main className="min-h-screen bg-gradient-to-br from-gray-900 via-gray-800 to-black text-white p-8">
      <header className="mb-12 text-center">
        <h1 className="text-5xl font-extrabold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-emerald-400 mb-4 animate-pulse">
          RISING INTERIOR BRANDS
        </h1>
        <p className="text-gray-400 text-lg">
          Daily AI-curated list of emerging interior design brands.
        </p>
      </header>

      {loading ? (
        <div className="flex justify-center items-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 max-w-7xl mx-auto">
          {brands.length === 0 ? (
            <div className="col-span-full text-center text-gray-500">
              No data available yet. Please run the collector script.
            </div>
          ) : (
            brands.slice(0, 5).map((brand, index) => (
              <BrandCard key={brand.name} brand={brand} rank={index + 1} />
            ))
          )}
        </div>
      )}

      <div className="mt-16 text-center text-xs text-gray-600">
        <p>Data updated daily at 08:00 AM</p>
      </div>
    </main>
  );
}
