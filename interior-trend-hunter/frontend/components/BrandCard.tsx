import React from 'react';

interface Brand {
  name: string;
  mentions: number;
  sentiment_score: number;
  growth_rate: number;
  rising_score: number;
  related_keywords: string[];
  sources: string[];
}

interface BrandCardProps {
  brand: Brand;
  rank: number;
}

const BrandCard: React.FC<BrandCardProps> = ({ brand, rank }) => {
  return (
    <div className="bg-white/10 backdrop-blur-md border border-white/20 rounded-xl p-6 shadow-lg hover:shadow-xl transition-all duration-300 transform hover:-translate-y-1">
      <div className="flex justify-between items-start mb-4">
        <div>
          <span className="text-sm font-bold text-blue-400 mb-1 block">RISING TOP {rank}</span>
          <h3 className="text-2xl font-bold text-white">{brand.name}</h3>
        </div>
        <div className="bg-gradient-to-br from-purple-500 to-pink-500 text-white w-12 h-12 rounded-full flex items-center justify-center font-bold text-lg shadow-inner">
          {Math.round(brand.rising_score)}
        </div>
      </div>
      
      <div className="grid grid-cols-3 gap-4 mb-4 text-center">
        <div className="bg-black/20 rounded-lg p-2">
          <p className="text-xs text-gray-400">Mention Growth</p>
          <p className="text-lg font-semibold text-green-400">+{Math.round(brand.growth_rate * 100)}%</p>
        </div>
        <div className="bg-black/20 rounded-lg p-2">
          <p className="text-xs text-gray-400">Mentions</p>
          <p className="text-lg font-semibold text-white">{brand.mentions}</p>
        </div>
        <div className="bg-black/20 rounded-lg p-2">
          <p className="text-xs text-gray-400">Sentiment</p>
          <p className="text-lg font-semibold text-yellow-400">{brand.sentiment_score > 0 ? 'Positive' : 'Neutral'}</p>
        </div>
      </div>
      
      <div className="flex flex-wrap gap-2 mt-2">
        {brand.sources.map((source) => (
          <span key={source} className="text-xs px-2 py-1 bg-white/5 rounded-full text-gray-300 border border-white/10">
            {source}
          </span>
        ))}
      </div>
    </div>
  );
};

export default BrandCard;
