# 正场中的实扭角代价与实化学势增压

**研究推导，待复核。** 三维最近邻 XY 取 $\beta_\chi$。本页只用两处相隔固定倍率的标准柱，不要求全尺度柱界或磁场极限。记
$$
    X_s=\sum_{x\in Q_s}\langle s_0\cdot s_x\rangle_0,\qquad
    a_s^2=X_s/s^3,\qquad H_s=1/(s^3 a_s)
$$
为全格零场自由态的量。均匀场 $h=H_s$ 沿第一轴，常量格边相位为 $\mu e_1$，$e_1$ 在此指格子的一根轴。在自由立方体 $\Lambda$ 上记
$$
 Z_\Lambda(h,A)=\int
    \exp\left\{\sum_{\langle xy\rangle}\beta_\chi
           \cos(\theta_y-\theta_x+A_{xy})+\sum_x h\cos\theta_x\right\}d\theta .
$$
每条边按正向读一次。写
$$
  F_h(\mu)=\lim_{\Lambda\uparrow\mathbb Z^3}
     \frac1{|\Lambda|}\log\frac{Z_\Lambda(h,0)}{Z_\Lambda(h,\mu e_1)},\qquad
  D_h(\mu)=\lim_{\Lambda\uparrow\mathbb Z^3}
     \frac1{|\Lambda|}\log\frac{Z_\Lambda(h,-\mathrm i\mu e_1)}{Z_\Lambda(h,0)} .
$$
前一极限在任意实向量 $k$ 代替 $\mu e_1$ 时也存在，写 $F_h(k)$。实角配分正，跨边势有界，沿自由立方体分块即得。后一极限在 $h>0$ 时见[开口和周期的极限](../../../ising-to-o-n/work/lee/stiffness.md#开口和周期的极限)。两者的二次响应均用
$$
    \rho(h)=\frac{h^2}2\sum_x x_1^2 K_h(0,x),\qquad
    K_h(x,y)=\langle\sin\theta_x\sin\theta_y\rangle_h .
$$
下文实相位的上界直接在有限体积使用二阶量，不需要先证实相位热力学极限可微。

## 两处尺度的结论

取固定 $B<\infty$，$0<\eta,\delta<1$。若 $s$ 足够大且
$$
   \mathcal T_s\le B,\qquad X_{\lfloor\delta s\rfloor}\le(1-\eta)X_s,
      \qquad \mathcal T_{A s}\le B,                                 \tag{1}
$$
其中 $A$ 是一个充分大的固定整数，下界只取决于 $B,\eta,\delta$。则有
$$
 \boxed{\begin{aligned}
     \rho(h)&\asymp s^{-1},\\
     F_h(k)&\asymp s^{-3}\min(1,s^2|k|^2),
                         &&k\in[-\pi,\pi]^3,\\
     D_h(\mu)&\asymp \mu^2/s,
                         && |\mu|\le 1/s .
 \end{aligned}}                                                     \tag{2}
$$
常数可依赖 (1) 的固定参数。三项的**上界仅需 $\mathcal T_s\le B$**。若 $h$ 换成 $H_s$ 的任意固定倍数，结论与证明保持。若有全尺度柱界，最后一行在 $|\mu|\le1$ 的两侧同阶式改成 $\mu^2/s+|\mu|^3$。

特别，若[好柱上密度判据](../shell/ordered.md#选取两向返回)中的 $d(T)<p_-/2$，可在二进指标正上密度的子集上使用 (2)。确实取有正上密度的步 $i$，其柱界有统一常数，且 $X_{2^{i+1}}/X_{2^i}\ge1+\eta_0$，$\eta_0>0$。可将半径改为 $s=2^i$ 并在下界证明中用 $Q_{2s}\setminus Q_s$ 的增量，因 $X_{2s}\le C X_s$。对任意给定的最小间距，可取超过该间距的固定正整数 $l$，使这些步与其平移 $l$ 的交仍有正上密度。可将若干互距超过该间距的平移相加，对达到上密度的长区间上其和作二阶矩下界，即有某一对的交具正上密度。取 $A=2^l$ 即可。

## 一处尺度给两个全域上界

记 $P(h)$ 为无偏移齐次磁增压，$g(\mu)$ 为无场周期化学势增压。按[有限尺度磁压强 (3)](../../../ising-to-o-n/work/lee/equation.md#两个方向的比较)及磁化除以场不增，
$$
          P(2h)\le C_B s^{-3}.
$$
由[纯虚场切层 (5)](../../../ising-to-o-n/work/lee/potential.md#切成接线层)取层距 $8s$，有 $g(2/s)\le C_B s^{-3}$，同样可用 $2$ 的其他固定倍数。对 $[0,1/s]$ 用[联合凸性和倍增](../../../ising-to-o-n/work/continuity/pressure.md#联合凸性)，
$$
   D_h(1/s)\le \tfrac12[g(2/s)+P(2h)]-P(h),\qquad
   \tfrac12\rho(h)\mu^2\le D_h(\mu)\le4s^2\mu^2 D_h(1/s).
$$
最后一项先向上取二幂倍的 $\mu$ 进入 $[1/(2s),1/s]$，用 $D_h(2\mu)\ge4D_h(\mu)$ 和偶凸性。故 $\rho(h)\le C_B/s$ 且 $D_h(\mu)\le C_B\mu^2/s$。在全尺度柱界下，超过 $1/s$ 的部分直接用联合凸性上界和[临界三次增压](../../../ising-to-o-n/work/lee/series.md#化学势压强与横向质量)的下界，因 $D_h(\mu)\ge g(\mu)$。

对于 $F_h(k)$，在自由盒将常边相位改写为磁场方向逐点转动 $k\cdot x$。这个旋转磁场的配分至少为无场值，由无场下 Jensen 即得，所以 $F_h(k)\le P(h)$。另一方面[实相位的二次上界 (3)](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)和[各标签的相位曲率](../../../ising-to-o-n/work/lee/phase/rayleigh.md#标签相位与重定向)给
$$
     \log\frac{Z_\Lambda(h,0)}{Z_\Lambda(h,k)}
        \le \frac{h^2}4\sum_{x,y\in\Lambda} K_h^\Lambda(x,y)
                                                (k\cdot(x-y))^2 .
$$
每个固定 $h>0$ 时，[有限图的正场衰减](../../../ising-to-o-n/work/lee/screen.md#正场统一衰减)给出带二次权的可和上界。固定距离的内部点可用两种单调的点积与第一色二点相减取热力学极限。由立方对称得 $F_h(k)\le\rho(h)|k|^2/2$，即 (2) 的上界。

## 每个自由盒只用两枚磁腿

在 $\Lambda_0=Q_{10As}$ 上写 $G_0$ 为自由零场点积，$G$ 为全格自由点积。有常数 $b,c>0$ 使
$$
               G_0(x,y)\ge c a_s^2
                     \qquad(x,y\in Q_{\lfloor b s\rfloor}).         \tag{3}
$$
先由增量条件与[位置比较 (3)](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)，有 $G(\lfloor\delta s\rfloor e_1)\ge c_0 a_s^2$。于是 $G(y-x)\ge c_0 a_s^2$，只要 $6b<\delta$。若增量在 $s$ 至 $2s$，同样可取 $6b<1$。再把 $\Lambda_0$ 的外沿全钉正向，该图点积不小于全格，而其两点相对自由图的增加量至多为各自磁化的积，见[完整盒的比较](chord.md#在完整图上先放两色)。各磁化由[柱体一臂界](../../../ising-to-o-n/work/os/vector/twist.md#同样的柱体给出完整体积的一臂估计)至多为 $C\sqrt B a_{As}$，又 $a_{As}^2\le C a_s^2/A$ 由滑动红外界。取 $A$ 充分大得 (3)。

在 $\Lambda_0$ 里只把 $Q_{\lfloor b s\rfloor}$ 加上剂量 $h$。把累计实相位改写成逐点磁场角 $\psi_x=k\cdot x$。以该盒无场配分归一，记角全零及角为 $\psi$ 的新配分分别为 $Z_+,Z_\psi$。则
$$
        Z_+\le C,\qquad
        Z_+-Z_\psi\ge
             \frac{h^2}{4}\sum_{x,y\in Q_{\lfloor b s\rfloor}}
                     G_0(x,y)(1-\cos(k\cdot(x-y))).
$$
首项用同色 Wick 及 $h^2s^3 X_{2s}\lesssim1$。次项在复磁指数展开中，零场各磁字期望非负，每对共轭字在差中都给非负数，只留二阶。由 (3)，右侧至少为 $c\min(1,s^2|k|^2)$。事实上令 $N=2\lfloor bs\rfloor+1$，未加权和除以 $N^6$ 正是
$$
     1-\prod_{j=1}^3
            \left|\frac{\sin(N k_j/2)}{N\sin(k_j/2)}\right|^2 .
$$
在最大坐标上，$N|k_j|\le1$ 时按差值的平方平均估计，$N|k_j|\ge 2\pi$ 时用分母下界。中间的固定紧段上，$\sin(u/2)/(u/2)$ 的模严格小于一，按一致收敛即可。

因 $\log(Z_+/Z_\psi)\ge(Z_+-Z_\psi)/Z_+$，将互离的这些盒平铺到更大自由立方体，再补齐全部边和场，[实相位代价](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)只增。补图时固定的是普通边相位 $k$，各场边相位均为零。盒数除以总体积趋于 $|\Lambda_0|^{-1}$，所以得到 $F_h(k)$ 的全频下界。让 $|k|\downarrow0$，由上一节的 $F_h(k)\le\rho(h)|k|^2/2$ 反推 $\rho(h)\ge c/s$。再用 $D_h(\mu)\ge\rho(h)\mu^2/2$，即证 (2)。

此外，$hM(h)\asymp s^{-3}$ 由同一处柱与状态方程可得，故横向二阶矩长度 $\xi(h)=\sqrt{\rho(h)/(hM(h))}\asymp s$。这里没有将 $\xi$ 当成真实指数长度。
