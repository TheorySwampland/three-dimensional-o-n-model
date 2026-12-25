# 宽二荷纪录上的实际时间严格超过线性

**研究推导，待复核。** 取三维零场最近邻球面模型，固定有限整数 $N\ge3$，[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，先送偶周期热力学体积。记 $g_R=\langle z_0\bar z_{Re_1}\rangle$、$b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle$、$m_R=R^3 b_R$。这里给[双臂速度](../reconnect/rest.md)以外的一个结论，只用一条普通桥，不先选牛顿核。

## 结论

若 W 成立，则沿**任意**固定常数的宽二荷纪录
$$
      b_l\le C(R/l)^\rho b_R\quad(1\le l\le R),\qquad
                         3/2<\rho<3 ,
$$
都有
$$
                  \boxed{\qquad R^2 b_R=m_R/R\to\infty .\qquad}       \tag{1}
$$
更一般的推论是，给定任意 $K<\infty$，这些尺度若有 $m_R/R\le K$ 的无穷子列，则在其上不能有[普通桥的全部占用](../saturation/zero.md#宽纪录)所述的参考预解核极限。下文对其实际时间 Laplace 变换写出上下两界。没有得到 $m_R\gtrsim R^{1+\epsilon}$。

## 任何新点的首次停留

有限有界度铁磁图，边强有固定上界，$0<q_i\le1$，桥的真实时间按[球面密度 (4)](../traceaxis/active.md#普通链的绝对时间)。从 $x$ 到任意非负、响应非零的终窗，$q_x=1$。第一段停留 $\ell$ 满足
$$
                          \Pr\{\ell\ge c\}\ge c                      \tag{2}
$$
其中 $c>0$ 仅依赖分量数、度和边强上界。这允许其它余半径任意小。

确实用一根实轴开这条路。先取点终端，在实色重数与配对展开中，若 $x$ 处共有 $d$ 个接合，则每个接合的时间份额参数为一，另有总参数 $N/2$ 的空槽。故第一段停留的条件均值是 $1/(d+N/2)$。这里 $d$ 有统一一阶界，[给定奇偶后的计数](../twoplane/current.md#移动单个实标签)在确定的不等半径时仍成立。具体地，先对各实轴符号平均，给出绝对值与各边各色重数的奇偶性，允许的奇偶性使各点总指数为偶数。此后重数是有界参数的 Poisson 数各自给定奇偶，故每条边的期望有界，外腿总数为二。Jensen 给第一段平均的统一正下界，且 $\ell\le1$，得到 (2)。对终端作正混合即可。

在三维格上取非负光滑非零窗 $f,h$，分别支在 $Q_{1/4}(0)$ 和 $Q_{1/4}(3e_1)$，取光滑紧支 $v$ 满足 $0\le v\le1$ 且在 $Q_1(0)$ 为一。窗用 $R^{-3}/\sqrt{g_R}$ 定标。按普通桥归一到概率，令
$$
      A_R=\frac1{m_R}\sum_i v(i/R)T_i,\qquad
      D_R(\lambda)=\mathbb E e^{-\lambda A_R}.
$$
从实际起点出发，在最大模距离 $j=1,\ldots,\lfloor R/2\rfloor$ 的首次到达步停下，不读落脚点时间。每个新点的余半径恰为一，真实后段在当前余图上仍是普通桥。这些停留都在 $v=1$ 处。逐次用 (2) 取条件均值得
$$
             D_R(\lambda)\le
                 \exp[-c' R\min(1,\lambda/m_R)] .                   \tag{3}
$$
同一上界适用于任意正混合，且可在初图已改动盒外、甚至先有一段真实前缀的条件下使用，只要上述首达点确是未动点、终点支持仍在外面。这里不对已按未来事件筛选的桥声称逐步条件概率下界。

## 参考侧的短时间

若 W 成立，沿宽纪录取[磁链极限](../tensor/apply.md#结论)，用[零场占用 (1)](../saturation/zero.md#宽纪录)。则每个固定 $\lambda\ge1$ 有
$$
       \lim D_R(\lambda)
         =\frac{\langle f,G_{\lambda v} h\rangle}{\langle f,Gh\rangle}
         \ \ge\ c_1\lambda^{-1} e^{-C_1\sqrt\lambda}.                \tag{4}
$$
按[换时核](../slow/ball.md#结论)，参考过程是生成元 $\Delta$ 的布朗运动经独立从属时间 $S_t$ 换时，死亡可记作 $S_t=\infty$。有
$$
       \mathbb E e^{-u S_t}=e^{-t\psi(u)},\qquad
       \frac1{\psi(u)}=\int_{[0,\infty)}\frac{\sigma(dp)}{u+p}
                              =\alpha\widehat G(\sqrt u).
$$
$\psi(2)>\psi(1)>0$，因为 $\sigma$ 非零且右边有限。于是 $0<t\le1$ 时
$$
    \mathbb E(e^{-S_t}-e^{-2S_t})\ge c_2 t,\qquad
    \mathbb E(1-e^{-S_t})\le C_2 t .
$$
去掉 $S_t<\epsilon t$ 的部分至多损失 $\epsilon t$，去掉 $S_t>A$ 的部分至多损失 $e^{-A}C_2 t$。固定充分小的 $\epsilon$ 和充分大的 $A$ 可得
$\Pr\{\epsilon t\le S_t\le A\}\ge c_2 t/2$。在这整个换时区间，两个紧支窗之间的布朗核至少为 $c_3 e^{-C_3/t}$。把势 $\lambda v$ 放大到常数 $\lambda$，按路径积分只减小预解核。只取实际过程时间
$$
                        (2\sqrt\lambda)^{-1}\le t\le1/\sqrt\lambda
$$
的贡献就有 (4)，因额外生存因子至少是 $e^{-\sqrt\lambda}$，且积分 $\int t\,dt$ 为常数乘 $\lambda^{-1}$。

若沿子列 $m_R/R\le K$，则 (3) 对每个固定 $\lambda$ 的上极限至多是 $e^{-c'\lambda/K}$。取定共同极限以后让 $\lambda$ 充分大，即与 (4) 矛盾。这证明了 (1)。
