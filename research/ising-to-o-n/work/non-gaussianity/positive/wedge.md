# 两侧的局部报告只付对角积分增量的小于一次幂

**研究推导，待复核。** 取[单面弱报告](../cascade/diagonal.md)的格盒和整面，分别用 $u,v$ 表两组逐点精度，$0\le u\le v$。本页将较近的报告对远处预测的影响转成整个对角积分的增量。关键是让每个局部观测自行选一份终点参考密度，向低精度投影这同一份密度，再用交换符号的不变和。

## 模型及结论

两侧的振幅分别记为 $q,q'$，按镜像编号。给定真平面 $\Pi$，两侧独立同分布，同[线性创新](innovate.md)。另要求全表满足 FKG 格条件，因而在任何严格正逐点乘权后，两独立样本的交换符号仍满足格条件。在三维最近邻球面铁磁的[偶周期磁化率端点](../../continuity/endpoint.md)先取热力学极限，$N=3,4$ 分成两块各至多两轴，取第一块的中心化平方长度作振幅，即可应用。这里无需 W 或二荷纪录。

从公共纯噪声布朗运动取 $y_i$，各位置独立，时间为 $v_i$。记
$$
   L_v(q)=\exp\sum_i(y_iq_i-v_iq_i^2/2),\qquad
   A_v(U)=\mathbb E[U L_v(q)\mid\Pi],\qquad
   G_v=\|A_v(1)\|,\qquad M(v)=\mathbb E_0 G_v .
$$
$\|\cdot\|$ 在 $\mathcal H=L^2(\Pi)$ 内计算。$\mathbb E_0$ 只积纯噪声。$U$ 是本侧有限个信号的有界实线性组合，也可含常数和额外未报告位置。

以 $C_v(U,U')$ 表两侧同时乘 $L_v(q)L_v(q')$ 后的归一协方差，其中 $U'$ 用另一侧同一系数。定义
$$
 \begin{aligned}
    Q_v(U)&=\mathbb E_0[G_v C_v(U,U')],&
      P_v(U)&=\mathbb E_0\|A_v(1+|U|^{2p+2})\|,\\
    \Delta&=M(v)-M(u)\ge0 .
 \end{aligned}
$$
这里 $p\ge3$ 为整数。则
$$
 \boxed{\qquad
    \sqrt{Q_v(U)}\le \sqrt{Q_u(U)}+C_p\Delta^{1/2-1/p}P_v(U)^{1/p}.
        \qquad}                                                    \tag{1}
$$
可先把 $U$ 除以所用的自然单位，再用 (1)。常数和报告数、信号维数、精度无关。特别 $M$ 的增量取所有新增位置的总贡献，没有为每个位置另付一份 $P_v$。当只把一个位置 $k$ 的精度增加 $ds$ 时，$d M=Q(q_k)\,ds/2$，见[共同场微分](../cascade/diagonal.md#共同场的精确微分)。

## 参考密度和导数能量

从 $u$ 到 $v$ 依次增加坐标，中途用 $s$ 作下标，$ds$ 表当前精度的增加量。$A_s(V)$ 是向量鞅，故 $G_s$ 是次鞅。简记 $P=P_v(U)$，有 $P\ge M(v)$。对 $0<\epsilon\le1$，令
$$
       r_v=G_v+\epsilon\|A_v(1+|U|^{2p})\|,\qquad
       r_s=\mathbb E_0[r_v\mid y_{\le s}].
$$

所以 $r_s\ge G_s+\epsilon\|A_s(1+|U|^{2p})\|$，且 $\mathbb E_0 r_v\le M(v)+\epsilon P$。以下在总质量 $\mathbb E_0 r_v$、密度 $r_v$ 的有限测度下积分，用 $\mathcal E$ 表示。设 $B_j=A_s(U^j)/r_s$，$0\le j\le 2p$。这是该测度中的向量鞅，逐 $\Pi$ 用 Hölder，再在 $\mathcal H$ 范数里用 Hölder 得 $\|B_j\|\le\epsilon^{-j/(2p)}$。当前活动位置 $k$，取 $dr_s=r_s m_*\,dy_k$ 于纯噪声下，则
$$
       dB_j=b_j\,d\widetilde W,\qquad
       b_j=A_s(U^j q_k)/r_s-m_* B_j,
$$
$\widetilde W$ 为换律后的布朗运动。可以逐段用普通高斯卷积求 $m_*$，信号有界使 $r_v$ 正且坐标对数导数有界。由二阶等距，
$$
 \begin{aligned}
    \mathcal E\int\|b_0\|^2 ds
         &\le 2(\Delta+\epsilon P)=:D,\\
    \mathcal E\int\|b_j\|^2 ds&\le C P/\epsilon\qquad(0\le j\le 2p).
 \end{aligned}                                                       \tag{2}
$$
第一式将末值 $\|B_0\|^2$ 换成一，再用 $1-x^2\le2(1-x)$。第二式在终点用 $\|B_j\|^2\le\epsilon^{-1}\|B_j\|$ 和 $|U^j|\le 1+|U|^{2p}$。

## 外积的矩

用 $\|x\wedge y\|^2=\|x\|^2\|y\|^2-\langle x,y\rangle^2$ 的规范。令
$$
          W_j=\sum_{h=0}^j\binom jh B_h\wedge b_{j-h}.
$$
则
$$
    \mathcal E\int\|W_0\|^2 ds\le D,\qquad
    \mathcal E\int\|W_{2p}\|^2 ds\le C_p P/\epsilon^3
$$
直接由 (2) 及 $\|B_j\|\le\epsilon^{-1}$ 得到。固定一份噪声记录，从当前两侧同乘似然的归一后验独立取两份样本。用上标 $*$ 表示第二份，撇表示镜侧。记 $S=U+U^*$，$\Delta q_k=q_k-q_k^*$。有
$$
   \langle W_j,W_l\rangle
       =\frac{G_s^4}{2r_s^4}\,
          \mathbb E_s^{\otimes2}[
              \Delta q_k\,\Delta q'_k\,S^j(S')^l].
                                                                    \tag{3}
$$
事实上先把 $B_0,b_0$ 的两个分子同时乘进 $e^{tU}$，做外积时 $m_*$ 的项消失。与参数为 $t'$ 的同样外积作内积，用给定真面后两侧独立同律展开行列式，即得 (3) 右侧把幂换成 $e^{tS+t'S'}$ 的形式。分别微分得 (3)。

给定两份样本的全部逐点无序对，$S,S'$ 已知，由[交换符号的格条件](../discovery/gap.md#一张非负密度)，$\Delta q_k\,\Delta q'_k$ 的条件均值非负。故 (3) 可按正测度使用。用 $2SS'\le S^2+(S')^2$，再用 Hölder 和外积的 Cauchy 不等式，
$$
  \|W_1\|^2\le \langle W_2,W_0\rangle
           \le \|W_0\|^{2-2/p}\langle W_{2p},W_0\rangle^{1/p}
           \le \|W_0\|^{2-1/p}\|W_{2p}\|^{1/p}.
$$
因此
$$
       \mathcal E\int\|W_1\|^2 ds
         \le C_p D^{1-1/(2p)}(P/\epsilon^3)^{1/(2p)}.             \tag{4}
$$

## 处理漂移

设 $R_s=B_0\wedge B_1$，$F_s=\mathcal E\|R_s\|^2$。以 $K=\epsilon^{-1/(2p)}$ 控制 $\|B_1\|$。外积求导给
$$
          dR_s=(W_1-2B_1\wedge b_0)\,d\widetilde W+
                                         b_0\wedge b_1\,ds .
$$
这里第二项没有固定符号。先用下列最大值估计，
$$
          \mathcal E\sup_s\|R_s\|^2
                         \le C(F_v+K^2D).                         \tag{5}
$$

确实用下标终、初标出 $v,u$，则
$$
     \|R_s\|\le \mathcal E_s\|R_{\rm 终}\|
                    +2K\mathcal E_s\|B_{0,\rm 终}-B_{0,\rm 初}\| ,
$$
其中 $\mathcal E_s$ 为条件期望。先以终值代替 $B_1$ 再取条件期望，比较 $B_0$ 的当前值和终值即得。用 Doob 及 (2) 给出 (5)。在任意停时 $\sigma$ 又有
$\mathcal E_\sigma\int_\sigma^v\|b_1\|^2 ds\le K^2$。取 $\|R_s\|^2$ 首次越过阈值处的停时并积分所有阈值，得
$$
    \mathcal E\int\|R_s\|^2\|b_1\|^2 ds
           \le K^2\mathcal E\sup_s\|R_s\|^2 .
$$
故对 $R_s$ 的平方用 Itô，再用 (2)、(4) 及 Cauchy，
$$
     F_v\le F_u+C_p D^{1-1/(2p)}(P/\epsilon^3)^{1/(2p)}
             +C K^2D + C K\sqrt{D F_v}.
                                                                    \tag{6}
$$
所有过程在有界信号的有限图上可直接积分，亦可先停在导数能量有界时再用 (2)。

## 回到原来的对角积分

由给定真面后的独立性，
$$
      F_s=\mathbb E_0\left[(G_s/r_s)^3 G_s C_s(U,U')\right]
                              \le Q_s(U).
$$
在终点有
$$
       0\le Q_v(U)-F_v\le 6\epsilon P .
$$
为证上界，先用 $1-(G_v/r_v)^3\le 3(r_v-G_v)/G_v$。再由
$\|A_v(U)\|^2/G_v^2\ge C_v(U,U')$
和逐点 Hölder，可令 $H=\|A_v(1+|U|^{2p+2})\|$，则
$$
   C_v(U,U')\le(H/G_v)^{1/(p+1)},\qquad
   \|A_v(1+|U|^{2p})\|\le 2G_v^{1/(p+1)} H^{p/(p+1)} .
$$
故上界成立。

当 $\Delta>0$，取 $\epsilon=\Delta/P$，则 $D=4\Delta$。由 (6) 解出 $\sqrt{F_v}$ 的上界，二次式 $x^2\le y^2+A+Bx$ 对非负量给 $x\le y+\sqrt A+B$。因而从 $F_u$ 到 $F_v$ 的平方根增长及终点误差都至多 $C_p\Delta^{1/2-1/p}P^{1/p}$。若 $\Delta=0$，令 $\epsilon\downarrow0$ 即可。

这里 $P_v(U)$ 保留真平面方向上的二阶范数。原图中 $U$ 的普通高矩有界尚不能给出这个量的上界。
