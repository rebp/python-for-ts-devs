# Exercise 11.3-3: Design a reviews API (answer)

1. A `ReviewViewSet(ModelViewSet)` registered on a `DefaultRouter` at
   `reviews` gives:
   - `GET /reviews/` list (with `?product=<id>` to filter, paginated)
   - `POST /reviews/` create
   - `GET /reviews/<id>/` retrieve
   - `PUT` / `PATCH /reviews/<id>/` update
   - `DELETE /reviews/<id>/` destroy

   `get_queryset()` adds `select_related("author", "product")` and reads
   `?product=` from `request.query_params`. `perform_create` saves
   `author=self.request.user`.
2. ```python
   class ReviewSerializer(serializers.ModelSerializer):
       author = serializers.ReadOnlyField(source="author.username")

       class Meta:
           model = Review
           fields = ["id", "product", "author", "rating", "text", "created_at"]
           read_only_fields = ["id", "created_at"]

       def validate_rating(self, value: int) -> int:
           if not 1 <= value <= 5:
               raise serializers.ValidationError("Rating must be 1 to 5.")
           return value

       def validate(self, attrs):
           user = self.context["request"].user
           product = attrs.get("product")
           taken = Review.objects.filter(author=user, product=product)
           if self.instance is not None:
               taken = taken.exclude(pk=self.instance.pk)
           if product is not None and taken.exists():
               raise serializers.ValidationError("You already reviewed this product.")
           return attrs
   ```

   Back it with a `UniqueConstraint(fields=["author", "product"])` on the
   model, so two requests at once can't both get through.
3. ```python
   class IsAuthorOrStaff(permissions.BasePermission):
       def has_object_permission(self, request, view, obj):
           if request.method in permissions.SAFE_METHODS:
               return True
           if request.method == "DELETE" and request.user.is_staff:
               return True
           return obj.author == request.user

   permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsAuthorOrStaff]
   ```
4. - Missing rating: 400, the serializer's required-field error
     `{"rating": ["This field is required."]}`.
   - Rating 9: 400, raised by `validate_rating`.
   - Anonymous POST: 401 when the authentication class sends a
     `WWW-Authenticate` header (token, basic), 403 with session auth.
     `IsAuthenticatedOrReadOnly` refuses before any validation runs.
   - Editing someone else's review: 403, `has_object_permission` returns
     False (DRF raises `PermissionDenied`).
   - Unknown id: 404, `get_object()` raises `Http404` / `NotFound` before
     any object permission runs.
   - Second review: 400 from `validate`. Without that check the database
     constraint would raise `IntegrityError` and the client would get a 500.
5. `__all__` sends and accepts every model field, including ones added
   later: an internal `is_flagged` column or `author` would become writable
   or visible without anyone noticing. Listing fields keeps the API
   contract explicit, like a TypeScript DTO.
