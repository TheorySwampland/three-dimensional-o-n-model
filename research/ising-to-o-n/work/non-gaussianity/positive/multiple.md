# 正交镜像的近处报告与对角积分增量

**研究推导，待复核。** 对[两侧的外积估计](wedge.md)改用多项式插值和停时。允许两张、四张或八张镜像，要求用同一份报告。近项的窗口取非负系数，可以加任意常数。

## 设定

三维最近邻铁磁单位球面，$N=3,4$，取[周期磁化率端点](../../continuity/endpoint.md)，先取全格平移不变态。振幅 $q_i$ 仍取[两块试验](../cascade/switch.md)的中心化平方长度。沿 $d=1,2,3$ 张互相正交的坐标整面取一个开区域及其镜像，记 $m=2^d$。下标 $a$ 指一份镜像，局部坐标 $i$ 的读数为 $q_{ai}$。对任何只读起始区域内有限个振幅的有界实函数 $F$ 记
$$
          \mathcal N(F)=\left(\mathbb E_\mu\prod_{a=1}^m F_a\right)^{1/m}.
$$
这是半范数，且在非负函数上保序。第一张反射即给括号非负。对不同的 $F_a$，逐轴反射 Cauchy，先处理过的方向在下一次复制时仍为镜像，最后得出混合积绝对值至多为各自 $\mathcal N$ 的积。于是三角不等式由直接展开成立。这里不需要周期棋盘的极限。

沿用[单面记号](wedge.md#模型及结论)，以 $L_s$ 表单侧相对纯噪声的高斯似然，精度向量为 $s$，同一个位置在所有镜像上使用同一纯噪声。写

$$
      G_s(F)=\mathcal N(F L_s),\quad G_s=G_s(1),\quad
       g_s=G_s^m,\quad M(s)=\mathbb E_0 G_s .
$$
下标零只积公共纯噪声。以 $\pi_s$ 表 $\mu$ 乘全部 $m$ 份似然后的归一后验，$C_s$ 是其协方差。以下设
$$
   U=b_0+\sum_i w_i q_i,\qquad w_i\ge0,\qquad
   T_s(U)=\sum_{a<b} C_s(U_a,U_b),\qquad Q_s(U)=\mathbb E_0[G_s T_s(U)].
$$
$U$ 允许另读未报告的有限位置。后验保持振幅格条件，故上式各对贡献非负。

## 结论

取两组逐点精度 $0\le u\le v$。只增加第 $k$ 个位置的精度时，有 $\partial_{s_k}M=Q_s(q_k)/m$。令
$$
      \Delta=M(v)-M(u),\qquad
      P=\mathbb E_0 G_v(1+|U|^{2p+2}),\qquad p\ge3\text{ 为整数}.
$$
则
$$
 \boxed{\qquad Q_v(U)\le Q_u(U)+C_{m,p}\Delta^{1-2/p} P^{2/p}.\qquad} \tag{1}
$$
特别可以将 $U$ 取成直接的正平均除以自然单位。若要从小尺度改为大尺度的平均，可在撤去较近报告以后再比较两个平均的差。此式还要控制带单个高矩插入的 $P$，下文不预设其数值。

## 一种多项式插入的耗费

让精度逐个位置从 $u$ 走到 $v$，沿路径以 $ds$ 表当前第 $k$ 个位置精度的增加。对固定的严格正有界函数 $F$，$G_s(F)$ 是次鞅，因为 $F L_s$ 对每个信号是鞅而 $\mathcal N$ 为半范数。以 $\pi^F$ 表额外乘各份 $F_a$ 的后验。$X_a=q_{ak}$ 在新后验下由几何对称有共同均值 $b^F$。令 $T^F(X)=\sum_{a<b}\operatorname{Cov}^F(X_a,X_b)$。逐项求导给
$$
     \frac{dG_s(F)}{G_s(F)}=b^F\,dy_k+\frac1m T^F(X)\,ds .         \tag{2}
$$
这里 $dy_k$ 是纯噪声增量。直接对 $m$ 次方求导，交叉漂移为 $\sum_{a<b}\pi^F(X_a X_b)$，开根时减掉相应的均值积。特别 $T^F(X)\ge0$，因为 $G_s(F)$ 是次鞅。也可对 $\mathcal N((1+tq_k)F L_s)$ 用 $t=0$ 处的凸性。取 $F=1$ 即给 $M$ 的导数。没有要求额外插入后所有单独的协方差非负。

固定 $0<\epsilon\le1$，取
$$
       r_v=G_v+\epsilon G_v(1+|U|^{2p}),\qquad
       r_s=\mathbb E_0[r_v\mid y_{\le s}].
$$
显然 $r_s\ge G_s+\epsilon G_s(1+|U|^{2p})$。记 $dr_s=r_s b_*\,dy_k$，按[参考密度](wedge.md#参考密度和导数能量)可逐段使用 Itô。由 (2)，$G_s(F)^{2m}/r_s^{2m-1}$ 的相对漂移为
$$
              2T^F(X)+m(2m-1)(b^F-b_*)^2 .
$$
两项各自非负。取
$$
         F=F_t=\sum_{j=0}^{2p} (tU)^j/j!,\qquad
                  |t|\le\epsilon^{1/(2p)} .
$$
这是处处正的函数。对 $tU<0$ 由 Taylor 余项即得。又 $F_t\le C_p(1+\epsilon|U|^{2p})$，故 $G_v(F_t)\le C_p r_v$。积分非负漂移得到
$$
      0\le \int_u^v\mathbb E_0
        \frac{G_s(F_t)^{2m}}{r_s^{2m-1}} T^{F_t}(X)\,ds\le C_{p,m}P .
                                                                    \tag{3}
$$
被积式的分子为次数至多 $4pm$ 的实多项式，因为协方差的两份分母已消掉。固定 $p,m$，区间上取 $4pm+1$ 个等距点解插值，(3) 中 $t^{2p}$ 的系数绝对值就至多 $C_{p,m}\epsilon^{-1} P$。

## 无序对和停时

从 $\pi_s$ 独立取两份样本，以 $*$ 标出第二份，令
$$
     Z=\tfrac12\sum_{a<b}\mathbb E_s^{\otimes2}[
        (X_a-X_a^*)(X_b-X_b^*)\mid\text{逐点无序对}],\qquad
       S=\sum_a(U_a+U_a^*) .
$$
由[交换符号的格条件](../discovery/gap.md#一张非负密度)有 $Z\ge0$，均值 $T_s(q_k)$。$S$ 是无序对的函数。直到 $2p$ 阶，插值多项式的系数可用全部镜像上实际的指数 $e^{tU}$ 计算，故 (3) 给出
$$
       \int_u^v\mathbb E_0\left[
           \frac{G_s^{2m}}{r_s^{2m-1}} \mathbb E_s^{\otimes2} Z S^{2p}
                            \right] ds\le C_{p,m}P/\epsilon .       \tag{4}
$$
这里用两份差写协方差后，所有指数恰好合并到 $e^{tS}$。

取 $r_s\ge 2G_s$ 首次发生时刻，未发生时取终点，记作 $\sigma$。在停止前，(4) 的权不小于 $2^{1-2m}G_s$。由 Hölder 及 (2)，
$$
       \mathbb E_0\int_u^\sigma G_s
               \mathbb E_s^{\otimes2} Z S^2\,ds
                 \le C_{m,p}\Delta^{1-1/p}(P/\epsilon)^{1/p}.
                                                                    \tag{5}
$$

## 近项微分

在停止前有
$$
           \pi_s |U_a|^{2p}\le \epsilon^{-1},
$$
因为把 $|U|^{2p}$ 插在一份镜像上，混合积至多为 $G_s^{m-1}G_s(1+|U|^{2p})$。对 $i<j$，记 $K_{ia}=C_s(U_i,X_a)$，$\kappa$ 为 $\pi_s$ 的联合累积量。$G_s C_s(U_i,U_j)$ 的漂移除以 $G_s$ 后是
$$
   \sum_{a<b}\kappa(X_a,X_b,U_i,U_j)
      -\sum_a K_{ia}K_{ja}+\frac1m T_s(q_k)C_s(U_i,U_j).          \tag{6}
$$
可在分子 $g_s$ 加入 $e^{hU_i+lU_j}$ 并取对数。对数漂移为
$\sum_{a<b} C^{h,l}(X_a,X_b)-\frac12\sum_a \pi^{h,l}(X_a)^2$，
扩散系数为 $\sum_a\pi^{h,l}(X_a)$。取 $h,l$ 各一次导数，零点乘回 $G_s$，均值乘二阶导的项恰由共同均值 $b^1$ 乘扩散系数的导数抵消，得 (6)。

第二项非正，由 $U$ 的系数非负。把第一项对 $i<j$ 求和，令 $S_i=U_i+U_i^*-2\pi_s U_i$，用[四阶量的成对交换](../cascade/exchange.md#交换量)得到

$$
    \mathbb E_s^{\otimes2} Z\sum_{i<j} S_i S_j
                           -2T_s(q_k)T_s(U).
$$
后项可吸收 (6) 的最后一项。由于 $Z\ge0$ 且 $\sum_{i<j}S_iS_j\le (\sum_i S_i)^2/2$，总漂移除以 $G_s$ 后至多是
$$
       \mathbb E_s^{\otimes2} Z S^2+C_m\epsilon^{-1/p} T_s(q_k).
$$
按 (5) 积到 $\sigma$ 即得
$$
    \mathbb E_0[G_\sigma T_\sigma(U)]
       \le Q_u(U)+C_{m,p}\left[
            \Delta^{1-1/p}(P/\epsilon)^{1/p}+\epsilon^{-1/p}\Delta
                            \right].
$$

## 停止过早的部分

以 $E$ 表达到停止门槛，包括刚在终点达到的情形。因 $G_s$ 为次鞅，
$$
    \mathbb E_0[\mathbf1_E G_v]\le
        \mathbb E_0[\mathbf1_E r_\sigma]\le
          2\mathbb E_0(r_\sigma-G_\sigma)
                                      \le 2(\Delta+\epsilon P).
$$
在终点由混合积不等式，
$$
      G_v T_v(U)^p\le C_{m,p} G_v(1+|U|^{2p}).
$$
故终点 $E$ 上的 $Q$ 贡献至多 $C_{m,p}(\Delta+\epsilon P)^{1-1/p}P^{1/p}$。在其余部分停时值就是终点值，而 $T_\sigma(U)$ 处处非负。$\Delta>0$ 时取 $\epsilon=\Delta/P$，其余情形送 $\epsilon\downarrow0$ 即得 (1)。
