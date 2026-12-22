# 任意有限分量独立普通桥相遇的平方根指数矩

**研究推导，待复核。** 对[独立桥](shell.md)还有一个按**普通磁尺度**计费的估计，阶数增长可精确控制。它用[复零向量](../nullcone/diagram.md#用一个实角补偿不同距离)的有限格距版本，保留每份时间次序各自的连续边。只用一个实参数，不要 W 或牛顿极限核。

## 设定和结论

三维零场周期磁化率端点，$3\le N<\infty$ 固定。实色不带 $\sqrt2$。$g=g_R=2\langle X_0 X_{Re_1}\rangle$。只需在二进 $R$ 上有
$$
        g_l\le C_0 g (R/l)^\rho,\qquad 1<\rho<3/2,\qquad 1\le l\le R .
$$
这包括[可积二荷纪录](../discovery/tilt/leg.md#普通点的高阶预测和差分)。$I\subset Q_{C R}$，$f\ge0$ 有限支撑且 $\langle X_f^2\rangle=1$，要求 $\sup_{i\in I}\langle X_i X_f\rangle\le C\sqrt g$。有坐标空带的情形由反射 Cauchy 得到，或可取支在固定倍数盒中、$\|f\|_\infty\lesssim (R^3\sqrt g)^{-1}$ 的窗，此时**不需空带**。$T,T'$ 为两条独立同窗普通桥的实际时间表，按[时间规范](intersection.md#记号与结论)先取热力学极限。则有固定 $c>0$ 使
$$
 \boxed{\qquad
    \mathbb E\exp\left(c\sqrt{
                  \frac{\sum_{i\in I} T_i T_i'}{R^3 g^2}}\right)
                              \le 2 .
       \qquad}                                                     \tag{1}
$$
对每个正整数 $m$ 和 $1\le l\le R$，还可取仅依赖 $\rho$ 的 $\delta>0$ 使
$$
       \sum_{\substack{\mathbf i\in I^m\\
                     \min_{a<c}|i_a-i_c|_\infty\le l}}
            \left(\mathbb E\prod_a T_{i_a}\right)^2
                \le C^m(m!)^2(R^3g^2)^m(l/R)^\delta .               \tag{2}
$$
若 $b_R\gtrsim g_R$，即为实际二荷单位 $Y_R=R^3 b_R^2$ 下的平方根指数矩及全阶对角幂尾，适用整个 $1<\rho<3/2$。当 $b_R/g_R$ 趋零时，[孤立近对](fusion.md)和[按簇求和](tree.md)仍给 $1<\rho<6/5$ 的实际单位下的全部固定阶上界。

## 给每种访问次序自己的边权

把 $I$ 内的位置除以 $R$，必要时再缩小固定倍率，使最大范数直径至多一。对互异标记 $i_1,\ldots,i_m$ 以 $d_{ij}$ 表这种距离。固定 $\rho<s<3-\rho$。按[密度与局部半径](angle.md)取 $H_{ij}$、随机 $u_i$ 与 $p_{ij}$，只用本表的 $m$ 个位置。把 $\mathbb E\prod_a T_{i_a}$ 分成各点各选一份停留按先后次序为 $\pi$ 的质量 $M_\pi(\mathbf i)$。实际步列可以反复回访。写
$$
                   H_\pi=\prod_{a=1}^{m-1}
                             H_{i_{\pi(a)},i_{\pi(a+1)}}.
$$
关键估计为
$$
          \boxed{\qquad
                 \sum_\pi M_\pi(\mathbf i) /H_\pi
                                 \le C^m m!\,g^m .
                  \qquad}                                         \tag{3}
$$
这里已经对所有排列求和。任取固定热力学聚点时可在有限多个排列上再取聚点，结论也可在有限图先对左侧取上极限。

取第一实轴 $e$，在 $e^\perp$ 的固定二维平面中作上述角选择，置 $v_i=e+\mathrm i u_i$。于是 $v_i^{\mathsf T}v_j=p_{ij}$，并有
$$
      \mathbb E_u\sum_{i\ne j}p_{ij} d_{ij}^{-\rho}\lesssim m^2,
         \qquad\mathbb E_u\log p_{ij}\ge-\log H_{ij}-C.              \tag{4}
$$

固定全部角度，记 $P_i=v_i\cdot s_i$，$H=X_f+g^{-1/2}\sum_{a=1}^m P_{i_a}$。磁源 $\langle e^{tH}\rangle$ 的所有零点都在虚轴。确实按[球面锥管](../../continuity/cone-source.md#实铁磁图)取复参数 $\Re t>0$，每点纵向实部不小于横向虚部的模。可以先添严格正纵向速度，撤去时用 Hurwitz 及零场归一值一。先在有限图再取极限，局部矩母函数为指数型，反号给偶性。全部系数非负，因为按实配对每个收缩是 $p_{ij}$、$e\cdot v_i=1$ 或 $e\cdot e=1$，各项非负，即使有重复位置亦可。由配对虚零点的乘积展开，比较一次平方系数，
$$
       [t^{2m+2}]\langle e^{tH}\rangle
           \le\frac{(\langle H^2\rangle/2)^{m+1}}{(m+1)!}.
$$
记 $A=\langle H^2\rangle/2$。由 $g^{-1}\langle P_i P_j\rangle\lesssim p_{ij} d_{ij}^{-\rho}$ 于异点，同点为零，磁窗交叉项用假设，故 $\mathbb E_u A\lesssim (1+m)^2$。保留每个变量各出现两次的一项，得
$$
       0\le\left\langle X_f^2\prod_a P_{i_a}^2\right\rangle
                    \le 2^{m+1}g^m[t^{2m+2}]\langle e^{tH}\rangle
                    \le \frac{2^{m+1}g^m A^{m+1}}{(m+1)!}.
$$
在[矩阵切口](../tensor/cut.md#原格点恒等式)中每个 $P_i^2$ 是无迹插入 $v_i v_i^{\mathsf T}$。余圈项非负，恰把全部标记放在开链上时，初末收缩各为一，中间乘积就是连续边的 $p_{ij}$ 之积。对各排列的对数权用 Jensen，
$$
     \log\!\left(\sum_\pi M_\pi/H_\pi\right)-Cm
          \le \mathbb E_u \log\left(\sum_\pi M_\pi
                         \prod_{a<m}p_{i_{\pi(a)},i_{\pi(a+1)}}\right)
          \le\log\frac{2^{m+1} g^m(\mathbb E_u A)^{m+1}}{(m+1)!}.
$$
首步是对向量 $y$ 的凸函数 $\log\sum_\pi M_\pi e^{y_\pi}$ 作 Jensen，末步用对数凹性。若所有时间项为零则 (3) 直接成立。由阶乘下界得 (3)，不需要 $A$ 的高矩。

## 一条桥上的势

记 $d(i,j)=\min(1,(1\vee |i-j|_\infty)/R)$，与上述异点距离只差固定倍数。对任一 $0<\delta_0<3-2\rho$，设
$$
       W=\sup_{x\in I}\sum_{j\in I}d(x,j)^{-\rho-\delta_0}\,T_j .
$$
有
$$
                  \|W\|_p\lesssim p\,R^3 g,\qquad p\ge1.           \tag{5}
$$
先对边长至多 $C r$ 的盒 $U$ 证明
$$
               \|\sum_{U\cap I}T_i\|_p
                         \lesssim p\, r^3 g(R/r)^\rho,\qquad
                                      1\le r\le R .                 \tag{6}
$$
取正偶整数 $m$，置 $S=\sum_{U\cap I}T_i$。若 $S\ge2m$，互异有序标记乘积和至少为 $(S/2)^m$，因为 $T_i\le1$，逐点排除至多减去 $m$。故 $\mathbb E S^m$ 至多为 $(2m)^m$ 加上 $2^m$ 乘互异标记矩和。后项去掉 $2^m$ 后至多
$$
                \left\langle X_f^2
                    \left(\sum_{U\cap I}(X_i^2-Y_i^2)\right)^m
                                                          \right\rangle .
$$
如[互异时间界](intersection.md#一访和高次时间)，将每份标记都放在开链上即取到时间项，余图贡献及重复标签的磁矩由平面正 Fourier 展开非负。由[无迹张量指数矩 (1)](../../large-charge/tensorpressure.md#定理)和 Cauchy，右侧至多 $(C m r^3g(R/r)^\rho)^m$，因为盒内普通核平方总和至多 $C r^6 g^2(R/r)^{2\rho}$。又 $r^3 g(R/r)^\rho\gtrsim1$，得到 (6)，一般阶数向上取偶数。

半径 $r$ 的全部子盒可由 $O((R/r)^3)$ 个边长 $O(r)$ 的盒覆盖，任一子盒只需取其中有界个。按 (6) 先取 $p\ge6/(3-2\rho-\delta_0)$，各盒最大值只多付 $C(R/r)^{3/p}$。乘 $(R/r)^{\rho+\delta_0}$ 后逐二进壳求和，得到 (5)。较低阶用这一固定阶。

## 按任意加入次序求和

令
$$
    B_\pi(\mathbf i)=\prod_{k=1}^m
       \left(1+\frac1m\sum_{a<k} d_{i_{\pi(a)},i_{\pi(k)}}^{-s}\right).
$$
由[加入次序 (2)](angle.md#路径换成一份任意次序的加入)，对所有时间排列 $\nu$ 同时有 $H_\nu\le C^m\mathbb E_\pi B_\pi$，故 (3) 给
$$
                 \mathbb E\prod_a T_{i_a}
                        \le C_1^m m! g^m\,\mathbb E_\pi B_\pi .
$$
取两份独立桥，一份用此上界，另一份用真实停留。对互异表求和时可用位置重标号将 $\pi$ 固定为恒等。置 $0<\delta<3-\rho-s$，在 (5) 中取 $\delta_0=s+\delta-\rho$。给定第二条桥后，从最后加入的点向前依次求和，每一步至多
$$
        \sum_j T'_j\left(1+\frac1m\sum_{a<k}d_{i_a j}^{-s}\right)
                                               \lesssim W' .
$$
这里只用异点，放宽时用 (5) 中下截的距离。若要求有一对靠近，先指定该对，较晚者求和时另乘 $C(l/R)^\delta d_{i_a j}^{-\delta}$，$i_a$ 是另一点。仍只需多付 $C(l/R)^\delta$，因为
$d_{ij}^{-s}d_{i_a j}^{-\delta}\le d_{ij}^{-s-\delta}+d_{i_a j}^{-s-\delta}$。对至多 $m^2$ 个选择取和。由 (5) 有 $\mathbb E(W')^m\le C^m m! (R^3g)^m$。这证明了互异部分的 (2) 及没有近对限制的同一界。

最后记 $S=\sum_{i\in I}T_i T_i'$，$B=R^3 g^2\gtrsim R^{3-2\rho}$。若 $S\ge 2m$，互异部分按样本至少为 $(S/2)^m$。由此对所有正整数 $m$ 有
$$
                         \mathbb E S^m\le C^m(m!)^2 B^m.
$$
这利用 $B$ 有固定正下界。若有重复位置，指定一对相同的指标，由 $T_i T_i'\le1$，这部分不超过 $m^2\mathbb E S^{m-1}$，故仍满足 (2)，因 $B^{-1}\lesssim (l/R)^\delta$。最后对 $S/B$ 开平方后按偶次幂展开双曲余弦，用 $\exp(x)\le2\cosh x$ 于 $x\ge0$，取足够小的系数再用 Cauchy 降低一次系数，即得 (1)。另一份桥的磁窗也可不同，只须这两份各自满足同一几何及交叉项的假设。
