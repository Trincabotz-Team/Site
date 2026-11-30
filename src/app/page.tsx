import IntroLoader from "@/components/IntroLoader";
import Hero from "@/components/Hero";
import AboutSection from "@/components/AboutSection";
import ProjectsSection from "@/components/ProjectsSection";
import ActionsEventsSection from "@/components/ActionsEventsSection";
import PartnershipsSection from "@/components/PartnershipsSection";
import TeamSection from "@/components/TeamSection";

export default function Home() {
  return (
    <>
      <IntroLoader />
      <Hero />
      <AboutSection />
      <ProjectsSection />
      <ActionsEventsSection />
      <PartnershipsSection />
      <TeamSection />
    </>
  );
}
