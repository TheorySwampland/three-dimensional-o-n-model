# 任意有限域的硬壁与空轴到壁的逆幂下界

**研究推导，待复核。** 三维最近邻，任意固定有限 $N\ge2$，$\beta\in\mathcal D_N$，$m_*(\beta)=0$。对任意有限 $U\subset\mathbb Z^3$、$x\in U$，以 $S$ 为全部外邻，以 $L$ 为全部接触 $S$ 的内点。记 $m_x(U)$ 为外邻全部钉成同一单位方向时 $x$ 在该方向上的均值。用零场平移不变参考态 $\pi$ 的单轴二点 $K$，令 $K(S,S)=\sum_{i,j\in S}K(i,j)$。则
$$
           \boxed{\qquad
           m_x(U)\ge c\frac{\sum_{j\in S}K(x,j)}{1+K(S,S)}
                   \ge \frac{c'}{1+K(S,S)} .
           \qquad}                                                  \tag{1}
$$
若 $U\subset x+Q_R$，$R\ge1$，则 $m_x(U)\ge cR^{-5}$。对 $U=x+Q_R$ 的普通立方盒有
$$
                       m_x(U)\ge cR^{-3}.                           \tag{2}
$$
无需增场单调性。平移不变性只用于参考核。

## 在大周期中给一整层小场

在足够大的偶周期图令 $V=\sum_{j\in S}X_j$，$M(t)=\langle X_x e^{tV}\rangle/\langle e^{tV}\rangle$。对 $0<t\le1$，
$$
 M(1)\ge tM(t)\ge t^2\langle X_xV\rangle
                           \exp[-t^2\langle V^2\rangle/2].
$$
第一步由[纵向场的半平面比较](terminal.md#一维半平面界)的 Schwarz–Pick，$M$ 在右半平面实部非负。第二步分子保留一次项，其余项按坐标的非负展开为非负。分母用单变量 Lee–Yang，见[两荷多项式逼近](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)，偶多项式归一化后逐因子用 $1+a t^2\le e^{a t^2}$ 即可。取 $t=(1+\langle V^2\rangle)^{-1/2}$，由[同步强场 (1)](limit.md)把 $S$ 上单位场改成硬钉，磁化至多损失 $e^N$ 倍。此时 $S$ 已把 $U$ 完全隔开，所得恰为 $m_x(U)$，再取周期极限。

第二个下界用[固定切面 (4)](../../../ising-to-o-n/work/continuity/cut.md#切面)。该式中若对固定 $U,x$ 的总系数严格小于一，则在所有充分大周期中将 $U,x$ 平移，反复使用同一切面，按距离每 $O(\operatorname{diam} U+1)$ 步得到一次固定比例的收缩。磁化率一致有界，矛盾。该切面的系数起先计内端点。最近邻二点的[单步转移](../../../ising-to-o-n/work/continuity/cut.md#邻点移动)和重数有界把和换到外端点上，得到 $\sum_{j\in S} K(x,j)\ge c$。

由[任意块最大相关界](../../../ising-to-o-n/work/continuity/maximal.md)有 $K(i,j)\le C/(1+|i-j|_\infty)$。这里用的是无磁化周期极限的混合性和反射正性。一般 $S\subset x+Q_{R+1}$ 给 $K(S,S)\le CR^5$。普通立方盒的外邻落在六张面片上，任一点到距离 $r$ 以内至多计 $C(1+r)^2$ 个点，故 $K(S,S)\le CR^3$。这证明了 (2)。

## 任意垂直外表下到内壁的横向读数

取[有理场外邻图](terminal.md)的 $U,S$，固定外邻垂直投影，保留自由的 $X$ 号，允许外部号任意铁磁接线和隐藏号，均不带纵向场。内点仍无场。用 $T_{xi}=\mu(X_xX_i)$ 记这张图的读数。则
$$
       \boxed{\qquad
          \max_{i\in L} T_{xi}\ \ge\
             \frac{c}{|L|\,|S|\,[1+K(S,S)]}.
           \qquad}                                                  \tag{3}
$$
特别普通立方盒取到一处 $T_{xi}\ge cR^{-7}$。这里只保留到某一处内壁的读数，还未指定方向。

确实，[有理变换 (1)](terminal.md#结论)用到的每个 $\mu(X_x\sigma_j)$ 都不超过
$$
           \sum_{i\in L}\mathbb E\!\left[
                |X_x|\mathbf1_{\{x\leftrightarrow i\}}\right]
                   \le C\sum_{i\in L} T_{xi}.
$$
给定全部垂直投影后，第一步因连接到外号须先到 $L$，连通用整张符号 FK，第二步用单点积分。具体地，给定其余投影时 $|X_i|$ 的均值有固定正下界，因为内点的入射作用有界。给定投影的自由符号二点随 $|X_i|$ 不减，故一维正关联可以补回此振幅，$i=x$ 时一样。穿边的内端重数有界。结合 (1) 即得 (3)。该估计允许对外部资料平均，先把 (3) 改写为内壁总和的下界，再平均及取最大值即可。

此外在这张实际图上，$x$ 到 $L$ 的开路概率至少为 $c\,m_x(U)/|S|$，因为所引有理变换中的每项都至多为同一事件的概率乘固定常数。只须第一次走到 $L$，这条路可留在 $U$ 中。对立方盒得到 $c R^{-5}$。没有把给定了不同纵向号的外表替代为这里的自由辅助号。
