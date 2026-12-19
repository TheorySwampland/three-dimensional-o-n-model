# 定温两态的共同外层比较

取 $2\le N<\infty$ 的零场球面铁磁模型，固定 $0<\beta<\infty$，空间为三维最近邻格。$\mu,\nu$ 是同一温度的两个[可逼近态](fixed.md)，不要求平移不变。记 $X_i,Y_i$ 为两个正交自旋坐标。取 $R\ge2$，令 $u$ 为 $Q_R$ 上任意非负权，总和一。置
$$
 A=\sum_i u_i X_i,\qquad
 a_\mu=\mu(A^2),\qquad a_\nu=\nu(A^2).
$$

## 结论

有只依赖 $\beta,N$ 的常数，使
$$
 \boxed{\qquad a_\nu\le C R\log(2R)\,a_\mu .\qquad}                         \tag{1}
$$

若取 $\mu$ 为[高温侧得到的临界纯态](fixed.md#从高温侧直接选取临界纯态)，$X_R=\sum_{x\in Q_R}\mu(s_0\cdot s_x)$，则对同一 $\beta_*$ 的任一可逼近态 $\nu$，
$$
 \nu\left(\left||Q_R|^{-1}\sum_{x\in Q_R}s_x\right|^2\right)
 \le C\,\frac{X_{2R}\log(2R)}{R^2}.                                       \tag{2}
$$
相同右侧还控制在 $S_{3R}=\{x:|x|_\infty=3R\}$ 把自旋全部固定为第一轴正方向时，$Q_R$ 内第一分量平均值的平方。

所以若有某个这样的 $\mu$ 满足
$$
 \liminf_{R\to\infty}\frac{X_R\log(2R)}{R^2}=0,                             \tag{3}
$$
则固定端点温度 $\beta_*$ 的所有平移不变可逼近态的整体磁化二阶矩为零。由[两窗解耦](../../continuity/window.md)和[尾事件定理](../../continuity/glue.md)，它们都平移遍历且尾平凡。结合[普通自由盒的移点](root.md#普通自由立方体)，即有真正固定温度的自由立方体极限满足[端点的所有尺度及场论结论](../../continuity/endpoint.md)，包括非零 Wightman 子列。这里只在 (3) 下作这个结论，未证明不同临界纯态相同。

## 分离两源的容量

令 $v=|S_{3R}|^{-1}\mathbf1_{S_{3R}}$，$B=\sum_j v_j X_j$。在一张包含整个 $Q_{3R+1}$ 的有限近似图上加 $tA+sB$，其中 $s,t>0$，记
$$
 m(t,s)=\langle A\rangle_{t,s},\qquad
 K_{ij}(t,s)=\langle Y_iY_j\rangle_{t,s},\qquad c(t,s)=u^{\mathsf T}K(t,s)v .
$$
由[纵横协方差比较](../../ising-ii/lorentz.md#任意分量数的协方差支配)及[平面版本](../../ising-ii/signed.md)，有
$$
 |\partial_s m(t,s)|\le c(t,s)\le1,\qquad
 t s\,c(t,s)\le C R.                                                     \tag{4}
$$
第一式只用非负的 $u,v$，不要求纵向协方差非负。为证第二式，把 $A$ 的场方向在 $X,Y$ 平面转角 $\theta$，$B$ 保持原方向。相对角的负对数配分二阶导数恰为 $ts c$，因为两组源同时转动不变，混合导数为 $ts c$。对内点自旋作相应变量替换，在 $Q_R$ 转角 $\theta$，到 $Q_{2R}$ 外降到零，取角速度 $f$ 满足 $|\nabla f|\le1/R$。变换后两组源都不变，二阶导数只剩边代价减去一阶量的方差，上界为
$$
 \sum_{ij}J_{ij}(f_i-f_j)^2\le C R .
$$
第一步中的每条无向边只计一次，只涉及原格内部有界耦合。对固定 $R,s,t$，(4) 传到每个可逼近态，因两边的各项均为局部矩。

于是对于任意 $S>0$，
$$
 |m(t,S)-m(t,0)|
 \le\int_0^S\min\left(1,\frac{C R}{ts}\right)ds
 \le\frac{C R}{t}\left(1+\log_+\frac{S t}{C R}\right).                   \tag{5}
$$
这里把 $t$ 固定，故只出现一重对数。

## 两种外界在强场下比较

取 $S=R^{12}$。每个外层点承受 $S/|S_{3R}|\gtrsim R^{10}$ 的纵场。任一可逼近态加 $tA+SB$ 后仍满足加场的 Gibbs 条件律。按[远处固定](fixed.md#远处固定与补偿)中的单点估计，各点偏离第一轴正方向的平均欧氏距离至多 $C R^{-5}$，与 $t$ 无关。给定这一层后，层内是通常的有限体积条件律。把外层自旋全换成第一轴正方向，沿残余边界指数插值，$\langle A\rangle$ 的总改变量至多 $C R^2 R^{-5}$。令 $m_+(t)$ 为该共同固定边界下加 $tA$ 的读数，便有
$$
 |m_\mu(t,S)-m_+(t)|+|m_\nu(t,S)-m_+(t)|\le C R^{-3}.                      \tag{6}
$$
结合 (5) 及 (6)，当 $1\le t\le C_N R^3$ 时，
$$
 m_\nu(t,0)\le m_\mu(t,0)+C R\log(2R)/t+C R^{-3},
$$
且左端可换成 $m_+(0)$，因为 $m_+(t)$ 随 $t$ 递增。

由 [半圆插值](../../ising-ii/semicircle.md) 的零场上界，$\log\mu(e^{2t A})\le2t^2 a_\mu$。凸性及 $\mu(A)=0$ 给 $m_\mu(t,0)\le2t a_\mu$。也可由 Ward 式 $m_\mu(t,0)=t u^{\mathsf T}K(t,0)u$ 和纵横协方差比较得 $m_\mu'(t,0)\le m_\mu(t,0)/t$，把系数二改成一。取
$$
 t=\sqrt{R\log(2R)/a_\mu}.
$$
因非负二点及内部对称性，$1\ge a_\mu\ge \sum_i u_i^2/N\ge1/(N|Q_R|)$，所取 $t$ 在上面的范围内。于是
$$
 m_\nu(t,0),\ m_+(0)\ \le\ C\sqrt{R\log(2R)\,a_\mu}.                       \tag{7}
$$
若 $a_\nu\le a_\mu$，则 (1) 已成。否则 $t\ge a_\nu^{-1/2}$，由凸性和 $\nu$ 的反号对称性，
$$
 m_\nu(t,0)\ge \sqrt{a_\nu}\log\nu(e^{A/\sqrt{a_\nu}})
              \ge\sqrt{a_\nu}\log(3/2).
$$
与 (7) 合并即为 (1)。取均匀 $u$，用平移不变的 $\mu$ 给 $a_\mu\le X_{2R}/(N|Q_R|)$，得 (2)。由 (3) 取原尺度之半的整数部分，右侧沿此列趋零。平移不变的 $\nu$ 存在盒平均二阶矩极限，所以该极限为零。

估计中唯一的对数损失来自 (5)，即在强度各相差固定倍数的外层场上都付一次相同的容量代价。若只知道 $X_R/R^2\to0$，还不能直接应用 (3)。
