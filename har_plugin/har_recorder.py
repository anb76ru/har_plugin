from typing import *
from  pathlib import Path
from har_plugin.impl.impl_to_api_mapping import ImplToApiMapping
from har_plugin.impl.sync_base import SyncContextManager
from har_plugin.impl.browser_context import BrowserContext
import typing
mapping = ImplToApiMapping()


class HARRecorder(SyncContextManager):
    """Класс для формирования и сохранения har-файла"""

    def __init__(self):
        self._impl_obj = BrowserContext()

    def route_from_har(self,
        har: Union[Path, str],
        *,
        url: Optional[Union[Pattern[str], str]] = None,
        not_found: Optional[Literal["abort", "fallback"]] = None,
        update: Optional[bool] = None,
        update_content: Optional[Literal["attach", "embed"]] = None,
        update_mode: Optional[Literal["full", "minimal"]] = None,) -> None:
        """

        :param har: Union[Path, str]
                    Путь к har-файлу

        :param url:  Union[Pattern[str], str, None]
                    Глобальный шаблон, регулярное выражение или предикат, соответствующие URL-адресу запроса.
                    Только запросы с URL-адресом, соответствующим шаблону, будут записываться в HAR.
                    Если не указано иное, все запросы будут записываться в HAR

        :param not_found: Union["abort", "fallback", None]
                    - Если установлено значение 'abort', любой запрос, не найденный в файле HAR, будет прерван.
                    - Если установлено значение 'fallback', будет передан следующему
                    обработчику маршрута в цепочке обработчиков.
                    По умолчанию установлено значение abort.

        :param update: Union[bool, None]
                    Если указано, обновляет данный HAR актуальной сетевой информацией,
                    а не загружает ее из файла. Файл
                    записывается на диск при вызове функции browser_context.close().

        :param update_content: Union["attach", "embed", None]
                    Необязательный параметр для управления содержимым ресурсов.
                    Если указано "прикреплять", ресурсы сохраняются в виде
                    отдельных файлов или записей в ZIP-архиве.
                    Если указано "вставлять", содержимое сохраняется в файле HAR.
        :param update_mode: Union["full", "minimal", None]
                    Если установлено значение `минимальное`, записывается только информация,
                    необходимая для маршрутизации из HAR. При этом не учитываются размеры, время, страница,
                    файлы cookie, данные о безопасности и другие типы информации HAR,
                    которые не используются при воспроизведении с HAR. По умолчанию
                    установлено значение `минимальное`.
        :return: None
        """

        return mapping.from_maybe_impl(
            self._sync(
                self._impl_obj.route_from_har(
                    har=har,
                    url=url,
                    notFound=not_found,
                    update=update,
                    updateContent=update_content,
                    updateMode=update_mode,
                )
            )
        )

    def close(self, *, reason: typing.Optional[str] = None) -> None:
        """BrowserContext.close

        Closes the browser context. All the pages that belong to the browser context will be closed.

        **NOTE** The default browser context cannot be closed.

        Parameters
        ----------
        reason : Union[str, None]
            The reason to be reported to the operations interrupted by the context closure.
        """

        return mapping.from_maybe_impl(self._sync(self._impl_obj.close(reason=reason)))
