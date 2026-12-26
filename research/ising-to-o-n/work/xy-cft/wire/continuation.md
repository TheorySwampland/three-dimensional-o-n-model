# 一枚任意弱的端点在正场中的余程

**研究推导，待复核。** 三维最近邻临界自由 XY，假设[非零全格距磁极限 W](../normalization.md)，记
$$
   g_s=a_s^2=\langle z_0\bar z_{s e_1}\rangle_\infty,\quad
   b_s^2=\langle z_0^2\bar z_{s e_1}^2\rangle_\infty,\qquad
                              \Gamma_s=s^3b_s .
$$
沿用[任一小窗](front.md#任一小窗)及[实际横路](../arm/vacuum.md#记号与抽路)的记号。考虑边长 $s$ 的体格块 $Q$，$f$ 为均匀概率。$Q$ 在 $Q_{\lfloor N/100\rfloor}$ 内，$s\le N/1000$，所有纵场 $h\ge0$ 在 $Q_N$ 外。有限自由子图及逐点振幅允许任意削弱，只须在 $Q$ 的 $Ls$ 邻域内保持完整，$L$ 是充分大的固定常数。记
$$
      w=W_{\lfloor N/8\rfloor}\le\epsilon_0 a_s,\quad
      U_i=\langle z_i^2\rangle_h,\quad
      K(i,j)=\langle Y_i Y_j\rangle_h,\quad m_i=K(i,h).
$$
$\epsilon_0$ 固定充分小。此处只假定在 $Q$ 中有一、二荷下界
$$
                      m_i\ge c a_s\quad(i\in Q),\qquad \sum_{i\in Q}f_i U_i\ge c b_s .            \tag{A}
$$
由[任意外场的比较 (1)](../amplitude/face.md#任意外场的六个半空间与二荷上界)，对应上界成立。两常数不要求接近。

给任意非负端权 $y$，$m_y>0$，以 $\mathbb E_*$ 表实色横向路 $\mu_{yh,h}$ 除以其真实质量 $m_y$ 后的期望。令
$$
       J=\frac{K(y,f)}{a_s m_y},\qquad
       D=\sum_{i\in Q} T_i,\qquad Z=D/\Gamma_s .
$$
$T_i$ 为这条路在 $i$ 消耗的绝对时间。则对每个固定 $0<\rho<1$，
$$
 \boxed{\begin{aligned}
      &J\le C,\qquad
              c'J\le\mathbb E_* Z\le C_\rho J^\rho,\\
      &\mathbb E_*\min(1,Z)\ge c'J^2 .
 \end{aligned}}                                                       \tag{1}
$$
没有要求 $y$ 的实际响应达到幂下界。特别 $J\gtrsim1$ 保证以正概率在窗内有 $\Gamma_s$ 量级的时间，而 $J\to0$ 时连时间均值也趋零。第一行上界及 $J\le C$ 不要求 (A) 中的二荷下界。

## 用真实横向核换一次端

$J\le C$ 由[横向极大值 (1)](../antibubble/maximum.md#比值不等式)和全格二点在 $Q$ 的行和界 $K(i,f)\lesssim g_s$ 得到。记 $G^0$ 为当前图撤场后的单分量核。由[横向下界 (1)](../arm/vacuum.md#记号与抽路)，
$$
          G^0(y,f)\le K(y,f)+m_y m_f/2\lesssim a_s m_y .             \tag{2}
$$
局部留盒和 $\epsilon_0$ 足够小还给 $K(i,f)\gtrsim g_s$ 和 $K(i,y)\gtrsim K(f,y)$ 于整个 $Q$，见[真实外端](../arm/transfer.md#真实外端)。

写 $B_i(u,v)=\frac12\int T_i d\mu_{uv,h}$。由[中间端换位 (3)](../amplitude/face.md#通过一个中间端换位)和[换腿 (1)](../arm/transfer.md#有限图的换腿)，
$$
 \frac{U_i K(i,y)}{2m_i}
     \le B_i(y,h)
     \le \frac{2m_i}{K(i,f)} B_i(y,f)
                     +\frac{2K(i,y)}{K(i,f)} B_i(f,h).              \tag{3}
$$
其中 $B_i(f,h)\lesssim w b_s$。确实按距 $i$ 的二进档，普通点 $j$ 到 $i$ 距离为 $r$ 的项由[一枚带场普通腿 (1)、(4)](../amplitude/face.md#通过一个中间端换位)付 $C w b_r$，同点直接用 $B_i(j,h)\le K(i,j)m_i$。因 $b_r/b_s\lesssim(s/r)^{\rho'}$ 可取 $\rho'<3$，按 $f$ 平均即得。

取充分大的固定整数 $k$。按[完整小窗到任意弱端](../arm/weak.md#完整小窗到任意弱端的实际步数相对矩)，并只在高阶中逐路撤场，
$$
           \int D^k\, d\mu_{yf,h}\lesssim_k\Gamma_s^k G^0(y,f).
$$
确实绝对时间至多是该窗内起步数加一。撤场仍保留窗外的实际图。Hölder 和 (2) 给
$$
       \sum_{i\in Q}B_i(y,f)\lesssim_k
           \Gamma_s K(y,f)^{1-1/k}G^0(y,f)^{1/k}
            \lesssim_k \Gamma_s a_s m_y J^{1-1/k}.
$$
对 (3) 求和，下界中用 $K(i,y)\gtrsim K(f,y)$，得 (1) 第一行。若不要求 $J$ 有界，则不使用 (A) 的任一项，同样给出 $\mathbb E_* Z\lesssim_\rho J^\rho(1+J)^{1-\rho}$。这里用的是实色两腿的三角比较。若先把 $B_i(y,h)$ 换成带场复三点，接到场的 $y$ 腿会引入一个在 $J$ 很小时不能丢掉的项。

## 一次截断仍保留严格下界

按[有场的时间衰减 (1)](../arm/damping.md#有场的随机削弱)，在 $Q$ 内以速率表 $\mathbf1_Q/\Gamma_s$ 运行删路过程 $t$ 时间。用上标 $t$ 读当前图，平方振幅只减。对每个 $i\in Q$ 有
$$
        0\le \mathbb E(U_i-U_i^t)\le C t b_s .                       \tag{4}
$$
事实上 $U_i=B_i(h,h)$，右侧所需的差至多
$$
            \frac{t}{2\Gamma_s}
                        \sum_{j\in Q}\int T_iT_j\, d\mu_{hh,h} .
$$
同点用 $T_i^2\le T_i$。异点用[两次计时 (2)](../antibubble/remote.md#一条实色路)的有限图配对，右侧积分至多
$2\langle\sin(2\theta_i)\sin(2\theta_j)\rangle_h$
再至多为 $\langle z_i^2\bar z_j^2\rangle_h$，由[内区二荷 (1)](../amplitude/interior.md)至多为 $C b_{|i-j|_\infty}^2$。此处两点保留单位振幅，配对可用于初图的任意外部削弱。由[严格上界 $D_2<3/2$](../endpoint/coincidence.md)，这一行和至多 $Cs^3 b_s^2$，即得 (4)。

时间衰减和上一节的 $k=2$ 式还有
$$
     0\le K(y,f)-\mathbb E K^t(y,f)
        \le C t G^0(y,f).
$$
每个 $K(y,i)-\mathbb E K^t(y,i)$ 亦非负。逐份有 $K^t(y,i)\le G^0(y,i)$，因此无需假定 $K^t$ 随删路单调，即有
$$
 \begin{aligned}
 \sum_{i\in Q}f_i\,\mathbb E[U_i^t K^t(y,i)]
 &\ge \sum_{i\in Q} f_i U_i K(y,i)-C b_s t G^0(y,f)
        -\sum_{i\in Q} f_i G^0(y,i)\,\mathbb E(U_i-U_i^t)\\
 &\ge b_s a_s m_y(cJ-C t).
 \end{aligned}
$$
在每份图上再用 (3) 的下界，分母 $m_i^t\le w$，为零时对应的 $U_i^t$ 也为零。结合时间衰减得到
$$
        \mathbb E_*[Z e^{-tZ}]
              =\frac{2\sum_{i\in Q}\mathbb E B_i^t(y,h)}
                         {\Gamma_s m_y}
              \ge c_1J-C_1t .
$$
从零积分至 $c_2J\le1$，$c_2$ 固定充分小。由 $1-e^{-c_2JZ}\le\min(1,Z)$ 得到所述下界。

## 一层中任选前段和前方体窗

取[全正边界高纪录上的体积场](front.md#体积场只需纪录上的一侧界)，仍用该文 $R,w,s,\tau,J_0,T,u,v$ 的记号。令 $s'=\lfloor c_* s\rfloor$，固定 $c_*>0$ 充分小。在一条预定中径的 $s$ 厚方环上预选 $O(J_0^2)$ 座边长 $s'$ 的体窗 $Q$，它们都可以落在方环的 $O(s)$ 邻域中。对任一从 $v$ 出发的到达步，令 $y$ 为活端，$p$ 为当时的余振幅。在上述诸窗中可选任一其 $Ls'$ 邻域仍完整的窗。把**当前图从 $y$ 到全部 $h$** 的路按该图的 $m_y^p$ 归一，记该图的平均时间为
$$
          Z(p,y;Q)=\frac{\int D_Q\, d\mu^p_{yh,h}}
                                 {m_y^p\Gamma_{s'}} .
$$
在原来的 $\pi/T$ 下，对每个 $0<\rho<1$ 和 $0<t\le1$，有
$$
       \Pr\{\max_{p,y,Q} Z(p,y;Q)>t\}
                         \le \frac{C_\rho t^{-1/\rho}}{\tau J_0}.    \tag{5}
$$
最大值可在整条贯穿读完后选。给 $Q$ 取中心，$N$ 取 $R$ 的小固定倍。由纪录、$a_{s'}\asymp w$ 和 $c_*$ 的选取，均满足本文对 $W_{\lfloor N/8\rfloor}$ 的要求。使用不带 (A) 的上界，若所问均值超过 $t$，必有
$$
                       K^p(y,f_Q)/m_y^p\gtrsim_\rho w t^{1/\rho}.
$$
逐窗使用[任一到达的换腿 (1)](front.md#任一小窗)，右侧费用至多 $C_\rho t^{-1/\rho}$，因 $K(v,f_Q)\le m_{f_Q}\lesssim w$。对窗求和再除 $T\gtrsim \tau J_0^3$，即 (5)。倒读时同样成立。

在这些尚未受损的窗内，(A) 也以概率趋一对所有前段同时成立。未读图上有 $m_i\ge w$，$U_i\gtrsim b_{s'}$，后者由扩大到 $Q_R(i)$ 及[全正边界的二荷校准](../arm/calibrate.md#结论)得到。由[逐个标签的费用 (1)](marker.md#逐个标签的费用)，任一时刻、任一窗把这两项的窗平均降到各自原值的一半以下的概率至多为 $C J_0^2/T$。对保持完整邻域的窗，由[带场单点下界](../arm/transfer.md#真实外端)取观测端 $h$，窗平均下界给出所有 $m_i^p$ 的下界。于是 (1) 的截断反向也可用。

(5) 控制的是换成全场终点时的条件平均时间。在指定终点份额也大于某个正常数的前段，把续路再限到该份额只损相应常数。这里还缺未来必须穿过一座完整窗时，迫使某一次这样的平均时间不小的估计。
