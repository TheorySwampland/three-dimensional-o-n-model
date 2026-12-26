# 稀疏原角只保留格块位置

沿用[高角谐波](harmonic.md)的三维自由 XY、$\beta_\chi$、非零全格距极限及标准柱曲率上界。格距 $a=L^{-1}$，$c_a=L^3b(a)^2=L^{3-2\Delta+o(1)}$。$D$ 为固定有界长方体或立方壳，$X$ 为距 $D$ 有固定正隙的任意真记录或其私有随机化。在 $D$ 的每个原格点各自独立保留其完整原角，保留概率 $1-e^{-\lambda}$，$\lambda=t/(2c_a)$。同时报告保留位置。用 $I$ 表 $D$ 的全格点集，也可改用偶子格和 $\lambda=t/c_a$。

用 $S$ 表 $I$ 及其全部邻点的原始真角。每点取独立 Poisson$(\lambda)$ 次数，每次独立按[单点 Gibbs 密度](harmonic.md#偶点的真角密度) $p_i(\theta)$ 读角，得报告 $Z$。这些密度都从同一份 $S$ 计算，不逐次更新。与真正保留原角相比，只有重复读取或读到相邻点的次数表会有误差。确实给定无重复无邻点的表后，按原图给出未读点的所有自旋，保留点条件独立且各自服从 $p_i$，故同时刷新后与 $X$ 的联合律完全不变。坏表概率至多 $C L^3\lambda^2$。给定是否被读后次数不带其它信息。

取 $\kappa=1/20$，按[分块](block.md)令 $l=\lfloor L^{1-\kappa}\rfloor$。以一个块内的全部被考虑点为一组，记所有组为 $G$，$n_g=|g|\asymp l^3$。将 $Z$ 中每次读数的精确位置擦去，只保留组号和原角，得 $\bar Z$。组内可独立随机排列。给定 $S$ 后各组是独立的带标记 Poisson 过程，总强度 $\lambda n_g$，标记密度 $\bar p_g=n_g^{-1}\sum_{i\in g}p_i$。

## 位置的代价

在 $\bar Z$ 上给每次观测补一枚本组内均匀独立的位置，得 $\widetilde Z$。令 $\gamma$ 为原 Poisson 次数、独立 Haar 角的概率参考，$\mu$ 为 $X$ 的真实律。存在 $\eta,\delta>0$ 使得

$$
 \boxed{\qquad
    \sup_{0\le t\le L^\eta}
    \int\left\|\frac{dP(Z\mid X)}{d\gamma}(z)-
            \frac{dP(\widetilde Z\mid X)}{d\gamma}(z)
                      \right\|_{L^2(\mu)}d\gamma(z)
                     \le C L^{-\delta}.
          \qquad}                                                    \tag{1}
$$

这比 $X$ 与报告的联合总变差多保留一个平方范数。以下各项的幂可减小，均与格距无关。

取两份 $S,S'$，以 $\widehat P$ 表给定同一个 $X$ 后分别独立重抽再平均的律，$P_0$ 为两个独立边缘的乘积。由[分隔壳](../../ising-ii/compact.md)和[块平均证明](block.md#仅对坏的样本对使用整份指数)，
$$
        Q=\int\|dP(S\mid X)/dx\|_{L^2(\mu)}\,dx\le C,\qquad
        \|d\widehat P/dP_0\|_{3/2}\le C .
$$
这里 $dx$ 是 $S$ 的 Haar 参考。定义
$$
 \begin{aligned}
    A_g(\theta)&=\overline{pp'}_g(\theta),\qquad
    B_g(\theta)=\bar p_g(\theta)\bar p'_g(\theta),\qquad
    D_g=A_g-B_g,\\
    O&=c_a^{-1}\sum_{i\in I}\int (p_i-1)(p_i'-1)\,d\omega,\\
    O_h&=c_a^{-1}\sum_{g\in G}n_g\int D_g\,d\omega .
 \end{aligned}
$$
$A_g,B_g$ 均有固定正常数上下界。下文用两个估计。对某个 $\rho<\infty$ 有
$$
       \mathbb E_0 e^{s|O|}\le C e^{Cs^\rho}\qquad(s\ge1).
                                                                    \tag{2}
$$
又有 $\sigma>0$ 使除去 $P_0$ 概率至多 $Ce^{-L^\sigma}$ 的样本对后，
$$
           \max_g\|D_g\|_\infty\le L^{-4/5},
                  \qquad |O_h|\le L^{-\sigma}.                        \tag{3}
$$

## 原角的重叠

按[谐波分解 (4)](harmonic.md)，$O$ 中二次及更高谐波的总和有 $\psi_2$ 范数 $O(L^{-3/2+2\Delta+o(1)})$。每个奇偶类都能用该估计，合并用三角不等式。一次谐波为 $2c_a^{-1}\sum_{i\in I}m_i\cdot m'_i$。对每个奇偶类，这是同一式中用真自旋替换 $m_i,m_i'$ 后给定两份互补类自旋的条件平均。故对指数矩用 Jensen，真自旋部分由[阶乘增益](../arm/moment.md)在每槽限到固定奇偶类后给出 $Ce^{Cs^\rho}$，用 Hölder 合并即得 (2)。

若 $u_i=p_i-1$、$v_i=u_i-2m_i\cdot e$，则 $D_g=\overline{uu'}_g-\bar u_g\bar u'_g$。由[角上确界估计 (3)](harmonic.md)，除去概率至多 $Ce^{-L^{c}}$ 的样本对，所有组的 $\|\overline{uu'}_g\|_\infty,\|\bar v_g\|_\infty,\|\bar v'_g\|_\infty$ 均至多 $\tfrac14L^{-4/5}$，且 $\|\bar u_g\|_\infty,\|\bar u'_g\|_\infty\le\tfrac12L^{-2/5}$。这里用 $b(1-\kappa)>0.475$ 和组数为多项式阶。于是 (3) 首项成立。从高谐波总和再减去 $c_a^{-1}\sum_g n_g\int\bar v_g\bar v'_g\,d\omega$ 时，额外费用至多 $C L^{2\Delta-8/5+o(1)}$。$O_h$ 的一次谐波项是
$$
      \frac{2}{c_a}\sum_{g\in G}\sum_{i\in g}
                       (m_i-\bar m_g)\cdot(m'_i-\bar m'_g).
$$
把 $m,m'$ 换为真自旋只多出 $\psi_2$ 范数为 $O(L^{3/2}/c_a)$ 的误差。事实上将两份逐一替换，另一份的中心化自旋或 $m$ 作为模至多二的独立权。差的本份出现 $s_i-m_i$，按奇偶类拆开，对每类先给定另一类后是独立有界中心化变量。块均值可移到权上。于是有上述误差。对真自旋用[全部槽的高频估计 (1)–(2)](../risk/high.md)。若只用偶点，偶点上的组内减均值投影的像包含在全块减均值投影的像中。这一重叠在每个 $n$ 阶的范数至多 $C n^B L^{-c}$。取 $n$ 为充分小的 $L$ 的正幂，用 Markov 不等式即得 (3) 后项。所有高谐波估计都在加原角报告之前进行。

## 给定标记后补位置

写 $f(z)=dP(Z\mid X)/d\gamma$，$\bar f$ 为它在参考下给定组号和角标记的平均，正是 $\widetilde Z$ 的条件密度。对固定的粗报告 $z_0$，记其中的读数为 $(g_r,\theta_r)$。先按 $\gamma$ 的条件律积掉位置。重复实验中每次独立，故
$$
 \begin{aligned}
     \mathbb E_\gamma[\|f-\bar f\|_2^2\mid z_0]
          &=\mathbb E_{\widehat P}(\mathcal A-\mathcal B),\\
     \mathcal A&=\prod_r A_{g_r}(\theta_r),\qquad
     \mathcal B=\prod_r B_{g_r}(\theta_r),\qquad
     \|\bar f(z_0)\|_2^2=\mathbb E_{\widehat P}\mathcal B .
 \end{aligned}                                                       \tag{4}
$$
在 $\log(\mathcal A/\mathcal B)\le L^{-\xi}$ 的部分，$\mathcal A-\mathcal B\le 2L^{-\xi}\mathcal B$。对这一项先开方后积分，只付 $\sqrt2 L^{-\xi/2}Q$。在其余部分只保留 $\mathcal A$，用 Jensen 把对 $z_0$ 的积分移进根号。下面证明所得平方误差小于任意固定负幂。

给定样本对，按 $\mathcal A$ 倾斜粗报告参考，质量为 $e^{\lambda c_a O}$。归一后各组照旧为独立的 Poisson 过程，强度测度变为 $\lambda n_g A_g d\omega$。于 (3) 的好样本对上，$J=\log(\mathcal A/\mathcal B)$ 在此概率下有
$$
 \begin{aligned}
       \mathbb E_+ J
         &\le \lambda c_a O_h+C\lambda\sum_g n_g\int D_g^2 d\omega,\\
       \operatorname{Var}_+ J
         &\le C\lambda\sum_g n_g\int D_g^2d\omega
                  \le C t L^{2\Delta-8/5+o(1)} .
 \end{aligned}                                                       \tag{5}
$$
确实 $A\log(A/B)=D+O(D^2)$，每跳模至多 $C L^{-4/5}$。先取 $0<\tau<\min(\sigma,8/5-2\Delta)/2$，若 $\eta$ 充分小则均值上界与方差至多 $C L^{-\tau}$。取 $\xi=\tau/4$，对 $J-\mathbb E_+ J$ 以 $h=L^{\tau/2}$ 作指数 Markov。由 Poisson 母函数及 $e^z-1-z\le C z^2$ 在 $|z|\le1$ 上，对数矩至多 $Ch^2\operatorname{Var}_+ J\le C'$。故
$$
              \Pr_+(J>L^{-\xi})\le C e^{-c L^{\tau/4}} .
$$
再按 $\widehat P$ 积分时，坏样本对用 (3) 和 $\|d\widehat P/dP_0\|_{3/2}\le C$，两种情况的 $e^{\lambda c_a O}$ 都用 (2) 及 Hölder。令 $\eta\rho<\min(\sigma,\tau/4)$，即得所需的小量。回到 (4) 得到 (1)。

此处先把位置的条件方差压到有正下界的连续标记密度。保留任一固定掩膜后再作角度读取时没有直接用到 (4) 的平均，故没有在固定位置表上主张 (1)。
