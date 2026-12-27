# 三、四分量的原始平面表上，冻结后任意弱易轴有序

**研究稿，待独立复核。** 固定三维最近邻 $N=3,4$，$\beta\in\mathcal D_N$ 且 $m_*(\beta)=0$。在该温度的真零场平移不变态 $\pi$ 上取任一固定二维坐标平面，读出 $a_i=|\Pi_P s_i|^2$。在这张表上作自由圆周，写 $X_i=\sqrt{a_i}\cos\theta_i,\ Y_i=\sqrt{a_i}\sin\theta_i$。指数为
$$
             \beta\sum_{ij}(X_i X_j+Y_i Y_j)
                          +\sum_i(u X_i^2+h X_i).
$$

## 结论

对 $\pi$ 几乎每张表，同时对每个 $u>0$ 及每个 $x$，
$$
        \boxed{\quad
          \lim_{h\downarrow0}\lim_{D\uparrow\mathbb Z^3}
                      \langle X_x\rangle_{D,a,\beta,u,h}>0 .
           \quad}                                                     \tag{1}
$$
抽表时普通键沿所有分量均为原强度 $\beta$，无易轴、无场，冻结后的普通键也使用原强度。这去掉了[互补平面先减键](../enhancement/order.md)的要求。**易轴仍加在条件圆周内**。未证明去掉易轴、只增强冻结圆周的两种普通键足够，也没有据此断言真实球面变温后有序。

## 从零场符号表到条件圆周

考虑偶周期，先取 $0<s,v,b\le1/4$，稍后依 $u$ 选定，令 $\gamma=\beta+s$。在原表上按普通强度 $\gamma$、单点项 $v\cos^2\theta_i$、无场抽取 $c_i=|\cos\theta_i|$。记 $r_i=\sqrt{a_i}c_i$。由[撤掉抽表场后的小盒磁化](sign.md#结论)及局部密度，满足[符号迭代](../enhancement/iterate.md#从固定小盒的符号磁化到有序)的两条假设。具体任意 $k$ 个不同点上 $\prod r_i^{-9/10}$ 的均值一致有界，先给定 $a$ 用条件角单点密度，再用外层的 Beta 单点密度即可。因而在普通边 $(\gamma+b)r_i r_j$、场 $h r_i$ 的符号图上，对所有固定 $h>0$ 有
$$
          \liminf_\Lambda\mathbb E[r_0\langle\sigma_0\rangle]
                                             \ge c(s,v,b)>0 .        \tag{2}
$$
起始下界来自小盒里至少一个好点，沿 $h\mapsto h^{26/25}$ 迭代的误差可和。这里不在固定周期上撤场。

对给定 $a$，令 $T_a(J,K,t,w)$ 为条件圆周在边 $JX_i X_j+K Y_i Y_j$、单点项 $tX_i^2+w\cos^2\theta_i+hX_i$ 下的 $X_0$ 均值，按原周期表平均记作 $\bar T$。固定 $a$ 时，$c$ 律是两套符号配分乘积并乘单点权，满足格条件。沿 $J$ 增大、$K$ 减小、同向场加大时 $c$ 表随机增大。因此 $\bar T(\gamma+b,\beta,0,v)$ 至少为 (2) 中的有限体积读数。这里第一步已经将 $Y$ 键由 $\gamma$ 降回 $\beta$。

## 退回剩余键强

在 $\beta\le J\le\beta+1,\ K=\beta,\ 0\le t,w,h\le1$ 上用[纵键及角势比较](../enhancement/order.md#归还增强)，得
$$
          0\le\partial_J T_a\le C_1\partial_w T_a,\qquad
          0\le\partial_w\bar T\le C_2\partial_t\bar T.
                                                                      \tag{3}
$$
首式将普通键前的实际长度乘积保留，故局部减半比较无需小长度的下界。第二式是在每个点上把相应协方差乘活动配分平方后用非负幂级数，将 $a_i<1/2$ 部分提升至 $[1/2,3/4]$，见[角图的单点费用 (5)](../disorder/four.md#一组局部代价)。只需原表单点条件落在该区间的概率一致离零，三、四分量均满足。

可设 $u\le1$。取 $s,v,b>0$ 足够小使 $w_*=v+C_1(s+b)\le1,\ C_2 w_*\le u$。沿 (3) 先降 $J$，再退 $w$，有
$$
         \bar T(\gamma+b,\beta,0,v)
                   \le\bar T(\beta,\beta,0,w_*)
                   \le\bar T(\beta,\beta,u,0).
$$
故最后一个量在周期极限仍有与 $h$ 无关的正下界。对固定 $h$ 用[平均自由截断](../enhancement/frozen.md#送到自由图)，在 $h/2$ 取左边的周期下界，改在 $h$ 读自由盒，只付 $C/(Rh)$。先送周期再送盒长，然后撤去 $h$，得到 (1) 左边对 $\pi$ 的平均严格为正。

## 逐张表

固定 $h>0$ 的自由极限由角 Ginibre 存在，且可按单调性撤场。全格上任一相邻 $i,j$ 的单位余弦均值满足
$$
             m_i\ge\langle\cos\theta_i\cos\theta_j\rangle m_j
                        \ge c_\beta\sqrt{a_i a_j}\,m_j .
$$
第一步由 Ginibre 及给定绝对余弦后的符号非负性，第二步只留单边。几乎处处每个 $a_i>0$，故固定 $u$ 的正性在全格传播，成为平移不变事件。由[零磁化点平移不变态的混合性](../resample/mass.md#无磁化发散点)，该事件概率为一。再取可数个趋于零的 $u$ 并用单调性即证 (1)。在 $u=0$ 时，原球面真场的半径表支配无场表，因而条件圆周的正场均值按无场表平均至多为真实周期均值，撤场后为零。这里用两块方向数均至多二的格条件及同向场配分比。
