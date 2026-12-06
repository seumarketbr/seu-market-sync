import { createFileRoute } from "@tanstack/react-router";
import { LegalPage } from "@/components/LegalPage";
import { EMAIL } from "@/lib/constants";

export const Route = createFileRoute("/termos-de-uso")({
  head: () => ({
    meta: [
      { title: "Termos de Uso | Seu Market Br" },
      {
        name: "description",
        content: "Termos para utilização do site e dos conteúdos do Seu Market Br.",
      },
    ],
  }),
  component: TermsOfUsePage,
});

function TermsOfUsePage() {
  return (
    <LegalPage
      title="Termos de Uso"
      description="Regras para acessar e utilizar o site e os conteúdos do Seu Market Br."
    >
      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">1. Sobre este site</h2>
        <p className="mt-3">
          Este site apresenta informações institucionais e conteúdos sobre o Seu Market Br e
          minimercados autônomos em condomínios. A navegação pelo site, o envio de uma mensagem ou a
          leitura de um artigo não constituem, por si só, uma contratação. A implantação de serviços
          depende de avaliação e de um acordo formal entre as partes.
        </p>
      </section>

      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">2. Uso permitido</h2>
        <p className="mt-3">
          Você pode consultar e compartilhar links para as páginas públicas deste site. Não é
          permitido utilizar o site para fins ilícitos, tentar comprometer sua segurança ou
          disponibilidade, nem copiar, republicar ou explorar comercialmente seus materiais sem
          autorização dos respectivos titulares.
        </p>
      </section>

      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">
          3. Conteúdo e propriedade intelectual
        </h2>
        <p className="mt-3">
          Marcas, identidade visual, textos e demais materiais pertencem ao Seu Market Br ou aos
          seus respectivos titulares e são protegidos pelas leis aplicáveis. Fotografias e materiais
          de terceiros permanecem sujeitos às licenças e aos direitos de seus autores. Informações
          do site podem ser atualizadas ou corrigidas sem aviso prévio.
        </p>
      </section>

      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">
          4. Informações e serviços
        </h2>
        <p className="mt-3">
          Os conteúdos são fornecidos para informação geral e não substituem uma proposta, contrato
          ou orientação profissional específica. Embora busquemos manter as informações atualizadas,
          não garantimos que todas as páginas estejam sempre completas, disponíveis ou livres de
          erros. Condições de atendimento e implantação são confirmadas diretamente com a equipe.
        </p>
      </section>

      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">
          5. Serviços e links de terceiros
        </h2>
        <p className="mt-3">
          O site pode direcionar você a serviços externos, como WhatsApp, redes sociais ou
          provedores de publicidade. Esses serviços têm termos, práticas de privacidade e controles
          próprios. O Seu Market Br não controla páginas externas; consulte as políticas dos
          respectivos provedores antes de utilizá-las.
        </p>
      </section>

      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">
          6. Responsabilidade e alterações
        </h2>
        <p className="mt-3">
          O site é oferecido conforme sua disponibilidade. Nada nestes termos exclui direitos que a
          legislação aplicável assegure ao consumidor. Podemos alterar estes termos para refletir
          mudanças no site ou na legislação; a versão vigente será publicada nesta página.
        </p>
      </section>

      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">7. Contato</h2>
        <p className="mt-3">
          Dúvidas sobre estes termos podem ser enviadas para{" "}
          <a className="text-primary-dark underline" href={`mailto:${EMAIL}`}>
            {EMAIL}
          </a>
          .
        </p>
      </section>
    </LegalPage>
  );
}
