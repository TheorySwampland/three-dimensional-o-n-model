# 稀疏原角只保留格块位置

沿用[高角谐波](harmonic.md)的三维自由 XY、$\beta_\chi$、非零全格距极限及标准柱曲率上界。格距 $a=L^{-1}$，$c_a=L^3b(a)^2=L^{3-2\Delta+o(1)}$。$D$ 为固定有界长方体或立方壳，$X$ 为距 $D$ 有固定正隙的任意真记录或其私有随机化。在 $D$ 的偶子格
$$
           I=\{i\in D_a:\ i_1+i_2+i_3\equiv0\pmod 2\}
$$
上各点独立保留其完整原角，保留概率 $1-e^{-\lambda}$，$\lambda=t/c_a$。同时报告保留位置。

为比较两个实验，记所有与 $I$ 相邻的奇点真角为 $S$。给定 $S,X$ 后 $I$ 上各点独立，密度为[单点函数](harmonic.md#偶点的真角密度) $p_i(\theta)$，只用 $S$。取每点独立的 Poisson$(\lambda)$ 次数，每次独立按 $p_i$ 读角，得报告 $Z$。与保留原角相比，只有重复时会有误差。给定 $S,X$，可先生成每个被读点的第一份原角，再把该点后续回答全部复制或独立重抽。两律总变差至多 $C L^3\lambda^2$。复制方案再保留次数与原始方案等价，因给定是否被读后次数不带其它信息。

取 $\kappa=1/20$，按[分块](block.md)令 $l=\lfloor L^{1-\kappa}\rfloor$。每个块内再按三个坐标各自的奇偶性，把偶子格分成四组，记所有组为 $G$，$n_g=|g|\asymp l^3$。将 $Z$ 中每次读数的精确位置擦去，只保留组号和原角，得 $\bar Z$。组内可独立随机排列。给定 $S$ 后各组是独立的带标记 Poisson 过程，总强度 $\lambda n_g$，标记密度 $\bar p_g=n_g^{-1}\sum_{i\in g}p_i$。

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

按[谐波分解 (4)](harmonic.md)，$O$ 中二次及更高谐波的总和有 $\psi_2$ 范数 $O(L^{-3/2+2\Delta+o(1)})$。一次谐波为 $2c_a^{-1}\sum_{i\in I}m_i\cdot m'_i$，是同一式中用真自旋替换 $m_i,m_i'$ 后在两组 $S,S'$ 上的条件平均。故对指数矩用 Jensen，真自旋部分由[阶乘增益](../arm/moment.md)在每槽限到偶点后给出 $Ce^{Cs^\rho}$，用 Cauchy 合并即得 (2)。

若 $u_i=p_i-1$、$v_i=u_i-2m_i\cdot e$，则 $D_g=\overline{uu'}_g-\bar u_g\bar u'_g$。由[角上确界估计 (3)](harmonic.md)，除去概率至多 $Ce^{-L^{c}}$ 的样本对，所有组的 $\|\overline{uu'}_g\|_\infty,\|\bar v_g\|_\infty,\|\bar v'_g\|_\infty$ 均至多 $\tfrac14L^{-4/5}$，且 $\|\bar u_g\|_\infty,\|\bar u'_g\|_\infty\le\tfrac12L^{-2/5}$。这里用 $b(1-\kappa)>0.475$ 和组数为多项式阶。于是 (3) 首项成立。从高谐波总和再减去 $c_a^{-1}\sum_g n_g\int\bar v_g\bar v'_g\,d\omega$ 时，额外费用至多 $C L^{2\Delta-8/5+o(1)}$。$O_h$ 的一次谐波项是
$$
      \frac{2}{c_a}\sum_{g\in G}\sum_{i\in g}
                       (m_i-\bar m_g)\cdot(m'_i-\bar m'_g).
$$
把 $m$ 换为真自旋后再作条件投影得到此项。对真自旋用[全部槽的高频估计 (1)–(2)](../risk/high.md)，因为按三坐标奇偶性再细分后的组内减均值投影，其像包含在原来块内减均值投影的像中，限于偶点后亦然。这一重叠在每个 $n$ 阶的范数至多 $C n^B L^{-c}$。取 $n$ 为充分小的 $L$ 的正幂，用 Markov 不等式即得 (3) 后项。所有高谐波估计都在加原角报告之前进行。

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

给定样本对，按 $\mathcal A$ 倾斜粗报告参考，质量为 $e^{tO}$。归一后各组照旧为独立的 Poisson 过程，强度测度变为 $\lambda n_g A_g d\omega$。于 (3) 的好样本对上，$J=\log(\mathcal A/\mathcal B)$ 在此概率下有
$$
 \begin{aligned}
       \mathbb E_+ J
         &\le t O_h+C\lambda\sum_g n_g\int D_g^2 d\omega,\\
       \operatorname{Var}_+ J
         &\le C\lambda\sum_g n_g\int D_g^2d\omega
                  \le C t L^{2\Delta-8/5+o(1)} .
 \end{aligned}                                                       \tag{5}
$$
确实 $A\log(A/B)=D+O(D^2)$，每跳模至多 $C L^{-4/5}$。先取 $0<\tau<\min(\sigma,8/5-2\Delta)/2$，若 $\eta$ 充分小则均值上界与方差至多 $C L^{-\tau}$。取 $\xi=\tau/4$，对 $J-\mathbb E_+ J$ 以 $h=L^{\tau/2}$ 作指数 Markov。由 Poisson 母函数及 $e^z-1-z\le C z^2$ 在 $|z|\le1$ 上，对数矩至多 $Ch^2\operatorname{Var}_+ J\le C'$。故
$$
              \Pr_+(J>L^{-\xi})\le C e^{-c L^{\tau/4}} .
$$
再按 $\widehat P$ 积分时，坏样本对用 (3) 和 $\|d\widehat P/dP_0\|_{3/2}\le C$，两种情况的 $e^{tO}$ 都用 (2) 及 Hölder。令 $\eta\rho<\min(\sigma,\tau/4)$，即得所需的小量。回到 (4) 得到 (1)。

此处先把位置的条件方差压到有正下界的连续标记密度。保留任一固定掩膜后再作角度读取时没有直接用到 (4) 的平均，故没有在固定位置表上主张 (1)。
