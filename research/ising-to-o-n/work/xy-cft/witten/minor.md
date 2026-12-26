# 四阶主子式给出的加权测度

**有限维定理，研究推导待复核。** 令 $Y=X+Z$，$Z$ 为独立标准高斯，$|X_i|\le a\le1$，$\mu=\mathcal L(Y)$，$\gamma=\mathcal L(Z)$，$n\ge4$。用[凸输运](../exit/monge.md#收缩及其逆)中的光滑收缩凸梯度 $F$ 把 $\mu$ 送到 $\gamma$，$G=F^{-1}$，记
$$
   A(y)=(DF(y))^{-1}=DG(F(y)),\qquad
    \sigma_j(A)=\sum_{|I|=j}\det A_{II} .
$$
这里 $\sigma_j$ 是全部 $j$ 阶主子式之和。对光滑有界且外微分有界的三形式 $\omega$ 记
$$
       D_p(\omega)=\inf_{\eta\in C_c^\infty\Omega^2}
                                 \|\omega-d\eta\|_{L^p(\mu)} .
$$
取 $1<p<q<5/4$。有常数 $c,C>0$ 仅依赖 $p,q$，对 $0<t\le c/n$，
$$
  \boxed{\quad
     D_p(\omega)^q\le C t^{-4(q-1)}
       \left[\int |d\omega|^q\sigma_4(A)\,d\mu
                   + t n^5\|d\omega\|_\infty^q\right].
    \quad}                                                         \tag{1}
$$
特别地，若 $\omega$、$d\omega$ 有多项式上界且 $D_p(\omega)$ 有多项式下界，则首项积分也有多项式下界。这里 $t^{1-4(q-1)}$ 的指数严格为正。无需控制逆输运任一外幂的高阶矩。

## 逐坐标位移

先证
$$
           |F_i(y)-y_i|\le a,\qquad |G_i(z)-z_i|\le a .              \tag{2}
$$
记 $m_i=E[X_i\mid Y=y]$，则 $\partial_i\log\mu=m_i-y_i$。用算子 $L=\mu^{-1}\operatorname{div}(\mu A\nabla)$。由 $A\nabla F_i=e_i$ 得 $L F_i=m_i-y_i$。又 $L y_i=-F_i$，因对任意光滑紧支 $h$，
$$
    \int \langle\nabla h,A e_i\rangle\,d\mu
        =\int \partial_i(h\circ G)\,d\gamma
        =\int h F_i\,d\mu .
$$
所以 $u=F_i-y_i$ 满足 $Lu=u+m_i$。以 $(u-a)_+$ 乘扩大的光滑截断作测试，送支撑到无穷，得到
$$
     \int (u-a)_+^2\,d\mu
        \le-\int_{\{u>a\}}\langle\nabla u,A\nabla u\rangle\,d\mu\le0 .
$$
这里 $\nabla u$ 一致有界，$u$ 至多线性增长，$\operatorname{tr} A$ 乘任意固定多项式在 $\mu$ 下可积，由[固定外幂的一阶矩 (3)](../exit/monge.md#小的凸扰动)的一次情形得到，先平移信号均值亦可。正部可作光滑逼近。对 $-u$ 同理，遂得 (2)。对每个单位向量旋转证明还得 $y-F(y)$ 落在信号支撑的闭凸包中，此处只须坐标界。

## 扰动的精确四阶权

置 $F_t=F+t\,\mathrm{id}$，$G_t=F_t^{-1}$，$\nu_t=(G_t)_*\gamma$，这是光滑微分同胚的换元。以下记 $z=F(y)$ 与 $B=1+n+|z|^2$。由 (2) 有 $|y|\le|z|+\sqrt n$。对某个绝对小常数 $\delta>0$ 取 $t_*=\delta/n$，则
$$
    E_\mu\big[B e^{4t_* B}\det(I+t_* A)\big]\le C n.                  \tag{3}
$$
事实上在 $\gamma(dz)$ 下换为 $w=z+t_*G(z)$，行列式正是此换元的雅可比。因 $|w-z|\le t_*(|z|+\sqrt n)$，有 $B\le C(1+n+|w|^2)$ 且 $\big||w|^2-|z|^2\big|\le C t_* B$。用高斯指数矩即得 (3)。特别地
$$
                      \int\sigma_j(A)d\mu\le C (n/\delta)^j .
$$

由[小的凸扰动 (4)](../exit/monge.md#小的凸扰动)，
$$
    d\nu_t=e^{-t y\cdot z-t^2|y|^2/2}
                              \det(I+t A)\,d\mu.
$$
对 $t\le c_{p,q}/n$ 有 $L^q(\nu_t)\to L^p(\mu)$ 的恒等嵌入，范数只依赖 $p,q$。确实 $\det(I+t A)\ge1$，逆密度的 $q/(q-p)$ 阶矩换回 $\mu$ 后用 $|y|\le|z|+\sqrt n$。

在 $w=F_t(y)$ 处记 $A_t(y)=DG_t(w)=A(I+t A)^{-1}$。逐个特征值展开有
$$
   \det(I+t A)\,\sigma_4(A_t)
       =\sum_{j=4}^n \binom j4 t^{j-4}\sigma_j(A).
$$
若 $t\le t_*/2$，右边的 $j\ge5$ 项之和至多为 $C t t_*^{-5}\det(I+t_* A)$，因为 $\binom j4 2^{5-j}$ 一致有界。另有 $|e^{-t y\cdot z-t^2|y|^2/2}-1|\le C t B e^{3t B}$。用 $\sigma_4(A)\le t_*^{-4}\det(I+t_*A)$ 及 (3)，得
$$
    \int\left|\sigma_4(A_t)\frac{d\nu_t}{d\mu}
                             -\sigma_4(A)\right|\,d\mu\le C t n^5.   \tag{4}
$$

## 只对外微分用四阶权

取[高斯旋转同伦](../isolation/transport.md#宽高斯和旋转同伦) $H_j$。它在标准高斯的 $L^q$ 上有只依赖 $q,j$ 的界，且 $d H_3+H_4 d=I$。对
$\eta=F_t^*H_3G_t^*\omega$ 有
$$
     \omega-d\eta=F_t^*H_4G_t^*d\omega .
$$
可先取光滑紧支 $\omega$。全部拉回在固定 $t$ 时有有界微分，按 $\nu_t,\mu$ 的嵌入及高斯旋转界，$\eta$ 和 $d\eta$ 属于 $L^p(\mu)$。在分布图范数中先截断再局部磨光可用于 $D_p$。同法用扩大的截断逼近一般 $\omega$，所需的 $d\omega$ 有界，(3) 给出可积上盖。

因 $\|DF_t\|\le1+t$，有
$$
 \begin{aligned}
 D_p(\omega)^q
 &\le C\int |d\omega|^q\|\textstyle\bigwedge^4 A_t\|^q\,d\nu_t\\
 &\le C t^{-4(q-1)}\int |d\omega|^q\sigma_4(A_t)\,d\nu_t.
 \end{aligned}
$$
末步用了 $A_t$ 正定且 $\|A_t\|\le1/t$，仅对超出一阶的部分付这一代价。代入 (4) 即得 (1)。
