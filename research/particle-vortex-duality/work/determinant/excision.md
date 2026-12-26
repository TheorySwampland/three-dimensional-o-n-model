# 单荷球的确定常数换算

**研究推导，待复核。** 这里把时长减除和软钉减除同时换到球面减除。只算确定积分。[压缩中性表](compact.md)另给不需计算球内积分的途径。

## 单荷积分

沿用[完整回路](field.md#结论)的 $W_u,c(b)$ 以及[软钉局部迹](pin.md#软钉修正的局部极限)的 $p_\infty(v)$。取 $g_b(y)=b y/(4\pi|y|^3)$，$b\ne0$，$\alpha=\eta(3/2)/(4\pi)$，其中 $\eta$ 为 Dirichlet eta 函数。置
$$
       w(u)=(1+u/2)e^{-u/2},\qquad
       T(v)=\int_0^\infty(1-w(u)) W_u(v)\,\frac{du}u-p_\infty(v).
$$
$T$ 一致有界，因 $1-w(u)=O(u^2)$ 在零点成立、$|W_u|\le C u^{-3/2}$ 且软钉块迹有一致界。对 $R\to\infty$，
$$
 \boxed{\quad
       \int_{|y|<R} T(g_b(y))\,dy
       =\alpha |b|^{3/2}\log R-\kappa_\infty |b|^{3/2}+c(b)
                             +O_b\!\left(\frac{(1+\log R)^k}R\right).
       \quad}                                                       \tag{1}
$$
这里 $\kappa_\infty$ 正是[孤立单极式 (1)](pin.md#结论)中 $s\to\infty$ 的常数，$k$ 固定。误差可在 $|b|$ 的正紧段上取一致。

由[常场密度的远尾 (10)–(11)](pin.md#远区的软钉密度)及反号对称，球内的 $p_\infty$ 积分为 $|b|^{3/2}k_\infty$ 加所给误差。对其余非负项，换元 $y=\sqrt{|b|u}\,z$，空间测度乘 $W_u(g_b(y))$ 化为 $|b|^{3/2} W_1(g_1(z))dz$。故要计算
$$
 \begin{aligned}
   \int_0^X(1-w(u))\frac{du}{u}
    &=\log X+\gamma_{\rm E}-\log2-1
                       +\int_{X/2}^\infty e^{-v}\frac{dv}v+e^{-X/2},\\
          X&=\frac{R^2}{|b||z|^2}.
 \end{aligned}
$$
等号由求导及[指数积分在零点的常数](../lattice/plateau.md#零频原子的传递)得到。后两项对 $W_1(g_1(z))dz$ 的积分至多 $C_b/R$。事实上 $W_1(g_1(z))\le C\min(1,|z|^{-4})$，径向坐标取 $|z|=R r$ 后，用 $r^{-2}$ 乘这两项在零点的快降和无穷处的 $O_b(1+\log r)$ 即可。

最后 $\int W_1(g_1(z))dz=\alpha/2$，见[时长减除换成空间减除](field.md#时长减除换成空间减除)。$\log X$ 给 $\alpha |b|^{3/2}\log R+c(b)$。由[齐次质量和一阶恒等迹](pin.md#齐次质量和一阶恒等迹)，
$$
                  \kappa_\infty
              =\tfrac{\alpha}2(1+\log2-\gamma_{\rm E})+k_\infty ,
$$
因此常数恰给 (1)。

## 换到原格点乘子

以 $C=e^2/(4\pi^2)$，$Q(v)=|v|^2/(2C)$，$J_t(v)=A(t,v)-Q(v)$，$\lambda=\sqrt{4\pi}\alpha$。对 $b\ne0$ 记
$$
    j_t(b)=\int_{|x|<1}
               [J_t(g_b(x))-\lambda |g_b(x)|^{3/2}]\,dx,\qquad
    \Theta_t(b)=j_t(b)+c(b)-\frac{b^2}{8\pi C}.                     \tag{2}
$$
由[大磁密度的三半次修正](../localcost/magnet.md#结论)，$j_t(b)$ 绝对收敛，舍去半径 $\sigma$ 的小球损失 $O_b((\log(1/\sigma))^{-1/2})$，在固定实质量紧段一致。

令 $n/L^2\to b$，$U_n$ 为该点孤立 Coulomb 面，$a=a_h$，$\epsilon=a_N$，$s=a/\epsilon$。以 $I^f$ 表物理半径 $\sigma L$ 的细面心球，$W_{b,t}(\sigma,1)$ 为[单点减除](../match/part.md#单点减除)的纯径向费用。$S(n;s,\omega)$ 用 [U6 的树选择](pin.md#结论)。取 $\sigma=\sigma_h\to0,\ R=\sigma/a\to\infty$。则
$$
 \begin{aligned}
    & W_{b,t}(\sigma,1)+\int_{|y|<R}T(g_b(y))\,dy\\
    &\qquad+\frac{S(n;s,\omega)-\Delta_n\log(1/\epsilon)-b[n]}{L^3}
          -\frac{\|U_n\|^2_{2,(I^f)^c}}{2g_N^2 L^3}
       \ \longrightarrow\ \Theta_t(b).                             \tag{3}
 \end{aligned}
$$
此处先固定 $h$ 送 $N,L\to\infty$，最后送 $h\to\infty$，对分块原点一致。确实由[孤立常数](pin.md#结论)，第三项在内极限为 $|b|^{3/2}(\alpha\log a+\kappa_\infty)$。第四项按[格面通量渐近](../lattice/holonomy.md#格面通量替换)及平方反比界为 $-b^2/(8\pi C\sigma)$。第一项为
$$
      \frac{b^2}{8\pi C}(\sigma^{-1}-1)
            +\alpha |b|^{3/2}\log(1/\sigma)+j_t(b)+o_h(1).
$$
用 (1) 并相加得 (3)。特别在[单点常数 (3)](../match/pointlaw.md#先留一份单点常数)中，若球内负对数除以 $L^3$ 给出 (3) 第一行，就可把同表每点按原格定标后留下的负对数费用直接写为 (2) 的 $\Theta_t(b)$。本页没有用高斯行列式代替真实球内积分。
