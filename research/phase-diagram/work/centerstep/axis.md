# 直接旋转二次场并按位移大小选场

**研究推导，待复核。** 采用[保序定理](order.md)的两张偏移表及[斜率估计](slope.md)的记号。$D$ 含每点四轴的总平方半径 $d_i$ 和其余分量，$\gamma_t$ 是两份偏移共同的 $D$ 律。体积 $n$，$X,Y$ 分别表示 $P,Q$ 偏移时第一张平面的逐点**平方半径**。所有计划都保留 $D$。本文只用平方半径，不用半径。

## 结论

取三维最近邻零磁化模型，固定有限 $N\ge5$。令 $Q>642/31$ 充分接近端点，写
$$
       \alpha=8/Q,\qquad \zeta=1/2+4/Q.
$$
给定 $1<l\le4$，以 $c_l$ 表示各点 $l$ 次绝对位移之和的期望除以 $n$ 的最小值，置 $r=Q/(Q-4),\ \eta=r\zeta/2,\ \xi=2\eta/(1+\eta)$。则
$$
    \boxed{\quad \limsup_n c_l
        \le C_Q t^{\alpha+(l-1)b_l},\qquad b_l=\frac{2\eta-\alpha(1+\eta)}{3+(l-1)\eta}.\quad}       \tag{1}
$$
因而二次费用允许任意小于 $542618/1140513>0.4757$ 的幂。对每个给定阈值的单向代价有更高的幂次。本文只比较两张表之间的费用，尚未把这些幂次送入[放大偏移的角配分转移](transfer.md)。

## 只靠随机序的单向一次费用

在给定 $D$ 的分割表上，以 $m$ 为零偏移基准概率，以 $\nu_s$ 为 $m$ 乘 $\exp(s\sum_i x_i)$ 归一后的概率，$0<s\le1$。对任意概率 $p$，
$$
     \min_{X\sim p,\, Z\sim\nu_s}
          \mathbb E\sum_i (X_i-Z_i)_+
            \le s^{-1} D_{\rm KL}(p\Vert m).                        \tag{2}
$$
事实上对单向距离 $c(x,z)=\sum_i(x_i-z_i)_+$，Kantorovich 对偶只需 $pU-\nu_s U$，其中 $U(x)-U(z)\le c(x,z)$。从双函数形式 $f(x)-g(z)\le c(x,z)$ 出发，取 $U(x)=\inf_z[g(z)+c(x,z)]$，由三角不等式，$f\le U\le g$ 且有上述单向界。于是 $U$ 逐点不减，每点的 Lipschitz 常数至多一。$m$ 满足 FKG 格条件，故 $\nu_s$ 也满足。$m$ 乘 $e^{v U}$ 归一后相对 $\nu_s$ 的密度在 $0\le v\le s$ 时逐点不增，因此该概率下 $U$ 的期望至多 $\nu_s U$。积分得 $\log m e^{sU}\le s\nu_s U$。用熵变分即得 (2)。

取 $p$ 为 $P$ 偏移条件律。另一端用 $d-x$ 及 $Q$ 偏移，场在 $Q$ 平面。两段单向一次费用共至多 $C n t^2/s$，因为[偏移的条件增压](../center/exchange.md#半径平方的单纯形)在 $[0,Cnt^2]$。本页各段可以先在给定 $D$ 时粘合比较最优值，再取回平均。

## 中段用两层圆周图

以 $a,b$ 表示 $P,Q$ 的实际二维向量，用复数记作 $z,z'$。零偏移球面图给定 $D$ 后，四轴仍按共同 $O(4)$ 不变的铁磁图取样。外加
$$
       s\sum_i |a_i\cos\theta+b_i\sin\theta|^2,
                        \qquad 0\le\theta\le\pi/2 .
$$
归一后取回 $\gamma_t$，得联合自旋律 $\rho_\theta$。它相对普通零场图 $\mu$ 的熵为
$$
 \begin{aligned}
       D_{\rm KL}(\rho_\theta\Vert\mu)
         &\le Cnt^2+s\rho_\theta\sum_i
             ( |a_i\cos\theta+b_i\sin\theta|^2
                 -|b_i\cos\theta-a_i\sin\theta|^2 )/2,\\
       \limsup_n n^{-1}D_{\rm KL}(\rho_\theta\Vert\mu)
         &\le C_Q(t^2+s^r),\qquad r=Q/(Q-4).
 \end{aligned}                                                      \tag{3}
$$
第一行用共用资料的熵及条件归一因子的 Jensen 下界。第二行用熵变分吸收一半原熵，剩余量是旋转后两张平面之差的实场压强。每个坐标平方之差由[易平面项分解](repeat.md#四次谐波)与[接合后的幂](join.md)控制，两对差用 Hölder 即可。

由 $\rho_0$ 取样，随角度同步旋转四轴。第一平面平方半径的速度在给定当前平方半径与 $D$ 后为 $-2p_i$，其中
$$
       p_i=\mathbb E_{\rho_\theta}
                    [\Re(z_i\overline{z'_i})\mid x,D]\ge0.
$$
条件角图有两层，各层内为普通铁磁圆周，竖边作用是
$s\sin(2\theta)\sqrt{x_i(d_i-x_i)}\cos(\arg z_i-\arg z'_i)$。因此[整数荷弦矩下界 (2)](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)用于该角差，给
$$
          p_i^4\le\mathbb E_{\rho_\theta}
                         [\Re(z_i^2\overline{z'_i}^2)\mid x,D].
$$
这里两半径均不超过一。$\Re(z^2\bar z'^2)$ 是四次齐次调和多项式，能写成有限个旋转后 $\Re z^4$ 的实线性组合。具体可把 $z+e^{\mathrm i\phi}\bar z'$ 的四次方按相位取二阶 Fourier 系数，使用五个等分角即可，除以 $\sqrt2$ 后这根复线性式的两根实轴标准正交；复系数也可旋转两轴后取实部。由[四次谐波增压](band.md#四次谐波和单向代价)，其中易平面指数改用[接合](join.md)，得
$$
        \limsup_n n^{-1}\sum_i\mathbb E_{\rho_\theta}p_i^4
                \le C_Q(t^2+s^r)^{\zeta/2}.                        \tag{4}
$$
上界一致于 $\theta$，因为普通零场图对整体旋转不变。

照[旋转的分步耦合](../center/turn.md#平方半径与半径的两种代价)，每走一步前重新补齐当前的条件角。所得两端 $Z,Z'$ 有 $P,Q$ 两张平面各自加二次场的分割律，且 $n^{-1}\mathbb E\sum_i |Z_i-Z_i'|^4$ 以上式右端乘常数为上界。确实各步鞅差之和的均方趋零，而总位移和条件均值之和均一致有界，故四次费用可传极限。

## 平移幂次费用的起点

固定 $l$ 及一个阈值 $0<k\le1$，用凸代价 $(z-k)_+^l$。首尾两段的单向 $l$ 次费用均至多为一次费用；中段用 $(z-k)_+^l\le (z_+)^4/k^{4-l}$。以三段计划的两端作比较，再用[分离代价保序性](order.md#最优输运的一条格条件)，可取一份保序最优计划，记 $\delta_i=X_i-Y_i$，有
$$
     \limsup_n n^{-1}\mathbb E\sum_i (\delta_i-k)_+^l
       \le C_Q\left[\frac{t^2}s+
                    \frac{(t^2+s^r)^{\zeta/2}}{k^{4-l}}\right].
$$
虽然代价平移过起点，这份计划的一次费用仍恰为两端平均值之差，故由[一次费用](order.md#同一计划的矩)的计算得 $O(t^\alpha)$。由 $z^l\le C_l[(z-k)_+^l+k^{l-1}z]$ 对 $z\ge0$ 成立，
$$
        \limsup_n c_l\le C_Q\left[
               k^{l-1}t^\alpha+\frac{t^2}s+
                        \frac{(t^2+s^r)^{\zeta/2}}{k^{4-l}}\right].
$$
取 $k=t^{b_l}$，$s=(t^2 k^{4-l})^{1/(1+\eta)}\ge t^{2/r}$，三项幂次相等。最后的不等式等价于 $(4-l)b_l\le\zeta-\alpha$，代入 $b_l$ 后可直接核对。这证明 (1)，在二次费用的端点有 $b_2=102046/1140513$。

## 指定阈值

取 $0<k\le1$，$\delta_i=X_i-Y_i$。用相同的三段计划，
$$
  \limsup_n \min n^{-1}\mathbb E\sum_i (\delta_i-k)_+
         \le C_Q\left[\frac{t^2}s+
                       \frac{(t^2+s^r)^{\zeta/2}}{k^3}\right].
$$
仍可在保序计划中取最小值。特别在 $k_*=t^{(\zeta-\alpha)/3}\le k\le1$ 上取 $s=(t^2 k^3)^{1/(1+r\zeta/2)}\ge t^{2/r}$，得到
$$
   \limsup_n \min n^{-1}\mathbb E\sum_i (\delta_i-k)_+
      \le C_Q t^\xi k^{-3/(1+r\zeta/2)} .                          \tag{5}
$$
在 $k_*$ 处，这与一次费用同阶。若用 $c_k(z)=\int_0^{|z|}\min(v,k)\,dv$，则在 $k=k_*$ 处，仅一次费用即给
$$
        \limsup_n\min n^{-1}\mathbb E\sum_i c_{k_*}(\delta_i)
               \le C_Q t^{(2\alpha+\zeta)/3}.
$$
这个幂次在端点等于 $941/1926>0.4885$。各阈值的最小费用不能直接积分来估计二次费用，因为 (5) 可用了不同的计划。
