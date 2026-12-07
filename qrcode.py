from typing import Literal

import qrcode

from invokeai.invocation_api import (
    BaseInvocation,
    ColorField,
    ImageOutput,
    InputField,
    InvocationContext,
    UIComponent,
    WithBoard,
    WithMetadata,
    invocation,
)


@invocation(
    "generate_qr_code",
    title="Generate QR Code",
    tags=["qr", "image"],
    category="image",
    version="1.0.0",
)
class GenerateQRCodeInvocation(BaseInvocation, WithMetadata, WithBoard):
    """Encodes data into a QR code image and forwards it to the pipeline."""

    data: str = InputField(
        default="",
        description="The data (e.g. a URL) to encode into the QR code",
        ui_component=UIComponent.Textarea,
    )
    error_correction: Literal["L", "M", "Q", "H"] = InputField(
        default="H",
        description="Error correction level: L (~7%), M (~15%), Q (~25%) or H (~30%) recoverable",
    )
    box_size: int = InputField(default=10, ge=1, le=100, description="Size of each QR module in pixels")
    border: int = InputField(default=4, ge=0, le=100, description="Thickness of the quiet-zone border, in modules")
    fill_color: ColorField = InputField(
        default=ColorField(r=0, g=0, b=0, a=255), description="Color of the QR code modules"
    )
    back_color: ColorField = InputField(
        default=ColorField(r=255, g=255, b=255, a=255), description="Background color of the QR code"
    )

    def invoke(self, context: InvocationContext) -> ImageOutput:
        qr = qrcode.QRCode(
            version=None,
            error_correction=getattr(qrcode.constants, f"ERROR_CORRECT_{self.error_correction}"),
            box_size=self.box_size,
            border=self.border,
        )
        qr.add_data(self.data)
        qr.make(fit=True)

        # python-qrcode returns its own PilImage wrapper; InvokeAI needs a real PIL image,
        # which we get via get_image(). QR output is RGB, so alpha is dropped from the colors.
        image = qr.make_image(
            fill_color=self.fill_color.tuple()[:3],
            back_color=self.back_color.tuple()[:3],
        ).get_image()

        image_dto = context.images.save(image=image)

        return ImageOutput.build(image_dto)
