# 固定反号端标在真实报告后的指数障碍

沿用[局部匹配](local.md)的自由侧壁标准柱及其非零全格距前提。两端分别在同一直径的两个端点中选择，记标记为 $A,B=\pm1$，等概先验与柱内自旋按一个 Gibbs 配分函数归一。可以把两个角取作 $0,\pi$，也可以取 $\pi/2,-\pi/2$。以下 $T=\mathcal T_R\to\infty$ 是假想的曲率纪录，距两端至少 $cR$ 的观测表为 $D$，$Y=\sqrt\lambda s_D+N$ 为真实高斯报告。

## 结论

用[局部精度](local.md#结论)的 $1\le r\le cR/8$、$\lambda\le t_0/Z_d(r)$，令
$$
                H=1+\frac{|D|}{r^d}(\Xi(r)+\Lambda_d(r)).
$$
以 $P_a$ 表示两端固定到同一个角 $a$ 时的报告律。对任意 $a,b$，有

$$
                       D(P_a\Vert P_b)\le C H .                     \tag{1}
$$

尤其允许差角 $\pi$。若 $H=o(T)$，对任意 $H\ll b_R\ll T$，此处 $\ll$ 表示比值趋零，令 $p_{ab}=\Pr(A=a,B=b\mid Y)$ 表四个离散端标的后验概率，则以趋于一的真实概率

$$
 \boxed{\begin{aligned}
  p_{+-}+p_{-+}&\le \exp(-2T+b_R),\\
  \min(p_{++},p_{--})&\ge \tfrac14 e^{-b_R},\\
  \log\frac{p_{++}p_{--}}{p_{+-}p_{-+}}&\ge 4T-4b_R-C .
 \end{aligned}}                                                       \tag{2}
$$

这不要求两个同号标记的后验概率都趋近 $1/2$。对给定 $Y$ 后的整个柱段 $F$，取其中相距 $m\asymp R$ 的两个横截面，假设 $F$ 含其间全部格点。存在一个预先选定的光滑函数 $g_R$，只读 $F$，$|g_R|\le1$，使

$$
 \boxed{\quad
  \frac{\mathcal D_Y(g_R)}{\operatorname{Var}(g_R\mid Y)}
              \le C R^{-2}\exp(-2T+2b_R)
              \quad\text{以趋于一的概率成立。}\quad}              \tag{3}
$$

这里 $\mathcal D_Y$ 可以是[条件角扩散或单点热浴能量](../pressure/diffusion.md)。先验为上述两端标的共同试验，不把标记本身给出。该结论将[小偏角慢变量](../pressure/lock.md)的指数改为与 $T$ 线性，容许条件方差是次指数小量。

## 噪声精度降低一半

若 $P,Q$ 是同一维两组报告在双倍精度时的律，$G=\mathcal N(0,B)$，$B$ 正定，则将两个报告都除以 $\sqrt2$ 再各加协方差 $I/2$ 的独立噪声，得到 $P',Q'$，满足
$$
 D(P'\Vert Q')\le\tfrac12 W_2^2(P,Q)
          \le 2\|B\|\big[D(P\Vert G)+D(Q\Vert G)\big].             \tag{4}
$$
首步对两信号任意耦合，条件高斯相对熵恰为距离平方的一半。第二步是 Gaussian 输运不等式和三角不等式。

为完整起见，给出这里所需的输运估计。先白化参考。若 $f$ 为白化后的报告对标准高斯的密度，取标准布朗运动 $W$，按 $f(W_1)$ 改权。写 $h(s,x)=\mathbb E f(x+\sqrt{1-s}N)$，$v_s=\nabla\log h(s,W_s)$。由热方程，$h(s,W_s)$ 是密度鞅，在改权后 $\widetilde W_s=W_s-\int_0^s v_u\,du$ 为布朗运动。可直接用乘积求导验证它是连续鞅且括号为 $s I$。对 $\log h$ 取期望即得 $\mathbb E_f\int_0^1 |v_s|^2ds=2\mathbb E_f\log f(W_1)$。在本页的应用，白化后是统一正定协方差及有界均值的高斯混合，对固定有限表 $h$ 的对数导数至多线性增长，故可先局部化再取极限。耦合 $W_1,\widetilde W_1$ 并用 Cauchy 即得 $W_2^2\le2D$。还原坐标至多乘 $\|B\|$。

在[局部匹配的证明](local.md#局部重叠)取双倍精度，得到 $D(P\Vert G),D(Q\Vert G)\le C H$，且 $B=I+2\lambda A$ 的范数有统一上界。因为 $A$ 是两色相同的空间核，所有同角转动使用同一个参考。式 (4) 给 (1)。

## 后验四格

无观测时，异号对同号的配分比由[两端角代价](../../walsh/finite/opposite.md#两端全角范围)至多 $e^{-2T}$。故 (2) 首式的例外概率至多 $e^{-b_R}$。对实际同号的两种报告律，写 $L=\log(dP_0/dP_\pi)$。由 $\mathbb E_0 e^{-L}=1$ 及 (1)，$\mathbb E_0|L|\le CH+2$，在另一个同号律下也一样。因此总体的 $\Pr(|L|>b_R)\le C H/b_R+e^{-2T}$。由于 $p_{++}/p_{--}=e^L$，得到第二、三式。特别
$$
             \operatorname{Var}(A\mid Y)\ge c e^{-b_R}
$$
以趋于一的概率成立。

## 提取预定慢函数

在[活动切口](../pressure/lock.md#二不依赖报告的慢变量)中用本页的端标 $A$ 作检验，不给报告先构造 $g_R$。每个完整切口把 $A,B$ 分开，$B$ 给出的平方估计损失至多 $4e^{-2T}$。故同一望远镜给
$$
            \mathbb E|g_R-A|^2+R^2\mathbb E\mathcal D_Y(g_R)
                                           \le C e^{-2T}.
$$
转动能量取条件再平均不变，单点热浴能量只减小。由 Markov 不等式，以趋于一的概率，条件平方误差与 $R^2\mathcal D_Y$ 的和至多 $C e^{-2T+b_R}$。与上面的条件方差下界合并即得 (3)。

例如在整个中段用 $\lambda=T^\gamma/X_R$ 时，任意 $\gamma<(1-2\Delta/3)\delta$ 均可使 $H=o(T)$。将观测限制到宽度 $O(r)$ 的完整带还可改用[局部精度的窄带范围](local.md#固定端的增长精度)。若可在这些**实际**后验中以不趋零的概率证明转动或热浴谱隙超过 $R^{-2}\exp[-(2-\epsilon)T]$，其中 $\epsilon>0$ 固定，即排除无界纪录。这里尚未取得该下界。
