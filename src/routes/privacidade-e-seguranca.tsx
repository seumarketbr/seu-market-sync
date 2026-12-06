import { createFileRoute } from "@tanstack/react-router";
import { LegalPage } from "@/components/LegalPage";
import { EMAIL, WHATSAPP_DISPLAY, WHATSAPP_URL } from "@/lib/constants";

export const Route = createFileRoute("/privacidade-e-seguranca")({
  head: () => ({
    meta: [
      { title: "Privacidade e Segurança | Seu Market Br" },
      {
        name: "description",
        content: "Informações de segurança para navegar e entrar em contato com o Seu Market Br.",
      },
    ],
  }),
  component: PrivacyAndSecurityPage,
});

function PrivacyAndSecurityPage() {
  return (
    <LegalPage
      title="Privacidade e Segurança"
      description="Cuidados para proteger suas informações ao navegar no site e falar com a equipe."
    >
      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">Navegação segura</h2>
        <p className="mt-3">
          Acesse o site pelo endereço oficial{" "}
          <a className="text-primary-dark underline" href="https://www.seumarketbr.com.br/">
            seumarketbr.com.br
          </a>
          . Antes de enviar informações, confira o endereço e a conexão segura do navegador. Links
          para WhatsApp e redes sociais levam a serviços externos, sujeitos às próprias medidas e
          políticas de segurança.
        </p>
      </section>

      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">
          Como proteger seus dados
        </h2>
        <p className="mt-3">
          Compartilhe somente as informações necessárias para sua solicitação. Não envie senhas,
          códigos de segurança de cartão ou códigos de autenticação por e-mail ou mensagem.
          Desconfie de pedidos urgentes de pagamento ou de dados que não tenham relação com o
          atendimento solicitado.
        </p>
      </section>

      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">Mensagens suspeitas</h2>
        <p className="mt-3">
          Se receber uma mensagem suspeita em nome do Seu Market Br, não abra links nem compartilhe
          códigos. Confirme o contato pelos canais oficiais:{" "}
          <a
            className="text-primary-dark underline"
            href={WHATSAPP_URL}
            target="_blank"
            rel="noopener noreferrer"
          >
            WhatsApp {WHATSAPP_DISPLAY}
          </a>{" "}
          ou{" "}
          <a className="text-primary-dark underline" href={`mailto:${EMAIL}`}>
            {EMAIL}
          </a>
          .
        </p>
      </section>

      <section>
        <h2 className="font-display text-2xl font-bold text-primary-dark">Dúvidas e incidentes</h2>
        <p className="mt-3">
          Use o e-mail{" "}
          <a className="text-primary-dark underline" href={`mailto:${EMAIL}`}>
            {EMAIL}
          </a>{" "}
          para relatar suspeitas de uso indevido de informações ou pedir orientações de privacidade.
          Consulte também nossa{" "}
          <a className="text-primary-dark underline" href="/politica-de-privacidade">
            Política de Privacidade
          </a>{" "}
          e os{" "}
          <a className="text-primary-dark underline" href="/termos-de-uso">
            Termos de Uso
          </a>
          .
        </p>
      </section>
    </LegalPage>
  );
}
