# 一枚弱窗到任意端的真实开路有二荷尺度的平均占据

**研究推导，待复核。** 用[指定两腿的矩阵上界](pairing.md)把零场两枚软端的二荷尺度传给已有非负纵场中的任意远端。远端的横向响应可以任意小，估计保留它的真实值。这里所读的是单份 XY 的实色开路。

## 有限图的换腿

用 $K=K_h$、$m=Kh$，$B_i(f,g)=\frac12\int(1-p_i^2)\,d\mu_{fg,h}$，下标 $0$ 额外表示撤场，$G=K_0$。对非负权 $f,y$，有 $K(i,f)>0$ 时，
$$
               B_i(f,y)\ge
                \frac{K(i,y)}{2K(i,f)}B_i(f,f).                    \tag{1}
$$
确实 $K(i,\cdot)^{\otimes2}-B_i\succeq0$，在 $K(i,f)y-K(i,y)f$ 上代入，并舍去 $B_i(y,y)$ 即得。

若取 $y=h$ 还可在单点上直接使用零场的 $B_{i,0}$。记 $k=K(i,f)$，$m_i k>0$，则
$$
      B_i(f,h)\ge
            \frac{m_i k}{2(k+m_i m_f)^2}B_{i,0}(f,f).               \tag{2}
$$
事实上 $\Phi_f=\sum_j f_j e^{\mathrm i\theta_j}$，$z_i=e^{\mathrm i\theta_i}$，按两枚 $i$ 腿中有几枚实际配到负腿，得
$$
  8B_{i,0}(f,f)=\langle z_i^2\bar\Phi_f^2\rangle_0
     \le\langle z_i^2\bar\Phi_f^2\rangle_h
     \le 8 B_i(f,f)+8m_f B_i(f,h)+m_f^2 B_i(h,h).
$$
第一步不等式用 Ginibre。末式中两枚直接互配有两种次序且每对给二。只有一枚直接互配时有四种选择，先抽出从两枚 $i$ 腿出发的这两条路，剩下的负腿必须接场，付 $m_f$。均无直接互配时先从两枚 $i$ 腿抽到场上，再付 $m_f^2$，见[带场复腿抽取](../amplitude/source.md#把二荷窗的矩带入正场)。应用 (1) 及交换 $h,f$ 后的同式就给 (2)。

## 三维的结论

取三维 $\beta_\chi$ 全格自由态，假设[非零全格距极限](../normalization.md)。写
$$
       a_s^2=G_\infty(0,se_1),\qquad
       b_s=\sqrt{\langle z_0^2\bar z_{se_1}^2\rangle_\infty},
                              \qquad \Gamma_s=s^3 b_s .
$$
取边长 $s$ 的体窗 $Q$，均匀概率 $f$。有限自由子图在 $LQ$ 内保持完整原格作用，外面可削弱。非负纵场 $h$ 只要求在 $Q$ 上有 $m_i\le\epsilon a_s$。$L$ 充分大、$\epsilon$ 充分小是与 $s$ 无关的常数。对抽路后的 $p$ 记
$$
                         D_Q=\sum_{i\in Q}(1-p_i^2).
$$
则对充分大的 $s$ 和任意非负端权 $y$，
$$
       \boxed{\qquad
                   \int D_Q\,d\mu_{fy,h}\ge c\,\Gamma_s K_h(f,y).
       \qquad}                                                      \tag{3}
$$
特别，归一取样后，路在 $Q$ 中访问的不同顶点数的均值至少为 $c\Gamma_s$。选取的起点权是 $f_i K_h(i,y)$，(3) 不是对任意已指定单点起步的结论。

## 保留软端占据

先取充分大的全格自由耗尽图，零场，在其中以 $\mu^\infty_{ff,0}$ 表示两软端之间的未归一路，以下写全格值时可先送自由极限。由[有限普通桥的二荷三点下界](../../embedding/association/harmonic-bridge.md#结论)与[二荷尺度比较](../pole/exponent.md#二荷维数的上界及取等代价)，
$$
                 \int D_Q\,d\mu^\infty_{ff,0}\ge c_0 a_s^2\Gamma_s .
                                                                    \tag{4}
$$
确实 $\int (1-p_i^2)\, d\mu^\infty_{xy,0}
=\langle z_i^2\bar z_x\bar z_y\rangle_\infty/4$，只要把 $i,x,y$ 限在 $Q$ 内三枚分离的固定比例小盒就足够。所需二荷合格性由 $b_l/b_s\le C_\rho(s/l)^\rho$ 对任意 $\rho>D_2$ 成立及 $D_2\le3/2$ 取得，参见[普通桥上占据](../amplitude/occupation.md#普通桥的二荷尺度与上占据)。非二进 $s$ 取相邻二进尺度，三点仍为固定倍率分离。

同一上占据估计给
$$
                 \int D_Q^2\,d\mu^\infty_{ff,0}
                                     \le C a_s^2\Gamma_s^2,         \tag{5}
$$
因为 $D_Q$ 至多为起步于该窗的步数加一，$\Gamma_s$ 有固定正常数下界。由[探针退出大盒](../channel/landing.md#两种端点的命中界)，离开 $LQ$ 的质量至多为 $C a_{\lfloor c Ls\rfloor}^2$，可令其在 $a_s^2$ 单位下任意小。保留窗内的路径在当前子图零场中逐路只会增重，因显式步因子相同，删除环境边使真空配分比只增。加 $h$ 时当前零场路权逐项下降，损失的总质量至多为 $m_f^2/2$。因此像[保留一份探针](../channel/landing.md#在有限柱内保留一份探针)那样，在全格留域测度和当前正场测度间取密度的较小者，丢失不超过
$$
               C a_{\lfloor c Ls\rfloor}^2+\epsilon^2 a_s^2/2 .
$$
这些比较都保留实际振幅标记。用 (5) 和 Cauchy，由 (4) 得
$$
           2\sum_{i\in Q}B_i(f,f)
                  =\int D_Q\,d\mu_{ff,h}\ge c_0 a_s^2\Gamma_s/2 .
                                                                    \tag{6}
$$

## 真实外端

取 $L$ 增大及 $\epsilon$ 减小后，可对 $Q$ 上每一行使用[弱窗单点下界](../amplitude/point.md#三维窗)，得
$$
               K_h(i,y)\ge c K_h(f,y),\qquad
               c a_s^2\le K_h(i,f)\le C a_s^2 .
$$
说明所有点均可保留。任意 $i,j\in Q$ 的全格零场实路退出 $LQ$ 的质量至多为 $C a_{\lfloor c Ls\rfloor}^2$，按[单点的外部截断](../amplitude/shell.md#临时闭合场边)即可。故对每一行都满足所引单点下界的好行条件。无需在 $Q$ 以外假设弱磁化。用 (1) 对 $i$ 求和，再用 (6)，得到 (3)。

若 $G_\infty(f,y)\le C K_h(f,y)$，由[上占据 (1)](../amplitude/occupation.md#普通桥的二荷尺度与上占据)和 Paley–Zygmund，还可得 $D_Q\ge c'\Gamma_s$ 的固定概率下界。这个附加可比性不能从 (3) 本身读出。特别对于两枚硬端之间的任意中段，仍需处理起点的选择和概率下尾。
