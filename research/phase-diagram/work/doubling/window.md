# 到固定倍根号宽度的荷与第一荷模长

研究推导，待复核。沿用[首能量的温度响应](response.md)的三维最近邻单位球面，任意 $2\le N<\infty$，给定有序紧区间 $J$，$L$ 沿全部偶数，$B=L^2$。用 $u_q=c_q/L=q(q+N-2)/L$，$d=(N-1)/2$，$f=1/(2\rho)$，$D=\partial_\beta$。以下消去 $q\le L^{1/2-\delta}$ 中的幂次损失。核心是利用**真实热迹**抑制一段荷中发生的正负抵消。

## 结论

对[解析插值](symbol.md#结论)的 $\Xi_L(\beta,u)$，每个固定 $k\ge0$ 都有 $\nu,b>0$，使得
$$
        \boxed{\qquad
          \sup_{\beta\in J,\, |u|\le\nu}
          |D^k(\Xi_L(\beta,u)-f(\beta)u)|
                           \le C_{J,k} L^{-b}|u| .
        \qquad}                                                      \tag{1}
$$
$u$ 允许复数，$\beta$ 取实值。特别可取固定 $\epsilon>0$，在整个 $1\le q\le\epsilon\sqrt L$ 上，
$$
 \boxed{\begin{aligned}
       D^k(B E_q/c_q)&=D^k f+O(L^{-b}),\\
       D^k\big[B(E_{q+1}-2E_q+E_{q-1})\big]
                         &=2D^k f+O(L^{-b}).
 \end{aligned}}                                                      \tag{2}
$$
在第一荷问题上还可消去共同一次项，得到
$$
        D^k\left(E_2-\frac{2N}{N-1}E_1\right)=O(L^{-3-b}).
                                                                      \tag{3}
$$
这里和后文 $b$ 必要时减小到小于一。因此对[交替的自旋层与高斯层](pulse.md#结论)有
$$
 \boxed{\begin{aligned}
      \mathbb E(G_s-G_z)^2+\mathbb E|F_s-F_z|^4&\le C L^{-3-b},\\
      \mathbb E(G_s-1)^2+\mathbb E(G_z-1)^2&\le C L^{-2-b}.
 \end{aligned}}                                                      \tag{4}
$$
这些界尚不足以在[真实变温式 (1)](pulse.md#结论)中除以 $E_1$ 后控制协方差的负部。

## 由幂次长宽比先确定真空导数

以下使用先前较小范围的[变温式 (1)](response.md#结论)。对给定固定 $k$，可取 $r=\lceil L^\theta\rceil$，$\theta>0$ 充分小，使[压强微分](scale.md#结论)适用于所需阶数。令
$$
     C_L=L\log\lambda-L^3 p,\qquad
     \Theta(r)=\operatorname{Tr}P^{rL},\qquad
     \Theta^*(r)=\sum_{q\ge0}h_q e^{-r f u_q}.
$$
在 $q\le L^{1/2-\theta/4}$ 的范围内，$rLE_q$ 和 $r f u_q$ 到 $k$ 阶温度导数的差均为 $O(r u_q L^{-b_1})$，$b_1>0$。两边取指数归一后，$r u_q$ 的各固定阶矩都有统一界。对数配分在各阶的差可按[低阶项的比较](response.md#实际温度微分)逐项得到。余下的荷及非首副本由该文 (4) 以任意负幂去掉。因此对 $0\le i\le k$，
$$
              D^i\log\Theta(r)
                =D^i[d\log(\rho L/r)-\log c_N]+O(L^{-b_2}),
$$
用 $\Theta^*(r)$ 的[积分估计 (5)](response.md#时间长度的有限个取值)，其中 $b_2>0$ 可减小。由 $D_{L,r}=r C_L+\log\Theta(r)$ 和[压强式 (1)](scale.md#结论)，
$$
                 D^i(C_L-d c_*)=O(L^{-b_2}/r).                       \tag{5}
$$

现改取整数 $r$ 在 $A_1\log L$ 和 $A_2\log L$ 之间，其中常数 $A_2>A_1\ge1$ 可按需取大，始终不随 $L$ 改变。再用 (5)、[压强式 (1)](scale.md#结论)、$B_r=O(e^{-2\pi r})$ 和同一 Riemann 和，于是对某个 $b_3>0$，
$$
            \big|D^i\{L^{-d}(\Theta(r)-\Theta^*(r))\}\big|
                                     \le C L^{-b_3},\qquad i\le k .   \tag{6}
$$
指数 $b_3$ 可先选定，常数再随 $A_1,A_2$ 变化。

## 保留固定的一个角频率区间

在[解析插值 (1)](symbol.md#结论)的圆盘内取充分小的固定 $v>0$。对所有 $u_q\le v$ 都有 $LE_q=\Xi_L(u_q)$，并且在整个 $0\le u\le v$，
$$
                 c\le \partial_u\Xi_L(u)\le C.                      \tag{7}
$$
这是 $b_{1,L}\to f>0$ 及其余系数的统一几何界，常数不依赖 $v$。将 $A_1$ 取为 $A/v$，$A$ 按 $k,J$ 选得充分大。则 (6) 中可把 $\Theta,\Theta^*$ 换成
$$
          \sum_{u_q\le v} h_q e^{-r\Xi_L(u_q)},\qquad
          \sum_{u_q\le v} h_q e^{-r f u_q}
$$
而保留严格正的幂次。具体地，在稍大有序紧区间上，实际迹中补空间和其余荷的能量均至少为 $c v/L$，分别用[一致隙](cap.md#只需补空间的谱隙下界)和[全荷下界](../../../ising-to-o-n/work/phase-diagram/flux.md#二顶部凸性与下界)。留 $L$ 步取迹，零阶误差乘 $L^{-d}$ 后至多 $C e^{-c (r-1)v}$。任意预先固定阶的导数均有多项式粗界，指数不依赖 $v$，用[热迹差的插值](response.md#时间长度的有限个取值)中的同一有限图界和 $\Theta(r)\le\Theta(1)=O(L^d)$。先按 $k$ 取高阶，再以 $A$ 支付粗界即可。参照和的尾直接求和。

令 $g(u)=D^k(\Xi_L(u)-fu)$。按 $k$ 归纳，取 $v$ 也落在已完成的所有低阶的区间内。由上段，对某个 $b_4>0$，
$$
       \left|L^{-d}\sum_{u_q\le v} h_q\, g(u_q)
                                  \int e^{-r H_t(u_q)}\,d\pi(t)\right|
                             \le C L^{-b_4}.                         \tag{8}
$$
对 $k=0$，$\pi$ 为 $[0,1]$ 上的均匀概率，$H_t=(1-t)fu+t\Xi_L(u)$，由两指数之差积分并除以 $r$ 即得。对 $k\ge1$，只取 $H_t=\Xi_L$ 一项，因为最高阶微分为 $-r(D^k\Xi_L)e^{-r\Xi_L}$，其余项以及交换两指数所用的差只含低阶 $g_i$。这些误差由归纳界乘固定次 $\log L$ 控制。固定 $k,J$ 后，$b_4$ 可先于 $v$ 取定。所有 $H_t$ 递增，导数有 (7) 的同一类界，且在 $g$ 的每个零点上，$H_t$ 的值不依赖 $t$。

## 由有限次变号恢复局部界

在某个固定复圆盘 $|u|\le a_0$ 有 $|g(u)|\le C L^M$，$M$ 只依赖 $k$，由[复温度粗界 (2)](symbol.md#结论)得到。令 $b_5=b_4/4$。我们先在一个足够小的实区间 $[0,v]$ 证明
$$
                              |g|\le L^{-b_5}.                       \tag{9}
$$
取 $0<\delta_0<1/4$ 充分小，使 $2 C A\delta_0<b_4/8$，$C$ 取 (7) 的上界，也包含 $f$。置 $s=\lceil1/v\rceil$，$r_0=\lceil(A/v)\log L\rceil$，$j_*=\lfloor\kappa_0\log L\rfloor$。先取 $\kappa_0>0$ 充分小，最后缩小 $v$。所需 $r$ 只有 $r_0+j s$，$0\le j\le j_*$，故可事先取 $A_2=(A+4)/v$。

若 (9) 失效，取 $u_*\in[0,v]$ 使 $|g(u_*)|>L^{-b_5}$。在中心 $u_*$、半径 $a_0/2$ 的圆内用 Jensen 公式，$[0,v]$ 上的实零点数至多
$$
        \frac{(M+b_5)\log L+O(1)}{\log(a_0/(2v))}
                           \le j_* ,
$$
最后一项由选择 $v$ 保证。进一步缩小 $v$，由圆盘的 Taylor 余量，$g$ 在 $[0,v]$ 上能以次数 $j_*$ 的实多项式 $P_*$ 一致逼近到 $L^{-M-b_4-10}$。这里只用 $(2v/a_0)^{j_*} C L^M$ 的界。

以 $\alpha_1,\ldots,\alpha_m$ 记 $(0,v)$ 内的变号点，不计不变号的零点，$m\le j_*$。取
$$
        Q(x)=\pm\prod_{i=1}^m (x-e^{-s H_t(\alpha_i)}).
$$
各根不依赖 $t$，可选同一个总符号使 $Q(e^{-s H_t(u)})g(u)\ge0$ 对所有 $t,u\in[0,v]$ 成立，此处 $t$ 在前述积分支撑内。系数绝对值之和至多 $2^m$。故将 (8) 依 $Q$ 的系数组合，得
$$
     L^{-d}\sum_{u_q\le v} h_q |g(u_q)|
            \int e^{-r_0 H_t(u_q)}
                         |Q(e^{-s H_t(u_q)})|\,d\pi(t)
                       \le C 2^{j_*} L^{-b_4}.                      \tag{10}
$$

说明这个非负和有足够大的下界。只用 $\delta_0 v\le u_q\le2\delta_0 v$ 的格点。其数目与 $\sqrt{\delta_0 v L}$ 可比，按 $q$ 排序，相邻 $u_q$ 的间距与区间长度除以点数可比。由 (7)，$x_q=e^{-s H_t(u_q)}$ 的间距与 $\delta_0$ 除以点数可比，关于 $t,v$ 一致。对每个 $t$，至少三分之一的这些点同时有
$$
       |P_*(u_q)|\ge \tfrac14 L^{-b_5}(\delta_0/C_0)^{j_*},
                \qquad |Q(x_q)|\ge \tfrac12(\delta_0/C_0)^m .        \tag{11}
$$
$C_0$ 不依赖 $v,\kappa_0$。事实上若至少三分之一点不满足第一式，从这些点按秩等间距取 $j_*+1$ 个，第 $i,j$ 点的距离至少 $c|i-j|\delta_0 v/j_*$。在 $[0,v]$ 上作 Lagrange 插值，绝对系数和至多 $(C/\delta_0)^{j_*}$，因为分母有 $i!(j_*-i)!$。这与 $\|P_*\|_\infty\ge L^{-b_5}/2$ 矛盾。对第二式同样取 $m+1$ 个点，只比较插值多项式的首系数，其模等于一。$m=0$ 时直接成立。两种坏点各少于三分之一即得 (11)。将 $P_*$ 换成 $g$ 至多再损失常数二。

在所用区间 $e^{-r_0 H_t(u_q)}\ge c L^{-b_4/8}$，且任意上述三分之一点的 $L^{-d}\sum h_q$ 都有依赖 $\delta_0,v$ 的正下界。对每个 $t$ 先这样求和再积分，(10) 左侧至少为
$$
              c_{\delta_0,v} L^{-b_5-b_4/8}
                                    (\delta_0/C_0)^{2j_*}.
$$
只须在取 $v$ 之前已选 $2\kappa_0\log(C_0/\delta_0)+\kappa_0\log2<b_4/4$，就与 (10) 矛盾。得到 (9)。此处不要求对不同 $t$ 取同一组好格点。

## 复圆盘与差分

即使没有变号，前面的同一次数 Taylor 逼近也在 $|u|\le v$ 成立。由 (9) 在 $[0,v]$ 等距取 $j_*+1$ 个节点插值 $P_*$，到 $|u|\le v$ 的绝对系数和至多 $C_1^{j_*}$。事先再使 $\kappa_0\log C_1<b_5/2$，就得该复圆盘内 $|g|\le C L^{-b_5/2}$。因为 $g(0)=0$，Schwarz 引理给 (1)。完成 $k$ 的归纳。

在稍小的圆盘上任意固定阶 $u$ 导数的误差仍为 $O(L^{-b})$。在 $q\le\epsilon\sqrt L$ 时 $u_{q+1}-u_q=O(L^{-1/2})$，二阶差恰为 $2/L$。故将 $E_q=L^{-1}\Xi_L(u_q)$ 代入，得 (2)。对 $q=1,2$ 展开到一次，常数项为零，组合中一次项精确抵消，故得 (3)。最后[二次无迹张量界 (4)](pulse.md#第一二荷控制模长)的方括号由 (3) 和 $E_1=O(L^{-2})$ 至多 $C L^{-3-b}$，再用 $G$ 所在不变量补空间的 $c/L$ 谱隙得到 (4)。
