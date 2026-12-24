# 临界平移的常数项与误差

研究推导，待复核。三维最近邻单位自旋零场 $O(N)$，每条无向边贡献一次 $\beta s_x\cdot s_y$。$\mathcal D_N$ 为[入口](../../ENTRY.md)的偶周期磁化率发散集。这里把原来的[候选窗口](../../../ising-to-o-n/work/phase-diagram/mass.md)压到长度随 $N$ 趋于零，并确定它的位置。推导用[三点积项的抵消](cancel.md)和[两个远点的比较](difference.md)。

## 结论

在对偶环面取概率 Haar 测度，$h(p)=1/\lambda(p)$，$\lambda(p)=2\sum_{j=1}^3(1-\cos p_j)$，$U=\mathcal L^{-1}$ 为 $h$ 的格点 Fourier 系数，$G_0=U(0)$。定义
$$
   P_1(p)=\frac1{(h*h)(p)},\qquad
   M(p)=2\int P_1(q)\big(h(q-p)-h(q)\big)\,dq,\quad
   J(x)=\int e^{\mathrm i p\cdot x}h(p)^2 M(p)\,dp,\quad \sigma=J(0).
$$
$P_1(0)=0$，$*$ 表示动量卷积。下文证明 $0<\sigma<\infty$。

对每个 $\beta\in\mathcal D_N,\ \beta\le NG_0$，零场偶周期极限的点积二点 $g$ 满足
$$
  \boxed{\quad
      \sup_{x\in\mathbb Z^3}
      |\beta(g(x)-m_*^2)-N U(x)+J(x)|\le C N^{-1/1000}.
  \quad}                                                             \tag{1}
$$
特别地，令 $b_N=NG_0-\sigma$，则
$$
  \boxed{\quad
    \beta m_*^2=\beta-b_N+O(N^{-1/1000}),\qquad
    |\,\beta_*-b_N\,|+|\,\beta_c-b_N\,|\le C N^{-1/1000}.
  \quad}                                                             \tag{2}
$$
第一式仍限于上述 $\beta$。有序集的**所有边界点**也都在 $b_N\pm C N^{-1/1000}$ 之内。因此固定 $t\ne0$，对所有充分大的 $N$ 有
$$
 \begin{aligned}
       b_N+t&\notin\mathcal D_N &&(t<0),\\
       m_*(b_N+t)&>0 &&(t>0).
 \end{aligned}
$$
对 $0<t<\sigma$ 还有 $\lim_{N\to\infty}N m_*(b_N+t)^2=t/G_0$。此处 $b_N$ 是逆温度位置，与 $b=\beta/N$ 区分。没有假定 $\mathcal D_N$ 为区间，也没有给出任一固定 $N$ 的阈值重合或排除重入。

## 两个格点核

记 $p^1_l$ 是 $P_1$ 的 Fourier 系数，置
$$
    K_l=2p^1_l U(l),\qquad
    F(x)=\sum_l K_l\big(U(x)-U(x-l)\big).
$$
则 $\widehat K(p)-\widehat K(0)=M(p)$，$\widehat F=-h M$。由[对角测试第二节](../../../ising-to-o-n/work/phase-diagram/diagonal.md#二未截断的核)，$|K_l|\le C\langle l\rangle^{-5}$，且 $K$ 偶。因此
$$
       |M(p)|\le C |p|^2\log(2+1/|p|),\qquad
       |F(x)|\le C\langle x\rangle^{-3}\log(2+|x|).                  \tag{3}
$$
第一式按 $|l|\le1/|p|$ 分开用二阶差。第二式对 $|l|\le|x|/2$ 用格林核的二阶差分，余下用 $|U(y)|\le C/\langle y\rangle$ 直接求和。故 $h^2 M$ 可积。

另有 $M(p)>0$ 对 $p\ne0$ 成立。固定另外两个坐标，$h$ 在每个圆周变量上关于零偶对称，且在 $(0,\pi)$ 严格递减。因此 $h*h$ 在每个圆周变量上也有此性质。可沿该坐标作一维卷积，再积余下两变量。一维上用层蛋糕分解，中心圆弧与移动圆弧的交长随圆心距非增，且对任意两个不同距离都有一开集的弧长给出严格下降。截面奇异的参数仅在零测集。于是 $P_1$ 在每个坐标上严格递增，改用 $\sup P_1-P_1$ 与 $h$ 按同法作卷积即可得严格性。这也给出 $\sigma>0$。

## 全格上的局部主项

以下只需对 $N$ 充分大证明。记 $L=\log(2N)$，$b=\beta/N$，$G=U/b$。置
$$
     A_{pq}=N\operatorname{Cov}(C_{0a},C_{pq}),\qquad
     V_p=(\mathbf1_{p=0}+\mathbf1_{p=a})g(a)+b\sum_{l\sim p}A_{pl}.
$$
这里包括 $a=0$。由[局部方程的推导](../../../ising-to-o-n/work/phase-diagram/leg.md#二允许插入长边的局部方程)，不除以 $g(a)$ 并保留两端，有
$$
 \begin{aligned}
      \beta\mathcal L g(a)&=N\mathbf1_{a=0}+(2-\delta)g(a)-V_0,\\
      b\mathcal L_p A_{pq}
         &=\mathbf1_{p=0}g(q-a)+\mathbf1_{p=a}g(q)
                       -V_p g(p-q)+O(N^{-1}).
 \end{aligned}                                                       \tag{4}
$$
第二式的误差一致于所有位置，因为 $|A|,|V|\le C$，三点积累积量由[全阶界](cumulant.md#结论)为 $O(N^{-2})$。$a=0$ 时 $A=0,\ V_0=2$，两式直接成立。

在第二式以 $T^0$、半径 $r_0=\lfloor\sqrt N\rfloor$ 测试。由[多对数窗口 (1)](mass.md#结论)，
$$
     \|g-G\|_\infty+|2-\delta-D^*_0|\le C L^{30}/N,
            \qquad D^*_0=\sum_l bK_l .
$$
后一恒等式是 $\widehat{D^*}=2 b P_1 h$ 的零次系数。故由[测试的行和与分部](../../../ising-to-o-n/work/phase-diagram/diagonal.md#一结论)得
$$
     V_0=2\sum_q \big(\Phi_{0q}G(q-a)+\Phi_{aq}G(q)\big)
                           +O(L^{30}/\sqrt N).
$$
这里 $T^0$ 在源项已还原为未截断的 $2\Phi$，单行绝对误差为 $O(r_0^{-2})$，包括整行在支撑外的情形。左端分部花费 $O(r_0^{-1})$，测试后其余误差至多 $C r_0 L^{30}/N$。

记 $H_6$ 为 $b(\mathcal L_p+\mathcal L_q)$ 的六维格林核。由[未截断核公式](../../../ising-to-o-n/work/phase-diagram/diagonal.md#二未截断的核)，
$\Phi_{pq}=b^2\sum_l p^1_l H_6(p-l,q-l)$。而
$$
 \sum_q \big[H_6(-l,q-l)G(q-a)+H_6(a-l,q-l)G(q)\big]
                          = G(l)G(a-l).
$$
这是两个动量上的恒等式
$(\widehat G(u)+\widehat G(v))/(b(\lambda(u)+\lambda(v)))=\widehat G(u)\widehat G(v)$。也可用两条独立游走的积分时间谁先结束来分割乘积。求和可绝对换序，因 $p^1$ 可和且该乘积有界。代入 (4) 得到全格一致估计
$$
       |\beta\mathcal Lg(a)-N\mathbf1_{a=0}-F(a)|
                                      \le C L^{30}/\sqrt N .          \tag{5}
$$
只用此式会在返回零频时损失太大。下一步要在远处另用[作差后的界](difference.md#结论)。

## 逆 Laplace 与两端误差

取
$$
          t=N^{-2-1/360},\qquad U_t=(\mathcal L+t)^{-1},\qquad
          R=N^{1/10},\qquad H_0=N^{51/100}.
$$
此节 $*$ 表示格点卷积。令 $e=\beta\mathcal Lg-N\mathbf1_0-F$。有 $0\le U_t(x)\le C/\langle x\rangle$ 且 $\sum U_t=1/t$。证明
$$
                  \|U_t*e\|_\infty\le C N^{-1/1000}.                 \tag{6}
$$
在 $Q_R$ 内用 (5)，任一平移下核的和至多 $C R^2$，故费用至多 $C R^2 L^{30}/\sqrt N$。外部的 $F$ 用 (3) 逐二进环带，总计 $C\log(2R)/R$。对 $\beta\mathcal Lg$ 用[远点作差界 (1)](difference.md#结论)。在 $R<|a|_\infty\le H_0$ 上，$g(a)\le C/\langle a\rangle$，故带 $\langle a\rangle^{-2}$ 的项总计 $C L^{70}/R$。对 $|a|_\infty>H_0$，此系数已小于 $N^{-1-1/240}$。所以余下只须支付
$$
      C L^{70} N^{-1-1/240}\|U_t*g\|_\infty +C N^{-18}/t .
$$

由零动量原子、红外界以及[多对数窗口](mass.md#结论)，
$$
  \|U_t*(g-m_*^2)\|_\infty
       \le \int\frac{h(p)}{b(\lambda(p)+t)}\,dp\le C t^{-1/2},
       \qquad
  \frac{m_*^2}t\le C L^{30}N^{1+1/360}.
$$
因此上述余项至多 $C L^{100} N^{-1/720}+C N^{-18}/t$，得到 (6)。

最后，由 (3) 在动量上直接积分，
$$
  \|U_t-U\|_\infty\le C\sqrt t,\qquad
  \|U_t*F+J\|_\infty\le C\sqrt t\log(2/t).
$$
第二式的误差积分为 $\int h^2|M| t/(\lambda+t)$。对 $e$ 的定义作用 $U_t$，保留常数原子，得
$$
 \beta(g-m_*^2)=N U_t+U_t*F+U_t*e+\beta t U_t*(g-m_*^2).
$$
末项至多 $C N\sqrt t$，于是 (6) 给出 (1)。

在 (1) 取 $x=0$ 得到 (2) 第一式。由[入口已有结论](../../input/README.md#哪些温度必须分清)，$\beta_*$ 和任一有序集边界都在 $\mathcal D_N$，且 $m_*=0$。红外界保证 $\beta>NG_0$ 时必有序，因而所有这些点均满足 (1) 的上限。代入即得全部阈值结论。

## 与已有展开的关系

本页的常数本身有先例。[Campostrini、Pelissetto、Rossi、Vicari，式 (66)–(68)](https://arxiv.org/pdf/hep-lat/9506002#page=14) 的逆温度是本页的 $\beta/N$。以本文记号，他们的 $\Delta^{(0)}=2P_1$，系数 $b_1=-\sigma$，文中报告的数值约为 $-0.117$。比较时先把 $M$ 中的 $h(q-p)$ 换成 $[h(q-p)+h(q+p)]/2$。此时可绝对换序，因为在 $|q|>2|p|$ 区域括号内的二阶差为 $O(|p|^2/|q|^4)$，而 $P_1(q)=O(|q|)$，在余下区域直接对 $q$ 积分得到 $O(|p|^2)$。再乘 $h(p)^2$ 均可积。

本文没有用该文的展开假定，也未得到其写出的下一阶余量。本页推导的内容是把这一系数与由偶周期磁化率、无限体积磁化定义的各个阈值同时联系起来，并对混入有序点的整个参数范围和全部空间位移给出 (1) 的误差。
