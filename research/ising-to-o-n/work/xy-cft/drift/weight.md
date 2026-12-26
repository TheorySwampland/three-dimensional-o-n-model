# 超三半历史上，四点亏损与近期二荷不能同时太小

**研究推导，待复核。** 用[阈值积分](hazard.md)的三维临界自由 XY、$G,X_R,N=R^3,a=X_R/N,f,m_x,F(q),V,d$。假设固定 $0<\eta<1/2$ 及 $C$，
$$
     X_l/X_R\le C(l/R)^{3/2+\eta}\qquad(1\le l\le R).
$$
取任意 $0<\zeta<\eta$，令
$$
  b_l=\sqrt{\langle z_0^2\bar z_{l e_1}^2\rangle},\quad
  \rho=3/2+\zeta,\qquad
  B_R=\max_{1\le l\le R}(l/R)^\rho b_l,\qquad
  W_R=N B_R^2 .
$$
$b_l$ 及 $B_R$ 在全格取值。对每个
$0<\gamma<(\eta-\zeta)/(3/2-\eta)$，
$$
 \boxed{\qquad d^\gamma W_R\gtrsim 1 .\qquad}                        \tag{1}
$$
(1) 是[已有逐壳比较 (2)](../../non-gaussianity/intersection/record.md#结论)的推论，已有结论还可取 $\gamma$ 的右端点。[异窗版](../../non-gaussianity/intersection/separate.md)另可在放大窗中保住一枚未平滑二荷。这里给出一种保留**余图当前导数**的混合范数证明。$V\asymp1$，故 $d$ 也可换成方差单位下的四阶亏损。

## 一处实际平方半径的导数

设 $H_{xb}(y)=\langle z_x z_b \bar z_y^2\rangle$ 用全格。对任意有限子图的 $0<q\le1$，有
$$
         0\le \partial_{q_y} F_{xb}(q)\lesssim H_{xb}(y) .           \tag{2}
$$
这是[单点导数 (2)](../../non-gaussianity/intersection/response.md#单点导数)。可直接用[普通桥的单点换向及副本矩 (6)](../../large-charge/twotrail.md#单点次数与访问概率)。为说明 $q_y$ 很小时的一致性，在每一给定步列的表示 (3) 中，把耦合和两外腿的半径合成 $\prod_i q_i^{h_i}$，其中 $h_i$ 为该步列到达次数。真空比 $Z(qt)/Z(q)$ 在每个 $q_i$ 上不增，这是对各相接边微分并用 Ginibre。故导数不超过按 $h_y/q_y$ 加权的普通桥质量，微分与求和可交换，因为固定有限图上有逐点阶乘分母。由单访换向，此上界至多
$$
        C q_y^{-1}\sqrt{q_x q_b}\,
                  \langle e^{\mathrm i(\theta_x+\theta_b-2\theta_y)}
                                        \rangle_q .
$$
若 $y$ 不等于两外端，分子的流展开在 $y$ 至少含两个关联半边，故有因子 $q_y$。若与其中之一重合，外腿因子补足到 $q_y$，两外端都在 $y$ 时也成立。把 $q_y$ 提走后以正系数把该点恢复为一，配分函数比至多 $e^{6\beta_\chi}$，最后用 Ginibre 将其余位置恢复至全格，即证 (2)。

## 两个空间指数

在 $Q_{LR}$ 内任取 $y$，对 $x\in Q_R$，用[全尺度一访 (2)–(3)](../virial/charge.md#所有尺度)及 (2) 有
$$
 \begin{aligned}
     B_x:=\partial_{q_y}m_x(q)&\lesssim H_{xf}(y)
      \lesssim \sqrt a\, B_R
              \left(\frac R{1+|x-y|_\infty}\right)^\rho ,\\
                 H_{ff}(y)&\lesssim B_R .
 \end{aligned}                                                       \tag{3}
$$
具体地，普通无限臂的一访 $P(x-y)$ 至多为 $C B_R[R/(1+|x-y|_\infty)]^\rho$，而普通二点有对应的 $a,\,3/2-\eta$ 界。按 $f$ 求和后两者分别至多为 $C B_R/\sqrt a$ 和 $C\sqrt a$。这些估计含重合点，在 (2) 中也可先按 $f$ 求和。

取
$$
     2<p<3/(3/2-\eta),\qquad
     p/(p-1)<s<3/\rho,\qquad
     \gamma=p(1-1/s)-1,\qquad \alpha=\gamma/(1+\gamma).
$$
所有题设 $\gamma$ 均可取到。按[阈值积分 (5)–(6)](hazard.md#逆响应比的行界)用 $A,u_x,\sigma$。沿实际时间令 $y=I_t$，对 $t<\sigma$，有
$$
 \begin{aligned}
      \sum_{x\in A}u_x B_x
      &\le \|u\|_{\ell^p(A)}
             \|B\|_{\ell^s(A)}^{1-\alpha}
                         \|B\|_{\ell^1(A)}^\alpha\\
      &\lesssim (N^{1/p}\sqrt a)
             (N^{1/s}\sqrt a B_R)^{1-\alpha}
             \left(N\sqrt a\,\partial_{q_y}F_{ff}(q)\right)^\alpha\\
      &=N a\, B_R^{1-\alpha}
                     \left(\partial_{q_y}F_{ff}(q)\right)^\alpha .
 \end{aligned}                                                       \tag{4}
$$
这里 $\|B\|$ 指 $x\mapsto B_x$ 的范数，以 (3) 及 $\rho s<3$ 求和。

对 (4) 用普通桥 $\mu_{ff}$ 与实际时间一起积分。左侧至少为 $c N a$，因为 (6) 中各 $x$ 的测试始终有 $x\in A$。右侧用 Hölder，$\partial_{q_y}F_{ff}$ 积分为至多 $d$，而
$$
   \int d\mu_{ff}\int_{t<\sigma}dt
         \le\frac12\sum_{y\in Q_{LR}} H_{ff}(y)\lesssim N B_R
$$
由[一次时间切口](../../non-gaussianity/interior/damping.md#二点和一访)及 (3)。因此
$1\lesssim d^\alpha(N B_R^2)^{1-\alpha}$，即得 (1)。

若沿一列有更宽的二荷历史使 $B_R\lesssim b_R$，那么 (1) 的 $W_R$ 就可直接换成 $R^3 b_R^2$。仅由普通历史经[两向传递 (1)](../winding/record.md)得到的二荷指数通常不够小。

## 只看实际余图

沿同一条桥在首次离盒前定义
$$
   J_s=\frac1{N^{1/s}\sqrt a}
       \int d\mu_{ff}\int_{t<\sigma}
         \left(\sum_{x\in A}(\partial_{q_{I_t}}m_x(q))^s\right)^{1/s}
                                                   \,dt .
$$
只用 (4) 的首行及 $\|u\|_p$ 上界，第二次 Hölder 的一项改为 $J_s$，就有
$$
 \boxed{\qquad d^\gamma J_s\gtrsim1,\qquad
 J_s\lesssim \min\left\{W_R,\
       \int d\mu_{ff}\int_{t<\sigma}
                   \left(\frac{m_{I_t}(q)}{q_{I_t}}\right)^2dt
                      \right\} .\qquad}                            \tag{5}
$$
确实 $N^{1/p}\sqrt a(N^{1/s}\sqrt a)^{1-\alpha}(N\sqrt a)^\alpha=N a$。第一种上界由 (3) 及实际总时间的一阶矩。第二种用[当前半径导数 (3)](hazard.md#沿步列的两个非负微分)及 (5) 型行界把 $u$ 用于 $s$ 次矩，此处可要求 $s\le p$。若 $s>p$，只要另有 $s(3/2-\eta)<3$，仍有相同行界，题设 $s<3/\rho$ 保证这一点。

在本式中两种上界还可以**逐步选择**。例如任取 $\epsilon>0$，当前 $m_{I_t}(q)/q_{I_t}\le\epsilon\sqrt{B_R}$ 时，用第二种上界并按时间一阶矩求和，总成本至多 $C\epsilon^2 W_R$。统一取较小值再切开，得到
$$
       J_s\lesssim\sum_{y\in Q_{LR}}\int
                m_y(q^*)\min\left\{B_R,\
                   \left(\frac{m_y(q^*)}{q_y^*}\right)^2\right\}
                                                        d\mu_{fy}.
                                                                    \tag{6}
$$
这个量比未截断的末表三次矩要求低。尚未给出 (6) 右侧在 $W_R\to\infty$ 时的一致常数界。
