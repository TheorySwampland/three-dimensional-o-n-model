# 在非高斯母尺度上从体窗传到薄支撑

**研究推导，待复核。** 取三维最近邻自由 XY 的 $\beta_\chi$。不预设全格距极限。记
$$
    G(x)=\langle z_0\bar z_x\rangle_0,\quad X_R=\sum_{Q_R}G,\quad
    u_R=X_R/R^3,\quad a_R=\sqrt{u_R},\qquad g_l=G(le_1).
$$
这里 $a_R$ 用盒单位，在以下所选尺度上与[单尺度簇判据](same.md)的轴单位可比。取[正下密度非高斯纪录](../../../ising-to-o-n/work/xy-cft/virial/record.md#超一次增长纪录上的非高斯正下密度)及[从两边计数的母尺度](../../../ising-to-o-n/work/xy-cft/recurrent/power.md#选择及记号) $\mathcal A\subset\mathcal E$。即 $j\in\mathcal A$ 时 $R=2^j$，有固定的 $0<\eta<1$ 满足
$$
           X_l/X_R\le C(l/R)^{1+\eta}\quad(1\le l\le R),
           \qquad  g_R\asymp u_R .                                  \tag{1}
$$
另有常数 $0<\theta_0<1/2$，使任意边长 $R$ 的立方格块 $D$ 上的均匀概率 $f_D$ 满足
$\|X_{f_D}/a_R\|_p\le C p^{\theta_0}$，$p\ge2$，见[非高斯次数控制增压 (2)](../../../ising-to-o-n/work/xy-cft/recurrent/pressure.md#真实格距的估计)。$X_f=\sum f_x\cos\theta_x$，$Y_f$ 为正弦读数，$X_l$ 在整数下标时始终指盒和。下文只用这两个输入。无需先证明一整张平面的四次迹可和。

## 结论

给定 $2-\eta<d\le3$，取任意有限支撑 $f\ge0$ 满足
$$
    \sum_x f_x\le1,\qquad f(x+Q_l)\le C_f(l/R)^d
                             \quad(1\le l\le R,\ x\in\mathbb Z^3).
$$
对 $h=t f/a_R$ 沿第一轴加场，取 $m_h(x)=\langle X_x\rangle_h$。此处 $X_x$ 指第一分量。存在 $\omega>0$ 使
$$
 \boxed{\begin{aligned}
      \sup_x m_h(x)&\le C a_R\min(t,t^{1-\omega}) \qquad (t\ge0),\\
      \log\mathbb E_0 e^{t X_f/a_R}
                     &\le C\min(t^2,|t|^{2-\omega}) \qquad(t\in\mathbb R).
 \end{aligned}}                                                      \tag{2}
$$
固定 $C_f,d$ 时常数统一。第二式还适用于确定的向量窗 $\sum f_x v_x\cdot s_x$，$|v_x|\le1$。两式都允许有限自由子图及任意逐边削弱。因而无场下这些磁窗的 $L^p$ 范数至多 $C a_R p^\theta$，其中 $\theta=(1-\omega)/(2-\omega)<1/2$，$p\ge2$。

由第一式和[横向核随纵场减小](../../../ising-to-o-n/work/lee/transverse.md)，对任意 $h'\ge t f/a_R$ 及任一 $x$ 还有
$$
                 K_{h'}(x,f)\le C u_R(1+t)^{-\omega} .              \tag{3}
$$
确实 $K_h h=m_h$。向量窗的主张由实颜色配对后视每对的内积绝对值至多一得到。有限自由图可加边到全格，使用磁化的 Ginibre 比较。

## 一个固定比例随剂量变化

由 (1) 及位置比较，$G(x)\lesssim u_R(R/l)^{2-\eta}$ 于 $|x|_\infty\ge l,\ 1\le l\le R$。原点也有 $G(0)\lesssim u_R R^{2-\eta}$。记 $\sigma=d-2+\eta>0$，则对任意 $1\le r\le R$，
$$
       m_{h\mathbf1_{x+Q_r}}(x)
          \le \frac t{2a_R}\sum_{y\in x+Q_r} f_y G(x-y)
          \le C t a_R(r/R)^\sigma .
$$
首步用横向核的零场支配，末步按二进壳求和。再加上 $Q_R$ 外的贡献得到 $\sup m_h\lesssim t a_R$。这既给小剂量式，又给相对熵 $D(\mathbb P_h\|\mathbb P_0)\le \langle X_h\rangle_h\le C t^2$。

设 $t\ge1$。由体窗的 $L^p$ 界，$\mathbb E_0\exp(c |X_{f_D}/a_R|^{1/\theta_0})\le C$。相对熵不等式和 Jensen 给
$$
           m_h(f_D)\le C a_R t^{2\theta_0}.
$$
只须用有界多个 $R$ 格块覆盖 $x+Q_R$。按[单侧磁场的镜向移动 (6)](../../../ising-to-o-n/work/xy-cft/arm/spread.md#单侧磁场的镜向移动)，当 $r$ 大于固定常数时
$$
         m_h(x)/a_R
                \le C t (r/R)^\sigma+C(R/r)^3 t^{2\theta_0}.        \tag{4}
$$
该镜向移动只用非负场的次可加性和坐标面、整数对角面的同侧比较，不需要所引文其它部分的全格距前提。此处也只须对**母尺度**有体窗增压，未在每个 $r$ 上重取母尺度。

取 $\nu=(1-2\theta_0)/(3+\sigma)$，$\omega=\sigma\nu$。用 $r=\lfloor R t^{-\nu}\rfloor$ 即得 (2) 第一式。若取整后 $r$ 过小，由 (1) 得 $1/a_R\lesssim R^{1-\eta/2}\lesssim t^\nu$，再用 $\nu\le1-\omega$ 和 $m_h\le1$。沿 $t$ 积分得第二式。

## 对同一根柱的两个上界

在[标准柱](criterion.md#中面真实横向簇的柱曲率判据)记 $T=T_R$，$w=W_R$ 为 $Q_R$ 外全正边界的中心磁化。两端场写为 $u,v$，中面 $S_R$ 的均匀概率写为 $f$。从真实横向 FK 簇按 $U_A V_A/T$ 抽一簇，令 $Z_R=F_A/a_R$，$F_A=\sum_{x\in A}f_x|Y_x|$。有
$$
 \boxed{\qquad
      c a_R\le w\le C a_R(1+T)^\theta,\qquad
      \mathbb E_{uv}\min(1,Z_R)\le C(1+T)^{\theta-1/2}.
 \qquad}                                                            \tag{5}
$$
对 $T\ge1$，每个固定 $k\ge1$ 还有 $\mathbb E_{uv} Z_R^k\le C_k T^{\theta-1/2}$。

事实上中面上 $w/3\le m_x\le w$ 只依赖[内接立方体](criterion.md#正的中面质量)及增边增场。磁化下界可直接在全格外加一枚距中心 $2R$ 至 $5R$ 的体窗，剂量 $1/a_R$。均匀概率上的 $G$ 行和至多 $C u_R$，所以零场矩母函数由普通 Wick 至多常数。分子保留一次项，固定倍率的轴向比较给 $w\ge c a_R$。再由[正交转角的中面公式 (4)](criterion.md#同一根柱上改进中面一臂)，用 (2) 取 $d=2$，
$$
                t w/(6a_R)\le C T+C t^{2-\omega}.
$$
取 $t=(1+T)^{1/(2-\omega)}$ 得首式。余下两式分别由[整路换色的第一矩](palm.md#不带加项的比较)和[撤场单位的指数尾](contact.md#单个窗口)得到，后者用 $G(f,f)\lesssim u_R$，$T\ge1$ 时 $m_f/(a_R\sqrt T)\lesssim T^{\theta-1/2}$。

式 (5) 只要求 $j\in\mathcal A$。该批母步的柱曲率尚未证明一致有界。这里的正下密度来自零场选列，不含对未选中步的柱曲率估计。
