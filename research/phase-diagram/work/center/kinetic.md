# 竖向一步中电荷态相对于真空的精确耗散

**研究推导，待复核。** 对[化学势和电荷](../../../ising-to-o-n/work/continuity/density-energy.md)，以下把任意荷的相对能量写成沿一段实时间的单点跳跃型 Dirichlet 积分。权取真空向前、向后两份振幅之积。这样没有势能差，也没有与截面面积成指数的误差。所得积分有单点球谐的一阶再乘对数的权，能压住局部角速度的二次部分，剩下的是对真空条件律的线性作用。

## 实时间插值

固定内部平面。取有限横截面 $S$，点数 $A$，有界耦合度，单层作用 $B$ 为普通铁磁键之和。层先验记作 $d\sigma$。取 $U=e^{B/2}$，竖向球面卷积 $C_0$ 核为 $e^{v x\cdot y}$ 除以其常数本征值，$v>0$，并记
$$
       C=C_0^{\otimes A},\quad T=U C U,\quad
       \lambda=\|T\|,\quad T\Omega=\lambda\Omega,\quad\Omega>0 .
$$
另取任一荷 $q$ 的 $T$ 本征向量 $\psi$，本征值为 $\lambda e^{-E}$。两向量均为单位向量。整体转动生成元 $\mathcal D=\sum_{i\in S}\mathcal D_i$ 的符号取成 $\mathcal D\psi=\mathrm i q\psi$。真空 $\Omega$ 由严格正核的首态唯一性满足 $\mathcal D\Omega=0$。所有本征向量都是光滑函数。令 $0\le u\le1$，
$$
 \begin{aligned}
      h_u&=C^u U\Omega,&
      F_u&=C^u U\psi/h_u,\\
      d\pi_u&=\lambda^{-1}h_u h_{1-u}\,d\sigma,&
      g_u&=F_u/\|F_u\|_{L^2(\pi_u)}.
 \end{aligned}
$$
$\pi_u$ 为概率，$\pi_0=\pi_1=\Omega^2\sigma$，$F_1=e^{-E}F_0$，$\mathcal D g_u=\mathrm i q g_u$。这些式子只用一步 $T$ 的方程和 $C$ 的半群，不用分数步 $T$ 保正。

按[竖向动能式 (1)](../../../ising-to-o-n/work/center-time/kinetic.md#竖向动能)，$-\log C_0=\psi_v(-\Delta_{S^{N-1}})$，存在非负测度 $\omega$ 使
$$
      \psi_v(s)=\int_0^\infty \frac{s}{s+a}\,d\omega(a),
        \qquad \int\frac{d\omega(a)}{1+a}<\infty
$$
且在零点无原子。记 $P_b(x,dy)$ 为单位球面热核，置
$$
                  J(x,dy)=\int_0^\infty d\omega(a)
                                 \int_0^\infty a e^{-ab}P_b(x,dy)\,db .
$$
用 $x^{i:y}$ 表示仅把 $x_i$ 改成 $y$。定义
$$
   \Gamma_{i,u}(g)(x)=\int J(x_i,dy)
                \frac{h_u(x^{i:y})}{h_u(x)}
                            |g(x^{i:y})-g(x)|^2 .
$$
有恒等式
$$
             \boxed{\qquad
                   2E=\int_0^1 du\sum_i\pi_u\Gamma_{i,u}(g_u).
                        \qquad}                                     \tag{1}
$$
事实上令 $L=\log C$，$Z(u)=\|F_u\|^2_{L^2(\pi_u)}$。$L$ 自伴，$h_u'=L h_u$，$h_u F_u'=L(h_u F_u)-F_u Lh_u$。微分得
$$
 -Z'(u)=\lambda^{-1}\!\int h_{1-u}
   \left[
      L(h_u|F_u|^2)+|F_u|^2 Lh_u
                           -2\Re(\bar F_u L(h_u F_u))
   \right]\,d\sigma .
$$
方括号等于 $h_u\sum_i\Gamma_{i,u}(F_u)$。可先将 $a$ 限制在正紧区间，用 $s/(s+a)=\int a e^{-ab}(1-e^{-bs})\,db$ 展开，再取极限。固定有限图上 $h_u,F_u$ 在整个闭区间内的各阶空间导数有界，$h_u$ 有严格正下界，这是由 $C^u$ 保正、保常数，且球谐乘子不大于一得到。故 $L$ 作用在上述光滑函数上可直接按谱取极限，非负积分亦单调收敛。除以 $Z$，用 $Z(0)=1,Z(1)=e^{-2E}$ 即得 (1)。

## 每点的球谐与直接电荷界

所有常数以下只依赖 $N,v$ 和横向耦合度上界。固定其余点，$\pi_u$ 的单点条件密度相对单点球先验有统一正上下界和统一的一阶导数界。确实 $U\Omega$ 是 $e^B C(U\Omega)/\lambda$，在改变一个自旋时，密度比及单点对数梯度有界。对其施 $C^u$，用正核、保常数及与每一单点转动交换，得到相同结论。特别地只改一处时 $h_u$ 的比也有一致界。

固定其余点，将 $g$ 对该点的球谐分量记作 $g_l$，范数用单点球先验。按[动能文](../../../ising-to-o-n/work/center-time/kinetic.md)的记号 $\nu=N/2-1$，有
$$
  \pi_u[\Gamma_{i,u}(g)\mid x_{\ne i}]
     \asymp \sum_{l\ge1}\log\!\left(\frac{I_\nu(v)}{I_{\nu+l}(v)}\right)
                                            \|g_l\|_2^2
     \asymp \sum_{l\ge1} l\log(2+l)\|g_l\|_2^2 .                    \tag{2}
$$
第一步只在非负平方积分中作密度比较，再用球谐展开。第二步由 Bessel 级数首项与 Stirling 公式。

记 $\mathcal E_i(g)=\pi_u\Gamma_{i,u}(g)$。对任意复光滑函数 $g$，有
$$
       |\pi_u(\bar g\mathcal D_i g)|
           \le C[\mathcal E_i(g)+\|g\|_{L^2(\pi_u)}
                                           \sqrt{\mathcal E_i(g)}]. \tag{3}
$$
给定其余点，记单点条件密度为 $p$，取 $g=g_0+w$。常数项与 $\mathcal D_iw$ 配对，可移导数到 $p$，用 $\|w\|_2$ 控制。对 $\int p \bar w \mathcal D_i w$，转动在 $l$ 次球谐上保次数，范数至多 $l$。故它的模至多是
$$
         \left(\sum_{l\ge1}l\|(pw)_l\|_2^2\right)^{1/2}
         \left(\sum_{l\ge1}l\|w_l\|_2^2\right)^{1/2}.
$$
乘以 $p$ 在 $L^2$ 及 $H^1$ 上范数一致有界，插值或以球面距离写半阶差商，得到在 $H^{1/2}$ 上也有相同界。由 (2) 再平均即得 (3)。因此
$$
                       |q|\le C(E+\sqrt{A E}).
$$
这个粗界也能由实角配分的接触项得到。这里可进一步分离条件平均的贡献。

## 每个局部旋转只剩线性项

对 $D\subset S$，给定 $D$ 外自旋时，条件律写作 $\pi_{u,D}$，置 $\mathcal D_D=\sum_{i\in D}\mathcal D_i$，
$$
   \mathcal V_{u,D}=
      \sup_{\varphi}\frac{|\pi_{u,D}(\mathcal D_D\varphi)|^2}
                   {\sum_{i\in D}\pi_{u,D}\Gamma_{i,u}(\varphi)}.
$$
上确界取遍非常数光滑函数，等价于用可数稠密集，故可测。每项分子中的一次配对按 (3) 证明中的移导数步骤，由该处能量的平方根控制，所以 $\mathcal V_{u,D}\le C|D|$。给任一分拆 $S=\bigsqcup D$，$|D|\le k$，有
$$
  \boxed{\quad
   |q|\le C e^{C k} E+
       \left(2E\int_0^1\sum_D\pi_u[|g_u|^2\mathcal V_{u,D}]\,du\right)^{1/2}.
    \quad}                                                          \tag{4}
$$
确实写 $g=g_u=m+w$，$m=\pi_{u,D}(g)$，由单点比界，固定外部时 $D$ 上密度与乘积先验之比在 $e^{\pm C k}$ 内。用乘积的非零球谐上 (2) 的谱隙，得
$$
       \|w\|_{L^2(\pi_u)}^2\le C e^{C k}\sum_{i\in D}\mathcal E_i(g) .
$$
在 (3) 中以 $w$ 代替 $g$，得 $|\pi_u(\bar w\mathcal D_D g)|\le C e^{C k}\sum_{i\in D}\mathcal E_i(g)$。剩余的 $\bar m$ 项按 $\mathcal V_{u,D}$ 估计，条件 Jensen 给 $|m|^2\le\pi_{u,D}|g|^2$，再对各块及实时间用 Cauchy、(1)，即得 (4)。
