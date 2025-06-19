import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  /* config options here */
    output: "standalone",
    images: {
      localPatterns: [
      {
        pathname: '/assets/images/**',
        search: '',
      },
    ],
    },
    logging: false,
};

export default nextConfig;
