# 磁振幅逐级慢变时的双对数幂上界

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态，固定有限整数 $N\ge3$。先送热力学极限。采用[普通振幅消失](vanish.md)的 $z,g_R,b_R$，令
$$
                 a_j=2^j g_{2^j},\qquad
                 u_j=b_{2^j}/(\sqrt2\,g_{2^j}).
$$

## 结论

设普通轴值在相邻二进半径上满足
$$
                         a_{j+1}/a_j\longrightarrow1 .              \tag{1}
$$
则有固定的 $\epsilon>0$ 使
$$
             \boxed{\qquad
              Rg_R\lesssim (\log\log R)^{-\epsilon},\qquad
              X_R\lesssim R^2(\log\log R)^{-\epsilon}
                   \qquad (R\ge16).
                 \qquad}                                           \tag{2}
$$
$X_R=\sum_{x\in Q_R}\langle z_0\bar z_x\rangle$。这个假设允许任意固定负对数幂以及更快的慢变衰减，不要求指数存在于其它读数上。(1) 本身已使各方差定标磁极限有 Wick 四点；若要证明非高斯子列，还须排除这一情形。这里的速度加强不适用于振幅有无穷多个固定比例突降的一般列。

## 所有充分大尺度都能用

取[递减磁振幅](../arrival/radial.md#结论)的平滑参数 $\rho_0$ 以及 $A_j=\sum_i \rho_0^{|i-j|}a_i,\ M_j\asymp A_j$。由 (1)，对任意 $1<\sigma<\rho_0^{-1}$，有
$$
                  a_{j+l}/a_j\le C_\sigma \sigma^{|l|}
                                    \qquad (j,j+l\ge0).
$$
所以 $A_j/a_j\to(1+\rho_0)/(1-\rho_0)$。普通二点的分离极限为牛顿核。为逐项说明，先用转移谱锥把任意 $2^j$ 尺度子列再抽到分离的连续极限，在离开原点的紧集上一致。所有固定倍率的轴值上界及固定差分界由上式、轴向单调和[跨间隙微分](../../continuity/prediction.md#跨空带的微分)给出。沿二进轴的值在归一以后为 $2^{-l}$。下面直接用递减列排除在这些值之间的波动，也同时给出磁四阶。

取任意 $j\to\infty$。抽子列使所有整数 $l$ 上 $M_{j+l}/a_j$ 趋于 $m_l$，它有与 $l$ 无关的正下界和上界，并且不增。由[轴值和径向量 (2)](../arrival/radial.md#结论)，
$$
              |1-c_{\rho_0}m_l|^2\lesssim m_l(m_l-m_{l+1}).
$$
送 $l$ 到正负无穷，两端均为 $1/c_{\rho_0}$。故 $m_l$ 恒定，特别 $a_j\sim c_{\rho_0} M_j$，$M_{j+1}/M_j\to1$。由[单步下降趋零时的极限](../arrival/radial.md#单步下降趋零时的极限)，有全列牛顿核和方差定标的四窗亏损趋零，任意处在两个相邻二进半径之间的固定窗也可用较小半径的固定大窗支配。因此 W 成立。

再按[全部充分大半径可用](../plateau/drift.md#全部充分大的半径可用)中从宽纪录开始的第二段论证。确实对任何 $2<\rho<3$，[角流下界](../twoplane/current.md)给无穷多个 $R^\rho b_R$ 纪录。[宽纪录的下界 (3)](../tensor/apply.md#结论)和牛顿核给任一固定二进倍率 $L$ 下 $\liminf b_{LR}/b_R\ge1/(\sqrt2 L)$。于是宽纪录的间隔有界，该下界随之适用于全部充分大二进半径。固定 $\rho'>1$ 后取 $L$ 大再迭代，得 $b_l\lesssim(R/l)^{\rho'}b_R$ 于 $1\le l\le R$。所以这里始终能取任一固定 $1<\rho'<3/2$ 的可积纪录。由[二荷余核消失](../plateau/selector.md)，$u_{j+1}/u_j\to1$。

## 两种变化用同一批区间

令 $m(x,y)=1-M_y/M_x$，$x\le y$。只要 $x\to\infty$，$m(x,y)\to0$，就有
$$
                       \limsup u_y/u_x\le1.                         \tag{3}
$$
固定间隔用相邻比，间隔趋无穷时用[两尺度比较](../arrival/ratio.md#结论)，因为 $a_y/a_x\to1$。

令 $P_j$ 表[反向跨越](../reconnect/backward.md)的四荷最小响应，在一固定厚壳 $r=2^j$ 内取非负反端 $W$，$V(0,W)=1$，逐点高度至多 $C_*/(r^3g_r)$，取
$$
                 P_j=\inf_W\frac{\langle z_0^4\bar z_W^4\rangle}{24} .
$$
固定壳及充分大的 $C_*$，每个充分大的固定 $j$ 有 $0<P_j\le1$。下界只用固定有限支撑上的正性及紧性。同号逐根比较给上界。对 $x\to\infty,\ y-x\to\infty$，只要 $a_y/a_x,u_y/u_x\to1$，有 $P_y\gtrsim P_x$。所以有充分大的固定整数 $K$ 和充分小的常数 $\xi>0$，当 $x$ 充分大时
$$
             y-x\ge K,\qquad m(x,y)\le\xi,\qquad
                      |u_y/u_x-1|\le\xi
       \quad\Longrightarrow\quad P_y\ge c P_x                      \tag{4}
$$
对某个固定 $c>0$ 成立。否则将前三个门槛依次取到极限，反选比例趋零的失败列即矛盾。这里不需要有界间隔的版本。

取 $\eta<\xi/10$，再取 $0<\delta<\eta$ 充分小，使 (3) 给 $m(x,y)\le 2\delta$ 时 $u_y/u_x\le1+\eta$ 于所有充分晚的 $x$。从充分大的固定 $t_0$ 起，$t_{i+1}$ 为首个 $y>t_i$ 使
$$
                  m(t_i,y)\ge\delta
                      \qquad\text{或}\qquad u_y\le(1-\eta)u_{t_i}.
$$
总能取到，因为 $M_j\asymp a_j\to0$，见[普通振幅消失](vanish.md)。记 $n_i=t_{i+1}-t_i$。两种相邻比均趋一，故 $n_i\to\infty$；可令 $n_i\ge K$。在每个区间内，包含右端点再向右延长 $K$ 步，对于 $x=t_i$ 的两份相对变化仍小于 $\xi$，只需把 $t_0$ 取充分晚。因此 (4) 给
$$
                 -\log P_j+\log(1/M_j)\le C(i+1),
                         \qquad t_0\le j\le t_i .                   \tag{5}
$$
确实对 $P_j$ 逐段付固定倍数，目标在段首 $K$ 步内时从上段起点直接付一次，初段只涉及有限个初值。$M_j$ 用 $m(t_l,t_{l+1})\le2\delta$ 即可。

同时每段均须支付
$$
                    m(t_i,t_{i+1})
                           \gtrsim \frac1{\log(2+n_i)} .            \tag{6}
$$
由第一种条件结束时显然。其余情况直接用[整段传递 (4)](../arrival/relative.md#对二荷轴值的用途)，将该处的 $1/2$ 换成 $1-\eta$。该页证明中 $S_p(w_b,w_b)/M_a^2$ 的正下界相应变为 $\eta(2\pi c_{\rho_0})^2$，反证不变。

## 对每个右端点使用接触和

在[四荷接触 (1)](third.md)中取固定大盒、宽体积磁窗 $F_j$，高度为常数乘 $R^{-5/2}$，$R=2^j$。在较小的正比例盒内，每个点处都支配上述任一反端平移乘 $c\,a_j/\sqrt R$，因为 $a_j=R g_R$。对该盒求和给 $A/R\gtrsim a_j^4 P_j$。于是
$$
                         \sum_{j\ge t_0}\frac{M_j^8 P_j^2}{\sqrt j}
                                                         <\infty .
$$
用 (5) 在 $[t_i/2,t_i]$ 下界可知 $\sqrt{t_i}\exp(-C'(i+1))\lesssim1$，即
$$
                              \log t_i\lesssim i+1 .
$$
由 (6)，$\log(M_{t_i}/M_{t_{i+1}})\gtrsim1/(i+1)$。故
$M_{t_i}\lesssim(i+1)^{-\epsilon}$ 对某个 $\epsilon>0$ 成立。对 $t_i\le j<t_{i+1}$，有 $\log j\lesssim i+1$ 且 $M_j\le M_{t_i}$，所以 $a_j\lesssim(\log j)^{-\epsilon}$。沿轴单调及最大坐标反射填入全格，按壳求和即得 (2)。
