# 对数几率观测下的熵耗散差与放大偏移

研究推导，待复核。采用[两份偏移表](logit.md#结论)的三维最近邻模型、$N\ge5,\ m_*=0$。下面只对单对平面的第一张作比较。体积为 $n$，真实的两份偏移为 $P,Q$ 各加 $t$，按 $D$ 条件分割，分别记对数几率坐标 $z_i$ 下的密度为 $p,q$。共同资料按 $\gamma_t$ 取样。普通律条件密度记为 $m$。条件于 $D$，
$$
       w_i=d_i e^{z_i}/(1+e^{z_i}),\qquad
       a_u(z)=\log[ Z_{\rm XY}(w,u)/Z_{\rm XY}(w,0)] .
$$
这是第一张平面在固定平方半径表 $w$ 下的角增压。以 $g_n(u)$ 记原图未条件化的每点单平面增压。假设 $0<t\le u\le1/2$。写 $\mathbb E$ 时含 $\gamma_t$ 平均。

## 一个只在给定观测上计价的恒等式

在每个条件空间取
$$
           b\propto m e^{a_u},\qquad
        p_s=p*\mathcal N(0,sI)
$$
并对 $q,m,b$ 取同一卷积记号。定义
$$
 \begin{aligned}
    H_p(s)&=\frac1n\mathbb E D_{\rm KL}(p_s\Vert b_s),\\
    I_p(s)&=\frac1n\mathbb E\int
             |\nabla\log(p_s/b_s)|^2\,p_s\,dz ,
 \end{aligned}
$$
对 $q$ 同理。此处 $b$ 是**放大**偏移的条件律，$p,q$ 仍用 $t$。取 $B$ 如[对数几率费用](logit.md)。则对任意 $\epsilon>0$，在体积趋于无穷的上极限意义下，
$$
 \boxed{\quad
  \frac1n\mathbb E\left[\int a_u(p-q)\,dz\right]
       \le C_\epsilon t^{B-\epsilon}
          +\frac12\int_0^1 I_q(s)\,ds
                     -\frac12\int_0^{1/2} I_p(s)\,ds .
      \quad}                                                        \tag{1}
$$
上极限意义指左侧减两个积分后取上极限。两个积分都非负且至多为 $C[g_n(u)+t^2]$。要在[化学势迭代](../centerstep/center.md#比较各平面)取超过 $1/4$ 的换尺度率，一条充分条件是将 (1) 中的**有符号差**上估到 $\eta g_n(2u)+C_\eta t^{B-\epsilon}$，其中 $\eta,\epsilon>0$ 可充分小。尚未得到该条件。

事实上
$$
 \frac1n\mathbb E\int a_u(p-q)\,dz
     =H_q(0)-H_p(0)+\frac1n\mathbb E
            [D_{\rm KL}(p\Vert m)-D_{\rm KL}(q\Vert m)] .
$$
方括号平均为零，由平面交换。又
$$
   n H_p(0)\le\mathbb E D_{\rm KL}(p\Vert m)
                      +\mathbb E\log m e^{a_u}
                \le Cnt^2+n g_n(u)
$$
由 $a_u\ge0$、[小偏移熵](logit.md#结论)及在共同资料上作熵变分。$q$ 同样成立。卷积的相对熵微分为 $H'_p(s)=-I_p(s)/2$，直接用热方程分部。固定图和资料时密度比有上下正界，卷积在 $s>0$ 有限相对 Fisher 信息，原始尾部按每个对数几率坐标指数衰减。积分到零由数据处理与相对熵下半连续性，取回资料用非负积分即可。

剩下的一步无须对最优映射求导。对任意 $s>0$，
$$
          H_q(s)\le H_p(s/2)+\frac1{sn}
                           \mathbb E W_2(p,q)^2 .                  \tag{2}
$$
在给定资料时耦合 $p_{s/2},q_{s/2}$，用前者相对于 $b_{s/2}$ 的熵作为首项。条件于前者的位置 $x$，产生后者的位置 $y$，再输出均值 $y$、协方差 $(s/2)I$ 的高斯。参考试验把 $x$ 的律换成 $b_{s/2}$，保留同一条件核 $y\mid x$，最后一步的高斯均值换为 $x$。两份输出正是 $q_s,b_s$。联合相对熵第二项为 $\mathbb E |x-y|^2/s$。两端加同一高斯给所需的耦合费用。取 $s=1$，联用[二次费用 (1)](logit.md#结论)及上面的熵微分即得 (1)。

## 只补回普通后验时

有另一个可用同一观测的结论。令 $Z=z+\sqrt s\,G$，$G$ 为独立标准高斯。在普通参考律下定义
$$
             A_{u,s}(Z)=\mathbb E_m[a_u(z)\mid Z,D].
$$
这里是条件均值，未取指数后再取对数。对于给定 $\eta,\epsilon>0$，有 $s\in[1,2]$ 可随图和 $t$ 取，使
$$
 \boxed{\quad
 \frac1n\mathbb E\int a_u(p-q)\,dz
    \le \frac1n\mathbb E\int A_{u,s}(p_s-q_s)\,dZ
              +\eta g_n(2u)+C_{\eta,\epsilon}t^{1-\epsilon}.
       \quad}                                                       \tag{3}
$$
还可要求一组正比例的 $s$ 同时成立。此式没有 (1) 中的有符号差，但要控制观测上的条件均值增量。

对 $p$ 一侧，固定 $D,Z$，后验 $p(\cdot\mid Z)$ 随机支配 $m(\cdot\mid Z)$，由普通分割的格条件和 $p/m$ 递增。取保序计划 $z\ge z'$。则均值差向量精确是
$$
              \mathbb E[z-z'\mid Z,D]
                            =s\nabla\log(p_s/m_s)(Z).
$$
对 $q$ 取 $m$ 的后验在上，公式相应反号。由相对熵微分用于 $p,m$ 和 $q,m$，两份相对 Fisher 信息除以 $n$ 后在 $1\le s\le2$ 的积分和为 $O(t^2)$。取两项均不超过 $C t^2$ 的一组 $s$，其长度至少 $1/2$。对这些 $s$，Cauchy 给两个计划的每点绝对一次距离均为 $O(t)$。

为从位移传给 $a_u$，对任意给定的 $z\ge z'$，令 $x_i=w_i(z),\ y_i=w_i(z')$，$\delta_i=z_i-z_i'$。设 $N_i$ 为给定表 $x$、偏移 $u$ 后的随机入箭头数。对 $\log w$ 用角配分对数的凸性，及 $0\le\partial_{z_i}\log w_i\le1$，有
$$
                 0\le a_u(z)-a_u(z')
                      \le \sum_i \delta_i\,\mathbb E_{x,u} N_i .
$$
这里普通角配分随 $w$ 不减，角增压不减见[两个平面的交换](../center/exchange.md#半径平方的单纯形)。不能仅由位移一次矩去掉右侧计数。

在上述两种计划下都有 $\mathbb E_\circ \exp(c\delta_i^2)\le C$。确实真实端与 $Z$ 的差按实验边缘是高斯，普通后验端给定 $Z,D$ 和其它坐标后的差同样有一致高斯尾。后者的单坐标密度是高斯乘普通分割密度再归一，而普通分割关于 $z_i$ 的对数斜率一致有界，由[角图的单点积分](../center/exchange.md#半径平方的单纯形)及 $v_i(1-v_i)$ 的 Jacobian 直接得到。

对固定半径表和 $K\ge2$ 有
$$
     \sum_i\mathbb E_{x,u}
         [N_i\log(1+N_i)\mathbf1_{\{N_i>K\}}]
              \le C[a_{2u}(z)+n e^{-c K\log K}].                   \tag{4}
$$
事实上偏移箭头律相对普通箭头律的熵至多为 $a_{2u}(z)$，见[角增压转移 (4)](../centerstep/transfer.md#例外位置与费用)。普通律下任给一批位置及整数 $k_i>K$，有
$$
          \Pr_0\{N_i=k_i\text{ 于所给位置}\}
                          \le \exp[-c\sum_i k_i\log k_i]
$$
只需 $K$ 充分大。用 $w_i=\tfrac14\log k_i$ 测试，$\log\mathbb E_{x,0}\exp(\sum w_iN_i)\le C\sum e^{2w_i}$，右侧求和只在指定位置。确实按入出平衡可把每条受影响的角边两端各乘 $e^{w_i/2}$，其它位置取 $w_i=0$，用角作用有界和次数有界。展开乘积，按每个指定位置的 $k_i$ 求和，即得 (4) 左侧括号内随机量总和的一个固定正指数矩的对数上界 $C n e^{-c' K\log K}$。熵变分得 (4)。

取 $K=t^{-\epsilon}$。$N_i\le K$ 时用位移一次矩。$N_i>K$ 时，若 $\delta_i\le\eta'\log(1+N_i)$，则用 (4)。否则
$$
           \delta_i N_i\le
             \delta_i e^{\delta_i/\eta'}
                        \mathbf1_{\{\delta_i>\eta'\log K\}},
$$
由位移高斯尾，对任何固定 $\eta',\epsilon>0$ 平均至多为 $C_{\eta',\epsilon}t^2$。两种计划的较大端相对普通图的熵都至多为 $C n t^2$。对于实际端这是原估计，对于后验端则对真实端先作观测再按普通后验恢复，用数据处理，普通图经过同一核不变。因而
$\mathbb E a_{2u}(z)\le n[g_n(2u)+C t^2]$。
取 $\eta'$ 为 $\eta$ 的足够小固定倍数即得 (3)。

(3) 中的条件均值不能直接换成 $\log\mathbb E_m[e^{a_u}\mid Z,D]$。后者使两端的差等于 $n[H_q(s)-H_p(s)]$，易于用 (2) 比较，但回到未观测读数时仍有 (1) 中的耗散差。
