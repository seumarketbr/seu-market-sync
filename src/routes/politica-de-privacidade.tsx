import { createFileRoute } from "@tanstack/react-router";
import { LegalPage } from "@/components/LegalPage";
import { EMAIL } from "@/lib/constants";

export const Route = createFileRoute("/politica-de-privacidade")({
  head: () => ({
    meta: [
      { title: "Política de Privacidade | Seu Market Br" },
      {
        name: "description",
        content: "Saiba como o site Seu Market Br trata informações, cookies e dados pessoais.",
      },
    ],
  }),
  component: PrivacyPolicyPage,
});

function PrivacyPolicyPage() {
  return (
    <LegalPage
      title="Política de Privacidade"
      description="Como informações pessoais e dados de navegação podem ser tratados quando você utiliza este site ou entra em contato com o Seu Market Br."
    >
      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">
          1. Responsável e contato
        </h2>
        <p className="mt-3">
          Esta política se aplica ao site do Seu Market Br. Para dúvidas ou solicitações sobre
          privacidade e dados pessoais, escreva para{" "}
          <a className="text-primary-dark underline" href={`mailto:${EMAIL}`}>
            {EMAIL}
          </a>
          .
        </p>
      </section>

      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">
          2. Informações tratadas
        </h2>
        <p className="mt-3">
          O site não exige cadastro nem possui formulário próprio de solicitação. Se você nos
          contatar por e-mail ou WhatsApp, poderemos tratar os dados que decidir enviar, como nome,
          telefone, endereço de e-mail e o conteúdo da mensagem, para responder ao seu pedido.
        </p>
        <p className="mt-3">
          Para entregar e proteger o site, a infraestrutura de hospedagem pode processar informações
          técnicas da conexão, como endereço IP, tipo de navegador, horário da solicitação e páginas
          acessadas. O provedor aplica seus próprios termos e políticas a esse tratamento.
        </p>
      </section>

      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">
          3. Finalidades e compartilhamento
        </h2>
        <p className="mt-3">
          As informações recebidas por contato são utilizadas para responder solicitações e prestar
          atendimento. Dados técnicos podem ser usados para entregar, manter e proteger o site. O
          acesso é limitado ao necessário para essas finalidades e informações podem ser
          compartilhadas com provedores que operam os canais escolhidos por você, com a
          infraestrutura do site ou quando exigido por lei.
        </p>
        <p className="mt-3">
          Ao abrir WhatsApp, e-mail ou uma rede social, você passa a interagir também com o
          respectivo provedor, sujeito às políticas dele. Não vendemos dados pessoais. Provedores
          podem processar informações fora do Brasil conforme seus próprios serviços e regras
          aplicáveis.
        </p>
      </section>

      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">
          4. Cookies de publicidade do Google
        </h2>
        <p className="mt-3">
          O Google usa cookies para ajudar a veicular os anúncios em sites de parceiros, ou seja,
          aqueles que exibem anúncios do Google ou que participam das redes de anúncios certificadas
          pelo Google. Quando o usuário acessa o site de um parceiro, um cookie é adicionado ao
          navegador dele.
        </p>
        <p className="mt-3">
          Terceiros, incluindo o Google, podem usar cookies para veicular anúncios com base em
          visitas anteriores do usuário a este site ou a outros sites. Com cookies de publicidade, o
          Google e seus parceiros podem personalizar anúncios considerando essas visitas.
        </p>
        <p className="mt-3">
          No código atual do site não há integração configurada com Google Ads, AdSense ou outra
          rede de publicidade. Se anúncios forem habilitados, esses cookies poderão ser usados
          conforme a configuração do serviço e as escolhas de consentimento aplicáveis.
        </p>
        <p className="mt-3">
          Você pode desativar a publicidade personalizada nas{" "}
          <a
            className="text-primary-dark underline"
            href="https://www.google.com/settings/ads"
            target="_blank"
            rel="noopener noreferrer"
          >
            Configurações de anúncios do Google
          </a>
          . Também pode consultar{" "}
          <a
            className="text-primary-dark underline"
            href="https://www.aboutads.info/choices/"
            target="_blank"
            rel="noopener noreferrer"
          >
            aboutads.info
          </a>{" "}
          para desativar cookies de publicidade personalizada de alguns terceiros.
        </p>
        <p className="mt-3">
          Se a veiculação de anúncios de terceiros for habilitada, esta página deverá identificar os
          fornecedores e redes utilizados, incluir os links correspondentes e informar os controles
          de desativação oferecidos por cada um. Até o momento, nenhum outro fornecedor de
          publicidade está configurado no código do site.
        </p>
        <p className="mt-3">
          Para mais informações sobre publicidade e consentimento, consulte a{" "}
          <a
            className="text-primary-dark underline"
            href="https://www.networkadvertising.org/"
            target="_blank"
            rel="noopener noreferrer"
          >
            Network Advertising Initiative
          </a>{" "}
          e{" "}
          <a
            className="text-primary-dark underline"
            href="https://cookiechoices.org/"
            target="_blank"
            rel="noopener noreferrer"
          >
            cookiechoices.org
          </a>
          .
        </p>
      </section>

      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">
          5. Armazenamento e segurança
        </h2>
        <p className="mt-3">
          Mantemos informações pessoais pelo tempo necessário para responder ao contato, cumprir
          obrigações legais e proteger nossos direitos. Adotamos cuidados razoáveis para evitar
          acesso ou uso indevido, mas nenhum meio de transmissão ou armazenamento pode ser
          considerado totalmente seguro.
        </p>
      </section>

      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">6. Seus direitos</h2>
        <p className="mt-3">
          Nos termos da legislação aplicável, incluindo a LGPD, você pode solicitar confirmação de
          tratamento, acesso, correção, anonimização, bloqueio ou eliminação de dados, informações
          sobre compartilhamento e, quando aplicável, revogar consentimento. Envie seu pedido para{" "}
          <a className="text-primary-dark underline" href={`mailto:${EMAIL}`}>
            {EMAIL}
          </a>
          . Poderemos pedir informações para confirmar sua identidade e responder dentro dos prazos
          legais.
        </p>
      </section>

      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">
          7. Atualizações desta política
        </h2>
        <p className="mt-3">
          Podemos atualizar esta política quando os serviços, as tecnologias utilizadas ou as
          exigências legais mudarem. A data no início da página indica a versão mais recente.
        </p>
      </section>
    </LegalPage>
  );
}
