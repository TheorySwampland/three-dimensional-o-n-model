# 任意磁聚点上的内在热方向

**原格及逐聚点推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。使用相图研究的[真键相对幂](../../../../phase-diagram/work/scalar/power.md)和[固定局部单态的一维余项](../../../../phase-diagram/work/scalar/local.md)。这里把第二项改成对起始格长一致的估计。因而在一条经过非固定场的实际尺度段内，可以在两枚读数都随格距变化时换用同一个方向。

## 结论

$Q_s$ 为最大模格盒，$B_r$ 为欧氏开球，$P_r$ 给定 $B_r$ 外全体真角。以 $U$ 表从原点起的一条最近邻键的自旋点积减去其均值，$D(r)=\|P_r U\|_2$。写 $Y_N$ 为[方差单位的原格场](fixed.md)，$K$ 为其磁聚点集，$F\subset K$ 为伸缩不动场。若 $Y_N\to P\in K$，则有单由 $P$ 决定的 $e_P(r)$ 和 $a_P(r)$，使
$$
 \boxed{\begin{gathered}
         P_{rN} U/D(N)\ \longrightarrow\ e_P(r),\qquad
         D(rN)/D(N)\ \longrightarrow\ a_P(r)=\|e_P(r)\|_2>0 ,\\
         E_P[e_P(r)\mid \mathcal M_P(B_t^{\rm ext})]=e_P(t)
                                 \quad(0<r<t),\qquad a_P(1)=1 .
 \end{gathered}}                                                     \tag{1}
$$
第一项是按[整球预测](../../../../phase-diagram/work/scalar/history.md)的强二阶收敛，$e_P(r)$ 属于该球的磁芽。$a_P$ 连续，按归一伸缩 $S_u$ 满足
$$
              a_P(rs)=a_P(r)\,a_{S_{\log r}P}(s).
                                                                    \tag{2}
$$

在 $P\in F$ 上，$a_P(r)=r^{-d(P)}$，$e_P$ 即首中性标量的归一球外插入。其余 $P$ 上 (1) 只给相容方向和该方向的尺度比。

## 允许两端同时变尺度的比较

取 $d_+=\sup_{P\in F}d(P)<\rho<3$，其中 $d(P)$ 为[首中性维数](../oddgain/band.md)。固定两枚非负非零径向光滑窗，支在单位球内两道互离、避开零点的薄层上，以 $s$ 为格长，取中心化实点积 $W_s$，按[正窗的二点定标](../../../../phase-diagram/work/scalar/plant.md#建立一份可以一直用的记录)。

以下 $A$ 可以取 $U/D(s)$，也可以取 $W_s$。后一种只在 $s$ 足够大、$Y_s$ 离 $F$ 足够近时使用。写 $D_A(t)=\|P_t A\|_2$。两者有相同的上盖
$$
      D_A(2s)\asymp1,\qquad
      D_A(t)\le C(R/t)^\rho D_A(R)\qquad(2s\le t\le R).
                                                                    \tag{3}
$$

第一种由[真键相对幂 (1)](../../../../phase-diagram/work/scalar/power.md)。第二种用该文[排除回落 (2)](../../../../phase-diagram/work/scalar/power.md#排除先积累后丢失的记录)。若失败，可取 $s_i\to\infty$、$Y_{s_i}\to P_0\in F$ 及违背任意常数的半径对。对每个固定 $j\ge1$，有
$$
            \liminf_i 2^{j\rho}D_{W_{s_i}}(2^j s_i)
                         \ge c_{P_0} 2^{j(\rho-d(P_0))}.
$$
这里用首标量的严格正耦合。故只能在 $R_i/s_i\to\infty$ 时失败，且到 $R_i$ 为止的 $(t/s_i)^\rho D_{W_{s_i}}(t)$ 最大值趋无穷，末值除以最大值趋零。这个现象已被排除。这里 $s$ 只决定两枚窗的宽度，可为任意正整数。检验此前最大值及末值时半径取二幂即可，真预测范数单调，固定 $j$ 的下界在邻近二幂上至多损失固定倍。

两类 $A$ 还在尺度 $s$ 满足[有限矩传递的起始条件 (3)](../../../../phase-diagram/work/scalar/transfer.md)，可用任意固定阶矩和任意固定个差分，取 $b(s)=1$。对 $W_s$ 直接对窗差分。对 $U/D(s)$ 先在长度一开始，以 $D(t)$ 作单位传至 $s$ 的各固定倍数，再用真键相对幂。因而用到的是局部自由壁上**预测后**的起始控制。

### 两枚读数互换

用另一类作 $V$。有 $\xi>0$，对 $R\ge 4s$，
$$
 \boxed{\quad
        D_V(R)\lesssim D_A(R),\qquad
        \operatorname{dist}_{L^2}
             (P_R V,\mathbb R P_R A)\lesssim (s/R)^\xi D_A(R).
        \quad}                                                       \tag{4}
$$
两种顺序都可用。下面列出[把最坏尺度退到不动场](../../../../phase-diagram/work/scalar/local.md#把最坏尺度退到不动场)所需的统一性。

写 $R_j=2^j s$。用 $P_{R_j}V$ 对 $P_{R_j}A$ 作正交投影，系数为 $c_j$，余项范数除以 $D_A(R_j)$ 为 $b_j$。从一个充分大的固定 $j_0$ 起有
$$
     |c_{j+1}-c_j|\lesssim b_j,\qquad
           b_l D_A(R_l)\ge b_j D_A(R_j)\quad(l\le j).
$$
首项由嵌套性、(3) 和最小距离的定义得到。$|c_{j_0}|+b_{j_0}$ 一致有界。固定 $0<\xi<\xi'$，使 $\rho+\xi'<3$ 且 $\xi'$ 小于首单态到其余内部不变非真空谱的统一距离。

若 $2^{\xi j}b_j$ 无界，沿反例列取到此前最大值的 $k\to\infty$，并使 $Y_{R_k}$ 趋于某一聚点。取趋于无穷的 $m=o(k)$ 充分慢，令 $l\le k-m$ 取到 $2^{\xi' j} b_j$ 在此以前的最大值。由上式及 (3)，
$$
     2^{\xi'l}b_l
         \ \ge\ c\, 2^{\xi' k-(\rho+\xi')m}b_k,\qquad
         b_l\le 2^{\xi(k-l)}b_k .
$$

故 $k-l\in[m,Cm]$，$2^{\xi'l}b_l\to\infty$。因[每条极限轨道向内只聚到不动场](../../../../phase-diagram/work/scalar/orbit.md#每条极限轨道的两端)，预先按此 $C$ 选 $m$ 后，$Y_{R_l}$ 的聚点都是不动场。记其中一份为 $P'$。依[正中性记录](../../../../phase-diagram/work/scalar/unit.md)，$P_{R_l}A/D_A(R_l)$ 强趋于 $P'$ 的首标量。对 $W_s$ 用 (3)，对真键用单键原有历史。两者都有固定倍率下的相应范数比。

在全部半径上用同一读数 $G=(V-c_l A)/(b_l D_A(R_l))$。由逐档投影系数差求和，$j_0\le j\le l$ 时
$$
         \|P_{R_j}G\|_2
           \le C 2^{\xi'(l-j)}D_A(R_j)/D_A(R_l)
           \le C'2^{(\rho+\xi')(l-j)} .
$$
另有 $1+|c_l|\le C 2^{\xi'l} b_l$，故在尺度 $s$ 两类起始预测的常数只放大到 $O(2^{(\rho+\xi')l})$。有限个初始档用 (3) 和各自的二阶上界。取 $b(n)=(R_l/n)^{\rho+\xi'}$，先用球外包住单镜测试，再以[有限矩传递 (4)](../../../../phase-diagram/work/scalar/transfer.md)取各固定内比例的三阶矩。故[球外强二阶预紧](../../../../phase-diagram/work/scalar/line.md#固定场中的矛盾)仍适用。

在半径 $2^{-a}$ 固定时先取极限，前一式保留的实际范数比给 $C2^{a(\xi'+d(P'))}$。故在单位球得到一枚范数一、正交于首层又只能在首层的向量，矛盾。于是 $b_j\lesssim 2^{-\xi j}$，对系数差求和也有 $|c_j|\le C$。由 (3) 和嵌套投影把结论传到任意中间半径，得到 (4)。

因两种顺序都有 (4)，两单位向量至多相差 $C(s/R)^\xi$ 和一个实符号。可以取同号，即
$$
       \left\|\frac{P_R W_s}{D_{W_s}(R)}
                   -\frac{P_R U}{D(R)}\right\|_2\le C(s/R)^\xi .
                                                                    \tag{5}
$$
只须排除 $R/s\to\infty$ 上取负号的列。取共同的收敛磁场子列，按两类历史得到单位球外强二阶极限。两向量如果互为相反数，则其与任一支在球外、窗非负、中性复磁词实部的配对都为零。因为中心化的真键与正窗同这些词的配对都逐项非负，由 Ginibre 即得。所有磁窗多项式经内部平均后都可写成上述测试的实线性组合，光滑窗分正负时可用两份非负光滑窗相减。由磁窗的指数矩及球外可测性，两向量都为零，违反范数一。倍率有界时放大常数即可。

## 在同一磁场内恢复

沿 $Y_N\to P$ 固定 $r>0$。对小 $\lambda>0$ 令 $s=\lfloor\lambda N\rfloor$。在 $N\to\infty$ 后，$Y_s\to S_{\log\lambda}P$。故对每个充分小的固定 $\lambda$，由整轨的内端结论可在列尾使用 (3)–(5)。记 $W_\lambda^P$ 为在 $P$ 上以长度 $\lambda$ 读同一对光滑窗后中心化的点积。整体乘任意正数均可。$P_r^P$ 表给定该场半径 $r$ 的球外。

对 $R=rN$ 先固定 $\lambda$ 取极限，由[球外强投影](../aperture/germ.md)及窗的实矩收敛，
$$
          \frac{P_R W_s}{D_{W_s}(R)}
                   \longrightarrow
          w_P(r,\lambda)=
          \frac{P_r^P W_\lambda^P}{\|P_r^P W_\lambda^P\|_2} .
$$
分母非零由 (3) 及固定倍率的磁单位比较。于是 (5) 使真键的单位方向唯一，且
$$
      \left\|\frac{e_P(r)}{a_P(r)}-w_P(r,\lambda)\right\|_2
                              \le C (\lambda/r)^\xi .               \tag{6}
$$

对 $r<t$，把真键在 $r$ 处的单位方向继续预测到 $t$ 外。由嵌套及[球面投影的相容性](../aperture/germ.md)，其范数恰为 $D(tN)/D(rN)$ 的极限，由[相对幂](../../../../phase-diagram/work/scalar/power.md)在固定倍率下严格为正。这样也唯一确定了 $a_P(r)$ 和 $e_P(r)$。真键位置移动有限格或换方向不影响结论，后一项还可直接用 (5)。这给 (1)。

取 $r_i\to r>0$ 时，原格球外的 $o(1)$ 厚度误差可由相邻固定半径的投影夹住。极限场上从两侧逼近的球外投影都强收敛，由[共同面芽 (1)](../aperture/germ.md)和嵌套性。对真键先以一只更小的球外单位预测替换，再按有界连续磁柱二阶逼近；由 (1) 及固定倍率上盖，仍可如此夹住。因此 $N$ 和 $r$ 同时变化也有 (1)。用磁柱与范数作对角逼近，$a_P(r)$ 对 $(P,r)$ 联合连续，$e_P(r)$ 在磁柱配对与范数的意义下同样连续。在半径 $rN$ 换单位再用 (1) 即得 (2)。

于是对任意越来越长的连续二进段，若 $Y_{2^k}$ 的经验概率趋于 $\mu$，则该段
$$
       -\log_2\big(D(2^{k+1})/D(2^k)\big)
$$
的平均趋于 $\int_F d(P)\,d\mu(P)$。这是 (2) 在[长窗支集](fixed.md#移动长窗内的原格场)上的限制。热方向在整条轨道上由磁律给出，尚未证明全部不动场或它们的热维数相同。
