# 远反射主项改用非负的第三阶对数导数

**研究推导，待复核。** 采用[整段反端远反射](far.md)的三维最近邻、固定有限 $N\ge2$、偶周期磁化率端点 $\beta_*$、$p,\delta=w_b-w_u$ 及 $Y$，先取热力学极限。只改动净一荷记录上的最后一步。保留两项原本有符号的导数，普通二点乘二阶亏损的主项正好消掉。和[二元行列式](../plateau/pencil.md#三阶型与目标)一样，主要费用由一个非负三阶型给出，此处针对整段的带号窗把所需间隔缩短。

## 结论

用[一次正源变化](mixed.md#一次正源变化不需要平滑根自身的平方)的 $S_p,T_p$，记
$$
       A=S_p(\delta,\delta),\qquad
       T(h)=T_p(\delta,\delta,h).
$$
$h\ge0$ 时 $T(h)\ge0$ 且对任意实 $h$ 有 $|T(h)|\lesssim A\sqrt{S_p(h,h)}$，见[三阶型 (2)](../plateau/pencil.md#三阶型与目标)。令 $h_D$ 是高度 $C D^{-2}$ 的非负窗，在 $1.8D\le |y|\le 2.2D$ 上等于该高度，支于 $1.7D\le|y|\le 2.3D$，可取固定光滑母窗。$D$ 取二进。存在固定 $C,\kappa$，使对任意 $M>0$、实数 $n\ge2$、$D\ge C b\log^\kappa(2+n)$，有
$$
 \boxed{\quad
   D\,\|Y\|_\Theta^2
      \lesssim_M T(h_D)
         +\left[(b/D)^{1/16}+\sqrt{\eta_D}\right]A
         +(b/D)^{1/16}\widehat\eta_b^2
         +n^{-M}+\eta_D^M .
       \quad}                                                       \tag{1}
$$
这里 $n$ 无需大于 $u$ 到 $b$ 的二进步数。可以把 $\sqrt{\eta_D}$ 换成 $\eta_D^{1-\epsilon}$，$0<\epsilon<1$ 固定，常数再依赖 $\epsilon$。下文的几何常数按[同侧两枚 Laplace](../arrival/side.md#结论)所需调整一次。

## 保留同一张缝上的两次求导

先仍按[整段反端](far.md#净一荷记录上的最大值)取平移概率 $\mu(x)$、非负中间体积窗 $r$、正源 $P=P_x,q$、负源 $f=f_x$，镜面在 $D-1/2$。对一张净一荷记录用[修正后的两个函数](../arrival/triple.md#风险项中的普通二点可以先扣掉)，以下简记为 $G,F$。因此
$$
     G(0)=m(P),\quad G'(0)=B_x^\circ/2,\quad
     F(0)=m(q),\quad F'(0)=T_x^\circ,\quad F''(0)=C_x^\circ/2 .
$$
在 $t=0$ 的 $(F/G)''\le0$ 直接给出
$$
      \frac{2m(q)}{m(P)}G'^2
                    \le 2F'G'+m(q)G''-m(P)F'' .
$$
用 $2F'G'\le m(q)G'^2/m(P)+m(P)F'^2/m(q)$，再由
$\sum_x\mu(x)m(P_x)\le m(q)$ 作加权 Cauchy，得到
$$
    \frac14\left|\sum_x\mu(x)B_x^\circ\right|^2
        \le \max_{x\in\operatorname{supp}\mu}|T_x^\circ|^2
               +\sum_x\mu(x)\left[m(q)G''-m(P_x)F''\right].         \tag{2}
$$
此处 $F,G$ 也随 $x$ 改变。务必将右端最后两项合并再取界。各步都可先在有限偶周期图做。

取 $\theta$ 为位置镜射。两侧粘合后有
$$
 \begin{aligned}
   \int m(q)G''\,d\omega
           &=T_P(f,f,\theta q)-S_P(f,f)V(P,\theta q),\\
   \int m(P)F''\,d\omega
           &=\partial_q T_P(f,f,\theta P)
              -2S(P,q;f,f)V(P,\theta P)-S_P(f,f)V(q,\theta P).
 \end{aligned}                                                       \tag{3}
$$
第一式直接取
$$
      2[t^2 v]\,e^{-tV(P,f)}
                  \langle e^{z_P+t\bar z_f+v\bar z_{\theta q}}\rangle .
$$
在对数中 $t$ 单项被消去，剩 $t^2v$ 单项及 $t^2$、$v$ 的乘积。第二式将第一式中 $\theta q$ 先固定换成 $\theta P$，只对指数中的正源及其收缩修正求方向 $q$ 的导数，见[混合项末式](mixed.md#一次正源变化不需要平滑根自身的平方)。由镜射对称性 $V(P,\theta q)=V(q,\theta P)$，(3) 两式相减时最后的 $S_P V$ 项抵消。

## 混合导数的较小费用

记 $B=S(P,q;f,f)$。若 $h=\theta P$，则
$$
     |\partial_q T_P(f,f,h)|
                         \lesssim \sqrt B\,(\sqrt A+\sqrt B).        \tag{4}
$$
事实上 $S_P(f,f)=A$，$S_P(h,h)$ 和 $S(P,q;h,h)$ 由跨面二点一致有界。将[实极点的混合界 (8)](mixed.md#一次正源变化不需要平滑根自身的平方)用于 $v=f\pm l h$，两次对角三阶型相减再减掉纯 $h$ 的三次项，得到
$$
       6l |\partial_q T_P(f,f,h)|
           \lesssim(\sqrt B+l)^2(\sqrt A+l)+l^3 .
$$
取 $l=\sqrt B$ 即得；若 $B=0$ 则送 $l$ 到零。由[混合项 (2)](mixed.md#结论)有
$$
             B\lesssim (b/R)^{1/4}\widehat\eta_b^2
                       \lesssim (b/D)^{1/8}\widehat\eta_b^2 .
$$
所以 (3) 的差至多为
$$
         T_P(f,f,\theta q)
              +C (b/D)^{1/16}(A+\widehat\eta_b^2).                 \tag{5}
$$

## 一枚窄窗换成宽窗

把第一项移回原点并消去 $\sqrt D$ 各规范，得
$$
           T_P(f,f,\theta q)=T(h_x),\qquad
                         h_x=D\,\tau_{-x}(\theta r).
$$
这里对正源的三次齐次性来自总荷平衡。$h_x$ 非负，质量 $O(D)$，高度 $O(D R^{-3})$，支于距相应 $2D$ 轴点 $O(R)$ 的小盒。用[正的格点平滑](../plateau/edgeplane.md#正的格点平滑)取原点附近半径 $D/100$ 内的格点概率 $\sigma$，使 $\delta_0-\sigma=L\psi,\ \|\psi\|_1\lesssim D^2,\ \|\sigma\|_\infty\lesssim D^{-3}$，势也在此小盒。于是 $h_x*\sigma$ 逐点被 $h_D$ 的常数倍覆盖。$f_*=(h_x-h_x*\sigma)/\sqrt D$ 及其势和根有正比例间隙，且
$$
    \|f_*\|_\infty\lesssim (D/R)^3D^{-5/2},\qquad
                         \|h_x*\psi/\sqrt D\|_1\lesssim D^{5/2}.
$$
由[同侧两枚 Laplace (1)](../arrival/side.md#结论)及二点的反射估计，
$$
       S_p(h_x-h_x*\sigma,h_x-h_x*\sigma)^{1/2}
                              \lesssim(D/R)^3\eta_D .
$$
因此
$$
                 T(h_x)\lesssim T(h_D)+(D/R)^3\eta_D\,A .           \tag{6}
$$
这里只用 $T$ 对非负第三个变量非负，且其在有号第三个变量上的范数由 $A$ 控制。

## 不依赖内段步数的余项

取[中间尺度](far.md#选取中间尺度)的固定 $\alpha$，但把其中的 $n$ 换为
$$
          n_*=\min\{n,\exp(\eta_D^{-1/(6\alpha)})\},
                         \qquad\lambda=\log(2+n_*) .
$$
$D$ 足够大时 $n_*\ge2$，仍有 (2) 所引的 $D/R\asymp\lambda^\alpha$ 和 $R/b\ge C_2\lambda^{2\alpha+8}$。于是 (6) 的第二项至多 $C\sqrt{\eta_D}\,A$。若需 $1-\epsilon$ 次幂，将上式的 $1/(6\alpha)$ 改为 $\epsilon/(3\alpha)$。

为核对可用比内段步数小的 $n_*$，对[不同方向的外块](far.md#不同方向的外块)记 $x_0=\eta_t\sqrt{t/s}$。所引旋转换面公式在深度 $k$ 后的准确上界是 $C(x_0\ell(x_0))^{1-\rho_k}$，可令 $\rho_k\le 1/(4\lambda)$。若 $x_0\ge n_*^{-4M'}$，它至多为 $C_{M'}\lambda x_0$。若 $x_0<n_*^{-4M'}$，由 $\rho_k\le1/4$ 及 $x_0\lesssim\sqrt{t/s}$，
$$
                 (x_0\ell(x_0))^{1-\rho_k}
                       \lesssim x_0^{1/2}
                       \lesssim n_*^{-M'}(t/s)^{1/8}.
$$
因此[该处 (3)](far.md#选取中间尺度)右端的余项可改用
$C_{M'}\lambda^{\alpha/2} n_*^{-M'}(t/R)^{1/8}$，按 $t\le b$ 可和。和各方向的有限次差分相容。由此[最大值 (6)](far.md#净一荷记录上的最大值)仍成立，余项只付 $C_M n_*^{-M}$，而它至多为 $C_M(n^{-M}+\eta_D^M)$。合并 (2)、(5)、(6)，再用整体平移不等式，即得 (1)。
