# 正纵场下每个格点频率的流压强与两种极化

**研究推导，待复核。** 三维临界最近邻自由 XY，假设全尺度标准柱曲率有界。取[盒和单位](helical.md) $a_s^2=X_s/s^3,\ h=H_s=1/(s^3a_s)$，均匀场沿第一轴。设 $s$ 有一次确定的盒和增长
$$
             X_{\lfloor\delta s\rfloor}\le(1-\eta)X_s,
                 \qquad 0<\eta,\delta<1 .                           \tag{1}
$$
不要求磁场极限。上界不需要 (1)。对于 $k\in[-\pi,\pi]^3$，令
$$
  d_i(k)=2\sin(k_i/2),\quad q=|d(k)|,\quad p=q+s^{-1},
       \qquad u=u_\parallel+u_\perp\in\mathbb C^3,
$$
下标是对实方向 $d(k)$ 的平行和正交投影，与自旋分量的纵横无关。$q=0$ 时约定 $u_\parallel=0$。定义
$$
              \mathcal B_s(k,u)
                   =p|u_\perp|^2+\frac{|u_\parallel|^2}{s^3 p^2}.
$$

## 原格的两侧比较

在自由立方体 $\Lambda$ 上，用整数 Fourier 流 $I$，含第一轴场到公共幽灵点的边。取实边表
$$
 A_i(x)=\Re\!\left[u_i
             e^{\mathrm i(\alpha+k\cdot(x+e_i/2))}\right].
$$
只在普通边加相位。记 $\langle\cdot\rangle_\alpha$ 为 $\alpha$ 对 $[0,2\pi]$ 的均匀平均。令
$$
 \begin{aligned}
 V_h(k,u)&=\lim_{\Lambda\uparrow\mathbb Z^3}
         |\Lambda|^{-1}\left\langle E_{\Lambda,h}(A\cdot I)^2
                                                        \right\rangle_\alpha,\\
 D_h(k,u)&=\lim_{\Lambda\uparrow\mathbb Z^3}
         |\Lambda|^{-1}\left\langle\log E_{\Lambda,h} e^{A\cdot I}
                                                        \right\rangle_\alpha,\\
 F_h(k,u)&=\lim_{\Lambda\uparrow\mathbb Z^3}
         |\Lambda|^{-1}\left\langle-\log E_{\Lambda,h}e^{\mathrm i A\cdot I}
                                                        \right\rangle_\alpha .
 \end{aligned}
$$
三份极限均存在。在 $s$ 充分大时，
$$
 \boxed{\begin{aligned}
    V_h(k,u)&\asymp\mathcal B_s(k,u) &&(u\text{ 任意}),\\
    F_h(k,u)&\asymp D_h(k,u)\asymp\mathcal B_s(k,u)
                                     &&(|u|\le c_* p).
 \end{aligned}}                                                     \tag{2}
$$
常数不依赖 $s,k,u$，$c_*>0$ 固定充分小。$D_h$ 上界和 $F_h$ 下界在小剂量外没有如此断言。若 $h$ 改为任意确定非齐次表，$c H_s\le h_x\le C H_s$，上下比较对体积极限上下限仍成立，常数可再依赖 $c,C$。

对齐次场，若以 $\widehat{\mathcal K}_h(k)$ 记全格普通边流的协方差矩阵，按边中点作 Fourier 变换，则
$$
            V_h(k,u)=\tfrac12 u^*\widehat{\mathcal K}_h(k)u .
$$
因此 (2) 给出对任意有限支撑表的二次型上下界，只须将 $2\mathcal B_s(k,\widehat A(k))$ 对频率积分。可测的纵场腿已包括在定律里。高频的平行分量不能按零场的无散约束删去。

先说明基本事实。有限图实相位的配分比严格正，[实角代价](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)、二次型和[虚角增压](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)均随每条边强不减，且在独立盒的并图上相加。因此在每份定义中，任一小立方的相位平均单位体积量均给极限下界。确实将其平铺到大立方，平移只改变 $\alpha$，余部可舍。反向直接取上确界即得极限。逐边取模及[整数流比较 (3)](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)给有限性及
$$
                 0\le F_h\le V_h/2\le D_h.                         \tag{3}
$$
固定正 $h$ 时，普通边协方差除去同边项，是两枚实际角流二点的负值。[正场奇词的开路上界](../../../ising-to-o-n/work/large-charge/smoothfield.md#齐次场的全格转移)和[正场一致衰减](../../../ising-to-o-n/work/lee/screen.md#正场统一衰减)控制绝对尾。用有限盒内点极限即得所称 Fourier 公式，$1/2$ 来自相位平均。局部角词收敛也可将其写为有限个角色，用角共轭及 Ginibre 耗尽。非齐次版本直接用增边比较。

## 上界

用 $l=\max(1,\lfloor c_1/p\rfloor)$，$c_1\in(0,1)$ 固定。若 $l$ 有界，裸的 $\log E e^{A\cdot I}\le \sum_e J_e(\cosh A_e-1)$ 已给 $C p|u|^2$。否则把 $A$ 作内外一致的光滑格点单位分解。每块支在半径 $l$ 内，$j=0,1,2$ 阶差分至多 $C|u|l^{-j}$，因 $|k|l\le C$。用固定多个颜色使同色块的四倍盒互离。按颜色作 Hölder，对每色将各块三倍盒以外的站点全钉第一轴，各块即独立。纯虚偏移增边保证该操作只增加上界。每一块除以 $C l|u|$ 后，可用[自然强度背景的局部指数矩](../../../ising-to-o-n/work/xy-cft/smoothing/bias.md)，因 $h\le H_l$。在 $|u|\le C_2 p$ 下，单块的对数矩母函数至多 $C_{C_2} l^2 |u|^2$，由偶对称及固定更大剂量的指数矩即得。只要固定 $s,k$ 后送体积，每体积的块数至多 $C/l^3$，故
$$
                         D_h(k,u)\le C_{C_2} p|u|^2 .
$$
若 $q\le s^{-1}$ 两种权均与 $p$ 同阶。其余情形只须改进平行分量。写 $u_\parallel=\lambda d(k)/q$，则相应的格点实相位是 $\phi_x=\Re[-\mathrm i\lambda e^{\mathrm i(\alpha+k\cdot x)}]/q$ 的精确梯度。把纯虚梯度移到磁场后，在角积分中取模得
$$
          \log E_{\Lambda,h}e^{A_\parallel\cdot I}
                 \le \log\frac{Z_\Lambda(h\cosh\phi,0)}
                                    {Z_\Lambda(h,0)}
                 \le C_{C_2} |\Lambda|h M(h)\,|\lambda|^2/q^2 .
$$
最后沿增场积分，用 $\|\phi\|_\infty\le2C_2$、齐次磁化的增边性及 $M(ah)\le a M(h)$ 对 $a\ge1$ 成立。由[磁压强的一处尺度](helical.md#一处尺度给两个全域上界)，$hM(h)\le C s^{-3}$。两分量取两倍剂量作 Cauchy，得到 (2) 的小剂量上界，对 $V_h$ 用齐次性放大即可。

## 平行波与低频

先记录相位变化的稳定性。对任意有限图的未平均实相位代价 $\mathcal F$ 与方差 $\mathcal V$ 有
$$
         \left|\sqrt{\mathcal F(A+B)}-\sqrt{\mathcal F(A)}\right|
                                \le\sqrt{\mathcal V(B)/2}.          \tag{4}
$$
事实上沿 $B$ 的二阶导数处处至多 $\mathcal V(B)$，见[实角 Hessian 上界](../shell/gram.md#给定整壳的流窗)的无条件版本。因整个函数非负，一阶导数的绝对值至多 $\sqrt{2\mathcal F(A)\mathcal V(B)}$，代回 Taylor 上界并交换两端即可。相位平均时对平方根作 $L^2(d\alpha)$ 范数，(4) 仍成立。

沿用[自由盒的两枚磁腿 (3)](helical.md#每个自由盒只用两枚磁腿)中 $\Lambda_0=Q_{10As}$、$Q'=Q_{\lfloor b s\rfloor}$。这里只在 $Q'$ 留下第一轴场 $h$，可用于下界。对任意实势 $\phi$，若其在 $Q'$ 上振荡至多一，则该证明直接给
$$
     \mathcal F_{\Lambda_0}(\nabla\phi)
         \ge c\, h^2 a_s^2
                    \sum_{x,y\in Q'}(\phi_x-\phi_y)^2 .             \tag{5}
$$
当 $q\ge c_0/s$，$c_0>0$ 固定时，对 $u_\parallel$ 用上一节的 $\phi$，取 $c_*$ 依赖 $c_0$ 充分小即可。相位平均后的差平方为 $|\lambda|^2(1-\cos k\cdot(x-y))/q^2$。所以由同页的三角和及铺盒，
$$
             F_h(k,u_\parallel)\ge
                  c_{c_0}\,|u_\parallel|^2/(s^3p^2).                \tag{6}
$$

当 $q<c_0/s$ 时，在同一盒内取 $A$ 的常值近似 $B_i=\Re(u_i e^{\mathrm i\alpha})$。这是实势 $B\cdot x$ 的梯度。由 (5)，相位平均后 $\langle\mathcal F_{\Lambda_0}(B)\rangle_\alpha\ge c s^2 |u|^2$。确实盒上差向量的二阶矩正比于单位阵，取 $c_*$ 小可使势的振荡不超过一。将误差 $A-B$ 乘上在 $\Lambda_0$ 等于一、支于 $Q_{20As}$ 的固定缩放光滑截断。其 $j=0,1,2$ 阶差分至多 $C_A c_0 |u|s^{-j}$，用上界中的尺度 $s$ 分块法即得
$$
          \mathcal V_{\Lambda_0}(A-B)\le C_A c_0^2 s^2 |u|^2 .
$$
这里最多使用 $C_A$ 个测试，因二次型齐次无需限制大小。先选 $c_0$ 充分小，再选 $c_*$，由 (4) 可保留常值下界的四分之一，平铺得 $F_h(k,u)\ge c |u|^2/s$。

## 正交波与两项合并

令 $q\ge c_0/s$。先去掉全部磁场得到下界。这时平行分量可精确消去，只需证明
$$
                  F_0(k,u_\perp)\ge c q |u_\perp|^2
                       \qquad(|u_\perp|\le c_* p).                 \tag{7}
$$
这里的 $F_0$ 沿用本页的**波形**定义。先取 $q$ 充分小，$R=\lfloor1/q\rfloor$，$u_\perp\ne0$。在 $Q_R$ 自由图上，波表可写作 $R|u_\perp|$ 乘标准测试，其连续向量窗为
$$
              f(y)=\Re\big[e^{\mathrm i(\alpha+R k\cdot y)}
                                 u_\perp/|u_\perp|\big] .
$$
乘一个在盒上恒一的固定光滑截断。该族闭包中旋度在中央开盒不恒为零。确实在 $q\to0$ 的任何极限，$R k$ 为单位实向量，复振幅与之垂直且模为一，沿该方向变化相位即得。若 $q$ 有严格正极限但充分小，$k/|k|$ 与 $d/q$ 的距离仍小于 $1/2$，同一结论成立。采用边中点取值，等价于做各分量的 $1/(2R)$ 位移，也可把它并入紧族。若用边积分定义标准测试，对平面波可另除以相应的 $\sin(k_i/2)/(k_i/2)$ 取得同一表，仍有上述极限。

按[在一枚小盒检测实角损失 (2)](../insertion/density-law.md#在一枚小盒检测实角损失)，$R$ 足够大时这份标准测试在自由子图上有统一的正方差下界与四阶矩上界。若 $c_*$ 足够小，$R|u_\perp|\le (1+1/c_0)c_*$，故用余弦的四次上界得 $\mathcal F_{Q_R}(A_\perp)\ge cR^2|u_\perp|^2$。平铺即得 (7)。

在剩余的 $q\ge c_1'>0$ 用单个格面。绕格面 $ij$ 的相位差是平面波乘子 $\mathrm i(d_i u_j-d_j u_i)$ 的实部，指数在面中心读。相位平均平方对三个面向求和为 $q^2|u_\perp|^2/2$。独立自由四边形上的相位代价在小相位时至少为绕角平方的正常数倍，因为其零场整数绕数含 $\pm1$ 且有全部矩。选取最优面向，平铺分开的格面给出 (7)。

最后 $q$ 与 $p$ 可比。若 (7) 的右边已达到平行权 $|u_\parallel|^2/(s^3p^2)$ 的某一固定小倍数，由增边得所求。否则 (4) 与 $V_h(k,u_\perp)\le C p|u_\perp|^2$ 保留 (6) 的四分之一，固定小倍数预先选得足够小。两者与 (3) 合用便得 (2)。这一步允许两种极化在同一波形上混合，无需预设格子协方差以它们为本征向量。
