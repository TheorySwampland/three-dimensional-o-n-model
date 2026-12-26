# 由逐块实场和零场模长给化学势余项上界

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge2$，$\beta$ 在有序集内任一紧区间。写 $m=m_*(\beta)$、$\rho=\rho_*(\beta)$，$g(\mu)$ 为零场单平面化学势增压，$e=g^*$。用[同一平面实场的联合增压](ramp.md) $\mathcal P(\mu,H)$，$P(H)=\mathcal P(0,H)$。

## 结论

对 $N\ge3$ 和任一 $\eta>0$，在充分小的非零 $|\mu|,|v|$ 有
$$
  \boxed{\begin{aligned}
       c_\eta|\mu|^{3+\eta}
           &\le g(\mu)-\rho\mu^2/2 \le C_\eta|\mu|^{3-\eta},\\
       c'_\eta|v|^{3+\eta}
           &\le v^2/(2\rho)-e(v) \le C'_\eta|v|^{3-\eta}.
       \end{aligned}}                                                  \tag{1}
$$
两个差的对数指数恰为三。左侧已由[正场的超二次项 (3)](power.md#结论)给出。右侧的主要问题在 $N\ge5$，下面不假设振幅的正关联，也不假设加入场后化学势增压不减。

对 XY，有
$$
     0\le g(\mu)-\rho\mu^2/2\le C_\eta|\mu|^{13/4-\eta},\qquad
     0\le v^2/(2\rho)-e(v)\le C'_\eta|v|^{13/4-\eta}.               \tag{2}
$$
所有能量余项上界只须在定义中试 $\mu=v/\rho$。关于 $g$ 的二次下界见[全部温度的刚度系数](../../../ising-to-o-n/work/continuity/pressure-reverse.md#定理)。

## 场方向可以逐块另选

先在任意有限铁磁图上，固定一个内部平面 $P$，在各有向边加该平面的纯虚角 $-\mathrm i a_b$，反向读时取负。将顶点任意分块 $B$，在每块用同一单位方向 $u_B$ 施加实场 $H\ge0$。记相对无场无偏移配分的比值为 $Z(a,H u)$。若 $X$ 是 $P$ 内一根固定单位轴，有
$$
                     |Z(a,H u)|\le Z(a,H X).                       \tag{3}
$$
用边和场腿的幂级数及球面配对展开。每个局部配对的系数非负，闭路贡献为 $N-2+2\cosh b$，开路为 $u_B^{\mathsf T}\exp(-\mathrm i b T)u_C$，其中 $T$ 为该平面转动生成元，$b$ 为沿路按方向的角之和。对于实向量，平面内双线性项的模至多为 $\cosh b\,|Pu_B||Pu_C|$，由点积与有向面积的平方和公式。平面外至多为 $|P^\perp u_B||P^\perp u_C|$。合计至多为 $\cosh b$，齐次取 $X$ 时恰为此值。逐项取模即得 (3)，绝对收敛可先把有限个边矩阵的元素用统一常数上界。

在无场无偏移图上记 $z$ 为逐点 $P^\perp$ 投影，$G_z(a)$ 为给定 $z$ 后的条件圆周角流对数矩母函数。于是 $Z(a,0)=\mathbb E_0 e^{G_z(a)}$。记 $S_B=\sum_{i\in B}s_i$ 及 $\Phi_N(t)=\int_{S^{N-1}}e^{t u_1}\,d\sigma(u)$。有
$$
              Z(a,H X)\ge
                  \mathbb E_0\left[e^{G_z(a)}
                            \prod_B\Phi_N(H|S_B|)\right].           \tag{4}
$$
事实上先把各 $u_B$ 的平面投影改为 $|Pu_B| X$，其余分量不动，(3) 仍适用。给定 $z$，余分量场贡献为正实常数因子。剩下是一个条件 XY 图，场沿同一轴，强度非负。由[条件圆周的纯虚偏移单调性](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)，其有场有偏移的配分至少为有场无偏移配分乘 $e^{G_z(a)}$。无偏移时，将这些场的平面投影从同向恢复至原各自方向不会增大配分，以角 Fourier 的非负系数取模即可。合并得
$$
                 Z(a,H X)\ge \mathbb E_0
                    \left[e^{G_z(a)+H\sum_B u_B\cdot S_B}\right].
$$
对各 $u_B$ 独立均匀平均，得 (4)。这里未将方向选择依赖于偏移图中的自旋样本。尤其 $N$ 为奇数时，平面外仍可全部保留。

## 倍增和负矩

写 $F=\sum_B\log\Phi_N(H|S_B|)$。条件圆周的[共同无向图比较](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)给 $G_z(2a)\ge4G_z(a)$。用 Hölder 和 (4) 得
$$
   Z(a,0)^4
       \le \mathbb E_0 e^{G_z(2a)+F}
                       \big(\mathbb E_0 e^{-F/3}\big)^3
       \le Z(2a,H X)\big(\mathbb E_0 e^{-F/3}\big)^3 .               \tag{5}
$$
在边长为 $2L$ 的任意正整数倍的周期立方盒中，按边长 $L$ 的立方块平铺，$L$ 为二次幂。取时间边常偏移 $\mu$，其余为零。球冠积分给 $\log\Phi_N(t)\ge t-C_N\log(2+t)$，故
$$
               F\ge H\sum_B |S_B|-
                         C_N V L^{-3}\log(2+HL^3).
$$
对 $0<\delta<1/4$ 及 $H/3\le L^{-2-2\delta}$ 用[零场负指数矩 (2)](shortage.md#结论)。将 (5) 取对数，除以 $V$，在固定 $H,\mu,L$ 下取体极限得
$$
 \boxed{\quad
    4g(\mu)\le\mathcal P(2\mu,H)-mH
         +C_\delta\left[H L^{-1+\delta}
                            +L^{-3}\log(2+HL^3)\right].
      \quad}                                                       \tag{6}
$$
这里体极限按[联合压强的正转移](ramp.md#定宽截面的两个方向)，时间周期的幂迹对数除以体积与无限时间的差至多为 $C/M$，$M$ 为时间周期。确实保留一次迹，其余幂取范数即可，迹和范数的对数均为横截面积阶。

## 场的选择

取充分小的固定 $\epsilon>0$，令 $H=|\mu|^{2-2\epsilon}$，则 $2|\mu|\le H^{(1+\epsilon/2)/2}$。由[联合压强展开 (2)](power.md#结论)，
$$
       \mathcal P(2\mu,H)\le mH+2\rho\mu^2+C_\epsilon H^{3/2}.
$$
取 $L$ 为不超过 $H^{-1/(2+2\delta)}$ 的最大二次幂，(6) 的余项至多为
$$
        C_\delta\left[
          H^{1+(1-\delta)/(2+2\delta)}
                + H^{3/(2+2\delta)}\log(2/H)\right].
$$
取 $\delta,\epsilon$ 足够小即得 (1)。

对 XY 可在整图用同一源强单调性，直接有 $g(\mu)\le\mathcal P(\mu,H)-P(H)$。在[联合压强展开 (2)](power.md#结论)中 $N-2=0$，两份与 $\mu$ 无关的场项全部抵消。余项为 $O_{\epsilon,\delta}(H^{13/8-\delta})$，取前述 $H$ 即得 (2)。

以上未确定 (1) 的三次项系数。整个上界只在有序紧区间使用，离开此区间时 [模长负矩](shortage.md) 的常数及[有场联合展开](power.md)的尺度都可能退化。
