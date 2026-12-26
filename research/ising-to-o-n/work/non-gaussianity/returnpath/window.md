# 同终点两桥的首交三荷与普通盒和的上界

**研究推导，待复核。** 固定有限整数 $N\ge3$，三维零场最近邻铁磁单位球面，[偶周期磁化率端点](../../continuity/endpoint.md)的[周期极限态](../../continuity/sphere.md)。沿用[指数与相应轴值](../continuation/report/README.md#模型与假设)
$$
      x=\limsup\log_R X_R,\qquad p=\limsup\log_R(R^3 b_R),
                 \qquad A=(X_R/R^3)^{1/2}.
$$
以下不用 W，也不要求所用尺度为纪录。设
$$
               p<1+e,\qquad 0<e\le10^{-5}.
$$
则
$$
                       \boxed{\quad x\le2-1/500 .\quad}              \tag{1}
$$
更细地，设 $w$ 为支在 $Q_R$ 的非负窗，逐点至多 $C/(R^3 A)$。在原球面图上抽第一平面平方振幅表 $a$，给定 $a$ 后用[未归一的普通角桥](../continuation/shift/angle.md#一张角图上从首达到平方)。$\mathcal C$ 限制整条桥留在 $Q_{C_0R}$，$C_0$ 任意固定。则
$$
      \limsup_{\rm vol}\mathbb E_a\sum_{y\in Q_{C_0R}}
                  \mu^a_{w y}(\mathcal C)^2 \lesssim R^{2-1/500}.
                                                                    \tag{2}
$$
未把平方换成热力学二点的平方。限制留盒便于同时控制所有事后选出的格点。

## 窗的三荷估计

用 $L(d)=d^{-2+e}$，$d=1+|k-y|_\infty$。在任一固定倍数盒里，$k,y$ 任意。可将窗放大为固定较大盒上的均匀窗 $W$，高度为 $C/(R^3 A)$，使得 $G(k,W)\asymp A$，其中 $G(i,j)=\langle z_i\bar z_j\rangle$。确实只要该窗覆盖 $k+Q_R$，再用[轴值与盒和 (6)](../../large-charge/tensorhardy.md#轴值和与盒内和)。由[切面判据](../../continuity/cut.md#切面)或[速度 (1) 前的轴值下界](../continuation/velocity.md#一段至少走出固定距离的路)，$A\gtrsim R^{-1}$。由[一枚双荷与内窗 (3)、(4)](../replica/collar.md#不在内尺度要求纪录)及轴值上界，
$$
 \begin{aligned}
   \langle z_k^2\bar z_W^2\rangle &\lesssim L(R),\\
   \langle z_k^2\bar z_W\bar z_y\rangle&\lesssim A L(d),\\
   \langle z_k^2\bar z_y^2\rangle&\lesssim L(d)^2 .
 \end{aligned}                                                      \tag{3}
$$
在该页取包络幂二，$p<1+e$ 使 $B(s)\lesssim L(s)$。第二行允许 $y=k$，也可由本点 $|z_k|^2\le1$ 及角度非负直接得到此特例。

给 $W$ 添一枚点腿，令
$$
        F=W+\frac{R^{-2}}{A L(d)}\,\delta_y,\qquad
                 C_j=\langle z_k^j\bar z_F^j\rangle .
$$
由 (3)，$C_2\lesssim L(R)+R^{-4}/A^2\lesssim L(R)$，$C_1\gtrsim A$。用[两非负源的 Newton 比较 (4)](../slow/quartic.md#在剩余背景上移动次数)，即把该页正、负源分别取在 $k,F$，得 $C_3\lesssim C_2^2/C_1$。由各项非负提取单枚点腿项和无点腿项，便有
$$
 \boxed{\begin{aligned}
       \langle z_k^3\bar z_y\bar z_W^2\rangle
                        &\lesssim R^{-2+2e}d^{-2+e},\\
       \langle z_k^3\bar z_W^3\rangle
                        &\lesssim R^{-4+2e}/A .
       \end{aligned}}                                              \tag{4}
$$
第一行不把 $\bar z_y$ 另按普通二点的慢幂估计。第二行以后也用于另有一条完整穿越桥时的首交。

## 留下第一条整路

取两条在 $a$ 上独立的留盒 $w\to y$ 角桥 $P,Q$。顺 $Q$ 从起点出发，记第一次碰到 $\operatorname{Tr}P$ 的位置为 $k$。以下可先在充分大偶周期计算，固定位置和阶数后采用热力学上界。对于 $d\ge R^{1/2}$，可同时要求
$$
                            g_a(k,y)\le R^{-1/400}.                  \tag{5}
$$
事实上[同图平方数阶 (3)](../continuation/budget/response.md#同一张角图上的递推)取 $n=100$，两端均为点，给出
$$
    \mathbb E_a g_a(k,y)^{n^2}
       \lesssim_n \langle z_k^n\bar z_y^n\rangle
       \lesssim_n G(k,y)^n\lesssim_n d^{-n}.
$$
第一步中多余的模平方因子由条件角矩非负去掉。第二步与真空抽对。故联合例外概率 $O(R^{-19})$。每个 $a$ 上 (2) 中的和至多为 $C R^3/A^2\lesssim R^5$。以下以 $v(d)$ 表 $d\ge R^{1/2}$ 时的 $R^{-1/400}$，较小距离取一。

$Q$ 在 $k$ 的首次停留以前停下，前缀实际占时为 $T$，包括进入 $k$ 一步的步权。后段质量至多为 $g_{a-T}(k,y)\le g_a(k,y)\le v(d)$。此前缀的所有停留支撑与第一条整路分离，故可用[异点配分比](../continuation/shift/angle.md#两条独立角桥在首次公共点以前)把乘积密度放大到共同扣量密度。现在去掉首交与 (5) 等限制，再按 $a$ 平均，便得到同表的物理指定桥。

若 $k\ne y$，在 $P$ 第一次访问 $k$ 及 $Q$ 入 $k$ 处各删入步，得到两条窗到 $k$ 的邻点的臂，以及一条 $k$ 到 $y$ 的臂。令靠 $k$ 的三腿均为正，配对放开后[移腿一格](../continuation/velocity.md#指定步的删边)。由 (4)，除 $v(d)$ 外，每对 $k,y$ 最多付 $C R^{-2+2e} d^{-2+e}$。若任一条窗臂的入步不存在，直接付 $w_k\lesssim R^{-3}/A$。少一条臂时用 $w_k A L(d)$，少两条时用 $w_k^2 G(k,y)\lesssim R^{-4}d^{-1}$，也都在上述价格内。若 $k=y$，保留 $P$ 的全部路径，仍删 $Q$ 的入步，两条臂直接用 (3) 首行，缺一臂时用 $w_k G(k,w)$。这些切口均保留所有已读停留，给定各臂、删步及端点可唯一接回。

故除已估例外，(2) 左侧上控为
$$
         C R^{1+2e}\sum_{\substack{l\lesssim R\\l\ {\rm 二进}}}
                        l^{1+e} v(l)
           \lesssim R^{3/2+3e}+R^{2+3e-1/400}.
$$
这就给出 (2)。

## 普通盒和的比较

令 $w=\mathbf1_{Q_R}/(R^3 A)$，则 $G(w,w)\asymp1$。固定充分大的 $C_0$ 时，按 $a$ 平均的 $\mu^a_{ww}(\mathcal C)$ 有固定正底。确实按[两块卷积](../traceaxis/color.md#一份公共的底层测度)是物理普通桥。离盒须经过六个坐标面之一，按[达到一个镜面的反射上界](../slow/march.md#前缀和内积)及窗求和，每面最多付 $C g_{\lfloor C_0 R\rfloor}/A^2\lesssim C/C_0$，常数不依赖 $C_0$。最后用[轴向尺度比较](../../continuity/prediction.md#逐点的尺度比较)。六面在周期图上可各带对面，先送热力学极限。

最后对 $a$ 和 $y$ 作 Cauchy，
$$
       1\lesssim
            \Big(\mathbb E_a\sum_y w_y\mu^a_{w y}(\mathcal C)\Big)^2
         \le \frac{C}{R^3 A^2}
                   \mathbb E_a\sum_y\mu^a_{w y}(\mathcal C)^2 .
$$
由 $R^3 A^2=X_R$ 得 (1)。这给[首达终窗平方和 (3)](../continuation/predict/growth.md#单个终窗的平方和)在 $p$ 接近一时所需的严格幂次余量。
