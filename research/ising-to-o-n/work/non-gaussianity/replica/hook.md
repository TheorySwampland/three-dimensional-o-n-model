# 两访之间先走远再回来，只付两条外臂和正边界磁化

**研究推导，待复核。** 固定 $N=3,4$，先在一般有限零场铁磁球面图上证明。普通桥质量 $G(i,j)=\langle z_i\bar z_j\rangle$，$z=s^1+\mathrm i s^2$，各项用实际格点时间。

## 两条外臂和一段中间路

令 $D$ 为顶点集，$S$ 为外邻，$i,j\in D$，允许 $i=j$。记 $m_i^+(D)$ 为将 $S$ 上全部自旋固定在同一单位向量时 $i$ 的该方向磁化。对普通桥定义
$$
     R_{ij}^D=\int_{0<t<u<\tau}
           \mathbf1_{\{I_t=i,\ I_u=j,\ I_{[t,u]}\cap S\ne\varnothing\}}
                                                              \,dt\,du .
$$
对任意非负端权 $w,g$ 有
$$
  \boxed{\qquad
     \int(R_{ij}^D+R_{ji}^D)\,d\mu_{w,g}
         \le 2\min\{m_i^+(D),m_j^+(D)\}
                            \langle z_i z_j\bar z_w\bar z_g\rangle .
               \qquad}                                              \tag{1}
$$
这里只要求中段到过 $S$。两条外臂都允许再触 $S$，无须留在 $D$，也不限 $w,g$ 在哪边。

在两个实际时间处切开，先 $i$ 后 $j$ 项是同表三条指定桥 $w\to i,\ i\to j,\ j\to g$，其中第二条触 $S$。交换 $i,j$ 得另一项。令 $P$ 为前两轴，$Q$ 为剩余的一或两轴。外臂都给 $P$，中间桥给 $Q$。按[分块的共同底表](../traceaxis/color.md#一份公共的底层测度)，给定 $a_x=|s_x^P|^2$ 后两份方向图独立，半径分别为 $\sqrt{a_x},\sqrt{1-a_x}$。两种外臂接法之和正是
$$
                   B(a)=\langle z_i z_j\bar z_w\bar z_g\rangle_{P,a}.
$$
中段用 $Q$ 的一根实轴乘 $\sqrt2$，令 $C(a)$ 为在该方向图上普通桥 $i\to j$ 触 $S$ 的未归一质量。则 (1) 左边为 $\mathbb E[B(a)C(a)]$。也可在边副本展开中把各指定路着色核对。当 $i=j$ 时外臂的两种编号接法仍各算一次，实际时刻以有序单纯形计。

固定 $a$，记 $m_i(a)$ 为 $Q$ 图上 $S$ 的方向全对齐时 $i$ 的该方向均值，含实际半径。断言
$$
                         C(a)\le2m_i(a)m_j(a).                       \tag{2}
$$
给定 $S$ 上的方向，按[实向量协方差比较 (6) 的证明](../../continuity/real-wick.md#反射图和二阶球谐)，点积均值减去不接边界的普通路权，至多为两处条件均值向量的点积。此步在使用反射以前成立，也允许一根实轴。$i,j$ 处的均值向量长度至多分别为 $m_i(a),m_j(a)$，一维由 Ising 正边界比较，二维由[任意外角与对齐边界的比较 (2)](../../continuity/order.md#正边界的极端性与四单位电荷)。对 $S$ 的方向平均，从点积路改成乘 $\sqrt2$ 的实色路再乘 $2/\dim Q\le2$ 即得 (2)。

按[两块的有序测试](../../center-plane/twoblock.md#两个有序测试)，$B$ 随 $a$ 递增，$m_i(a)$ 递减，均非负。振幅格条件给
$$
             \mathbb E[BC]\le 2\,\mathbb E B\,\mathbb E m_i(a)
                                \le 2\,\mathbb E B\,m_i^+(D).
$$
末步可先在 $S$ 沿 $Q$ 的一根固定轴加非负同向场。固定 $a$ 时方向均值递增趋于 $m_i(a)$，而增场以后的 $a$ 律随机减小，因此原振幅律下的方向磁化平均不超过加场后的全图磁化。取场到无穷，即锁定 $S$ 为整根单位向量。交换 $i,j$ 即证 (1)。

## 三维的真点费用

回到三维最近邻[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，先热力学后格距。若 $|i-j|_\infty\le s$、$s\ge1$，则
$$
        \langle z_i z_j\bar z_w\bar z_g\rangle
             \lesssim s^7
                  \left(\langle z_i^2\bar z_w\bar z_g\rangle+
                        \langle z_j^2\bar z_w\bar z_g\rangle\right).
                                                                    \tag{3}
$$
确实在 $P$ 平面把左式的实部与 $\operatorname{Re}(\bar z_i z_j)$ 相乘。角度 Ginibre 和振幅格条件给出乘积期望不小于原左式乘 $G(i,j)$。展开两个余弦之积，右边的两项各出现一次，另有振幅平方因子和系数 $1/2$。先作角积分，再用振幅平方至多一即可去掉。

由[角流下界 (1)](../twoplane/current.md#结论)和 $b_l\lesssim g_l$，每个不超过 $s$ 的轴距上 $G\gtrsim s^{-7/3}$。沿三坐标相接，利用 $G(i,k)G(k,j)\lesssim G(i,j)$，得到 $G(i,j)\gtrsim s^{-7}$。相接不等式只须对同一实轴的两组二点用正关联，再给定全部绝对值作符号平均，删去 $k$ 处至多为一的平方。

现在 $R$ 是[宽二荷纪录](../twoplane/regular.md#结论)，$w,g$ 支在固定倍数盒中且高度至多 $C/(R^3\sqrt{g_R})$，$i,j$ 也在固定倍数盒里。(3) 右侧至多 $C s^7 b_R$，由[一访盒和 (2)](../twoplane/average.md#结论)及平移可知。取 $D=Q_d(i)$、$d\ge2s$，由[对齐边界估计](../larger/bulk.md#六面均空出的内盒)及[严格幂次](../summable/strict.md#结论)，存在固定 $0<\zeta<1$ 使
$$
                \int R_{ij}^{Q_d(i)}\,d\mu_{w,g}
                           \lesssim d^{-\zeta} s^7 b_R.              \tag{4}
$$
特别 $i=j$ 时可用 $s=1$。

## 首达点前后的全部占用

取[首达前的薄层 (5)](recordtime.md#一张固定面)的 $1\le p<2$，起窗支在 $x_1\le-cR$。对真实步列首次到达 $x_1=0$ 时的格点 $Y$，定义
$$
             U(s)=\mathbf1_{\{Y\in Q_{CR}\}}T(Q_s(Y)).
$$
未达时置零，$T$ 计整条桥。对任意 $\epsilon>0$ 及 $4s\le d\le cR/4$ 有
$$
   \boxed{\qquad
       \int U(s)\,d\mu_{w,g}
          \lesssim_\epsilon R^\epsilon
                 \frac{s}{R}\left[
                 R(1+d\,m_R/R)^{p-1}
                            +m_R s^9 d^{-\zeta}\right].
              \qquad}                                              \tag{5}
$$
特别在 $p>1$ 且 $m_R=R^{p+o(1)}$ 的子列，取 $d\asymp R^\gamma$、$0<\gamma<2-p$，再取 $s\le R^\delta$、$0<9\delta<\gamma\zeta$。则右边较 $s m_R/R$ 小一个固定幂。这里不需要控制磁盒和与时间单位之比。

先将实验沿第一轴平移 $k=0,\ldots,\lfloor cR/4\rfloor$，用同一组扩大端窗支配，最后除以平移数。所有待检位置和稍后使用的近邻都可放在一个固定倍数盒里。有限周期的代表高度按[固定面的截断](recordtime.md#一张固定面)处理。以 $Y_k$ 记第 $k$ 层的首达点，$\tau_j$ 为第 $j$ 层首达时。只计在 $\tau_{k+2d}$ 以前的时间时，将 $Y_k$ 的邻盒放大为全部 $k-s$ 到 $k+s$ 层。第 $j$ 层只用到 $\tau_{j+3d}$ 以前的读数，且每层至多被计算 $2s+1$ 次。由[逐层估计 (4)](recordtime.md#各高度的首达)及整盒时间均值 $O(m_R)$，求和再平移平均就得到 (5) 中第一项。

再看 $\tau_{k+2d}$ 以后。以 $i=Y_k$ 的首次停留为第一标记，以此后的 $j\in Q_s(i)$ 在上述时间范围内的任一停留为第二标记，则中间必出 $Q_d(i)$。将第一标记由指定的一次访问改成一次时间积分，至多损失 $O_M(\log R)$，另有任意负幂误差。确实给定边数和配对，所有事件都只读步列。除去任意负幂质量，固定倍数盒内各点总接合数至多 $C_M\log R$，见[所有段同时的速度](recordtime.md#所有段同时的速度)。在此条件下，任意两次不同停留的长度乘积的条件均值，至少是第二次长度的条件均值乘 $c_M/\log R$，按 Dirichlet 份额直接计算，同点也成立。例外上用 $T(Q_s)\lesssim R^3$。

每个 $i$ 只对应一个高度 $k$。放开首达及其它限制，只留中段出盒，按 (4) 对 $O(R^3)$ 个 $i$ 和每个 $i$ 至多 $O(s^3)$ 个 $j$ 求和，再除以平移数。因此余项至多
$$
              C(\log R) R^{-1}m_R s^{10}d^{-\zeta}
$$
及任意负幂误差。这证明 (5)。
