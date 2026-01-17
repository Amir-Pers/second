    def location(self, item):
        return reverse('blog:single', kwargs={'pid':item.id})