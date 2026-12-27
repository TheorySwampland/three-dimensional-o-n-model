# 二荷比下降迫使两条相距很远的独立真桥产生负的径向混合导数

**研究推导，待复核。** 三维最近邻零场单位球面，任意固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)以原温度先取周期热力学极限。不假设 W。用 $g_s,b_s,d_s$ 同[近远桥](../rise/transit.md#结论)，设
$$
                  p=\limsup_{s\to\infty}\log_s(s^3 b_s)<3/2 .
$$
取共同常数、$3/2<\rho<2$ 的二荷纪录 $r\ll R$，两者均趋于无穷。以下假设 $d_R/d_r\to0$。若有无穷多个这样的纪录且它们的 $d$ 趋零，可以逐个选取这两列。

## 在独立抽取的原图桥上

取四点
$$
      x=0,\quad y=R e_1,\qquad x'=r e_2,\quad y'=y+x'.
$$
在充分大偶周期上取 $x\to y$、$x'\to y'$ 的两条**独立**普通桥，各按本身的真二点归一，真实占时为 $T,U$，去重迹为 $P,Q$。对 $0<\gamma<(3-2p)/3$、$2p<\sigma<3$ 及任意 $\epsilon>0$，以趋一概率有
$$
 \boxed{\begin{aligned}
       \operatorname{dist}(P,Q)&>r^\gamma ,\\
       \sum_{i\in P,j\in Q}(1+|i-j|_\infty)^{-\sigma}
                              &\le r^{2p-\sigma+\epsilon},\\
       \log\frac{Z(\mathbf1-T-U)Z(\mathbf1)}
                    {Z(\mathbf1-T)Z(\mathbf1-U)}
                              &\le -\log(d_r/d_R).
 \end{aligned}}                                                     \tag{1}
$$
$Z(q)$ 是平方半径为 $q$ 时的方向配分，距离取周期距离。概率依次取体积下极限和两尺度极限。末行只在互离时使用。这说明即使两条不同起点的桥连固定幂长的近邻都没有，共表质量相对独立质量仍须趋零。

在 $i\in P,\ j\in Q$ 及 $q=\mathbf1-tT-sU$，$0\le s,t\le1$ 上，相应地
$$
 \boxed{\qquad
    \sup_{i,j,s,t}(1+|i-j|_\infty)^\sigma
               (-\partial_{q_i}\partial_{q_j}\log Z(q))_+
                           \ \ge\ r^{\sigma-2p-\epsilon}
                                         \log(d_r/d_R).
        \qquad}                                                     \tag{2}
$$
因为 $\log Z$ 的混合差是混合偏导乘 $T_i U_j$ 后的矩形积分，而 $T_i,U_j\le1$。在三四分量，[混合导数界 (2)](heat.md#混合导数只付不同点的二荷)给相同下界乘正常数，左边的负部换为
$\langle z_i^2\bar z_j^2\rangle_q/(q_i q_j)^2$。此处该数取在中间平方半径上。初图的同一个加权上确界反而趋零，由[二荷逐点界 (1)](../twoplane/envelope.md#分离多点)及 $2(3-p)>3>\sigma$。

## 迹的交叉和

先将两条路限于 $Q_{CR}$ 内，$C$ 大且固定。未限时离盒总概率的上极限至多 $C'/C$。确实对六张面用[开桥镜面界 (6)](../../continuity/real-wick.md#反射图和二阶球谐)，镜像距至少 $C R/2$；普通轴值用[六面传播](../../continuity/prediction.md#逐点的尺度比较)即可。故只须在固定盒内证明两项概率估计，最后送 $C\to\infty$。

任取 $\beta<3-p$ 充分接近 $3-p$，取 $\rho'$ 在 $\beta$ 与三之间且大于等于 $\rho$。记 $B(l)=\max_{t\le l}(t/l)^{\rho'} b_t\lesssim l^{-\beta}$。对固定盒内每个 $i$，
$$
     \limsup_{\rm vol}\Pr(i\in P)
         \lesssim_C (1+|i-x|)^{-\beta}+(1+|i-y|)^{-\beta}.
$$
确实[单点命中时间](../traceaxis/slope.md#同一点的时间分布)在命中后为固定 Beta 律，这一项适用任意有限 $N$。未归一一次时间为 $\pi[z_i^2\bar z_x\bar z_y]/2$。靠近一个端点时用[一近一远 (3)](../twoplane/regular.md#结论)，把该处指数取为 $\rho'$，取 $\beta$ 略小还可确保 $\rho'>3/2$。两个端点均远则用二荷逐点界。除以 $g_R$ 即得。第二条路同样。

由独立性，给定 $i-j=h$，在固定盒内的交叉对数期望至多为固定倍数乘
$$
       \sum_{a\in\{x,y\},\,b\in\{x',y'\}}
                         (1+|a-b-h|)^{3-2\beta}.
$$
这里用了两份幂之间的卷积估计，$3/2<\beta<3$。对 $|h|\le r^\gamma$ 求和，得 $O_C(r^{3\gamma+3-2\beta})=o(1)$。改以 $(1+|h|)^{-\sigma}$ 在全部 $h$ 上求和，再用卷积估计，得 $O_C(r^{6-2\beta-\sigma})$，因为 $2\beta-3+\sigma>3$。两次卷积均只须在两个中心各自的半距球及外部二进壳求和。取 $3-p-\beta<\epsilon/4$，Markov 即得 (1) 前两行。

## 改用同表

在 $P,Q$ 互离时，[绝对时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)中的径向幂在共表对独立的比值中完全相消，余下的密度比就是 (1) 内的配分比。用同号 $x,x'$、同号 $-y,-y'$，共表质量至多为 $\pi[z_x z_{x'}\bar z_y\bar z_{y'}]$。按[两团上界](../onset/pin.md#结论)除以 $g_R^2$ 得 $O((d_R/d_r)^2)$。再用 Markov 给出 (1) 末行。

因而在 $p<3/2$ 时，若能让 (2) 中任一 $\sigma>2p$ 的上确界在一批固定正概率的独立桥上有界，即可推得 $d$ 在宽纪录间没有趋零的跨距比值。在 W 下由[宽纪录共同极限](../blocktilt/floor.md#结论)及该文 (3)，这还会给 $\sqrt{k_R g_R}/b_R^2$ 正底。尚缺的是对原图以外这两条真桥逐步减半径时负部的控制。
