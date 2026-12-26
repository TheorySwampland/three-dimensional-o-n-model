# 磁上指数二会使一条普通桥的末图放大某些带号窗

**研究推导，待复核。** 取三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取周期热力学极限。记 $X_R$ 为普通盒和、$x=\limsup\log_R X_R$。下文不给磁红外振幅加正下界，也不用 W。只要求 $x=2$，尤其允许二荷上指数 $p\le3/2$。

## 一张确定窗与一条普通桥

沿用[事后选窗](response.md)中的 $G,g_R,b_R$。固定一枚非零非负光滑紧支窗，在 $R$ 尺度采样，用一根 $X=\sqrt2s^1$ 的标准差归一成 $F$，记
$$
             d_R=1-\langle X_F^4\rangle/3 .
$$
每个固定 $R$ 先在充分大的有限偶周期图上，按该图方差单位抽一条 $F\to F$ 普通桥。令 $q=\mathbf1-T$，$T$ 为整桥的实际时间，$G_q$ 为末图按实际半径的磁核。写
$$
          U_i=G_q(i,F),\qquad
          \mathcal D_J(U)=\sum_{\{i,j\}\subset J,\ i\sim j}
                                            |U_i-U_j|^2 .
$$
边只计一次。以下有限图内各式以该图初始单位计算，$R$ 固定时各确定性初值可取任意精度逼近热力学极限。

若 $x=2$，则对每个 $0<\xi<3/19$，存在无穷二进尺度列，沿此列普通磁核在自身单位有牛顿极限，$d_R\to0$。有常数 $c>0$、固定比例小盒 $J\subset\{F>0\}$，使以热力学下极限至少为 $c$ 的桥概率，同时有
$$
 \boxed{\begin{aligned}
     \mathcal D_J(U)&\ge c\,R g_R\, d_R^{-\xi},\\
     \sup_{\substack{a\ne0,\ \operatorname{supp}a\subset J\\
                        \sum_i a_i=0}}
             \frac{G_q(a,a)}{G(a,a)} &\ge c\,d_R^{-\xi}.
 \end{aligned}}                                                     \tag{1}
$$
第二行的分母在初图计算。事实上可在同一事件上给出显式实窗 $a$，满足
$$
      G(a,a)\lesssim d_R^\xi,\qquad
      G(a,F)=o(1),\qquad G_q(a,F)\ge c .                             \tag{2}
$$
这是一对自适应的正窗之差，正负端间只需移动 $o(R)$。取 $\xi$ 足够接近但小于 $3/19$ 即可覆盖所有较小正数。取 $J$ 时先固定一座位于原窗正集的实心盒，再按 $R$ 放大。

所以要排除 $x=2$，足够在下面所用的共同纪录上证明 $\mathcal D_J(U)/(R g_R)$ 或第二行的上确界依概率紧。这里只需一个固定磁窗以及它内部的一座小盒。两种上界都尚未取得。逐点看 $G_q$ 的平均或只检验非负窗，均没有直接给出这项紧性。

## 选择同时受控的尺度

取 $19/11<\rho<2$ 和充分小的 $\eta>0$。可令所选尺度列同时满足
$$
 \begin{aligned}
       b_h&\lesssim (R/h)^\rho b_R,\\
       g_h&\lesssim (R/h)^{1+\eta}g_R
                      \qquad(1\le h\le R).
 \end{aligned}                                                       \tag{3}
$$
确实沿 $X_{2^n}=2^{2n-o(n)}$ 的一列 $n$，由[纪录计数 (2)](count.md#在同一批磁尺度上计数)，每段 $[0,n]$ 可选正比例的 $R=2^j$ 满足首行和[相对平坦性](slice.md#判据)。写 $k_R=\kappa(1/R)$ 如该判据，$k_R\asymp X_R/R^2$ 且不增。令 $u_j=\eta j+\log_2 k_{2^j}$。$u_n-u_0=\eta n-o(n)$，且单步至多升 $\eta$，所以 $u$ 没有达到历史最大值的下标仅 $o(n)$ 个。只取剩余下标，再用平坦点的 $g_R\asymp k_R/R$ 和 $g_h\lesssim k_h/h$ 即给次行。相对平坦性直接给沿所取列的牛顿极限及 $d_R\to0$。这也表明可在上述每段中选正比例下标，不要求全部大尺度都满足 (1)。

## 原子的响应损失会在附近的平均上消失

用[内盒及时间矩 (5)–(6)](response.md#取内盒)，在 $J$ 内选留固定比例余量的盒 $I$，令
$$
         Y_i=\frac{\mathbf1_I(i)T_i}{R^3 b_R\sqrt{g_R}},
                 \qquad Y^{(l)}=Y*\operatorname{Unif}(Q_l).
$$
记 $m_i=G(i,F)$，各点 $m_i\asymp\sqrt{g_R}$ 于 $J$。由[一次标记 (2)](response.md#一次标记的严格损失)以及 $Y\cdot m$ 的一阶下界与二阶上界，有 $c_0>0$，使
$$
           \Pr\{Y\cdot(m-U)>3c_0\}>3c_0 .                         \tag{4}
$$
确实期望有正下界，正部至多为 $Y\cdot m$，可直接作 Cauchy。

取 $\gamma<1/(\rho+\eta)$，接近这一上界，令 $\delta=d_R^\gamma$，$l=\lceil\delta R\rceil$。由[四阶下界 (4)](response.md#三维二荷纪录)，$d_R\gtrsim b_R\gtrsim R^{-\rho}$，故 $l\asymp\delta R$ 且 $l/R\to0$。取 $\gamma(\rho+\eta)/2<\omega<1/2$，将 $Y^{(l)}$ 和 $t=d_R^{-\omega}$ 用在[事后选窗 (1)、(9)](response.md#有限图)。因 $B,\mathbb E\Lambda^2$ 一致有界、$D_l\lesssim\delta^{-\rho-\eta}$，得到
$$
 \mathbb E\sum_i Y_i^{(l)}(m_i-U_i)_+
   \lesssim d_R^{\omega-\gamma(\rho+\eta)/2}
                     +d_R^{1-2\omega}+d_R^{1/2-\omega}=o(1).       \tag{5}
$$
由同一胞时间矩，除去概率小于 $c_0/2$，所有半径 $1\le h\le R$ 的格盒同时有
$$
       \sum_{i\in Q_h(y)}\sqrt{g_R}Y_i
                     \le C (h/R)^s,\qquad s=3-\rho-\eta>1+\eta.    \tag{6}
$$
只须在二进格胞上以充分高的固定次矩作并集界，所选次幂 $m$ 满足 $m\eta>3$。同样除去概率小于 $c_0/2$ 可要求 $G_q(F,F)$ 一致有界，因为其桥均值为 $1-d_R$，见[整行响应 (2)](../plateau/current.md#无场时的任意弱探针)。

## 同一带号窗的两种能量

令 $a=Y^{(l)}-Y$，其和为零。对满足 (6) 的每条桥，有
$$
       G(a,a)\lesssim\delta^{s-1-\eta},\qquad
       |a\cdot V|^2\lesssim \frac{\delta^{s-1}}{R g_R}
                                         \mathcal D_J(V)          \tag{7}
$$
对任意实格点函数 $V$ 成立。证明第一式时，$\sqrt{g_R}Y$ 和 $\sqrt{g_R}Y^{(l)}$ 均满足 (6)，后者是平移平均。按 (3)，距离 $h$ 档上的初图核除以 $g_R$ 至多为 $C(R/h)^{1+\eta}$，同点归入 $h=1$ 档。由[分离位置的格差](slice.md#从轴向到空间)，在 $h\ge 8 l$ 档把任一条腿平均移动至 $Q_l$ 中，误差在该界上还可乘 $C l/h$。具体地在最大坐标方向留 $c h$ 空带，先用该尺度的轴值上界再用转移谱锥，单步多付 $C/h$。所以对离差窗的一个变量求和时，近处付
$$
     C\sum_{h\le C l} (h/R)^{s-1-\eta},
$$
远处另付 $C l/h$，各自的二进和均为 $O(\delta^{s-1-\eta})$，再乘另一变量的有界总质量。此处初图是平移不变热力学极限，在有限图上固定 $R$ 后可先将所用点对近似到任意精度。

对第二式，在 $J$ 内取离散平滑截断 $\chi$，等于一于 $\operatorname{supp}a$，有 $|\nabla\chi|\lesssim R^{-1}$，支撑离盒界有固定比例余量。减去盒均值 $V_J$，由格点 Poincaré 不等式，
$$
       \mathcal D_{\mathbb Z^3}(\chi(V-V_J))\lesssim\mathcal D_J(V).
$$
可取内盒 $I$ 充分小来保证所需余量。格点 Laplace 的全格 Green 核 $P$ 在距离 $h$ 为 $O(1/h)$，单步差为 $O(1/h^2)$，例如由[截断 Green 核所用的估计](../plateau/border.md)得到。与上段相同的距离求和给 $P(a,a)\lesssim\delta^{s-1}/(R g_R)$。将 $a$ 与 $\chi(V-V_J)$ 在 $P$ 及其逆的二次型上作 Cauchy，即得 (7) 次行所需的不等式。

最后取 $\rho$ 充分接近 $19/11$，再取 $\eta$ 充分小、$\gamma$ 充分接近 $1/(\rho+\eta)$，可使 $\gamma(s-1-\eta)>\xi$。由 (7) 和初图 Cauchy，$|a\cdot m|=o(1)$。结合 (4)、(5)，在固定正概率上有 $a\cdot U\ge c_0$。这证明 (2)。在末图上用 $G_q(F,F)$ 的上界及 Cauchy 即得 (1) 次行，(7) 取 $V=U$ 即得首行。
