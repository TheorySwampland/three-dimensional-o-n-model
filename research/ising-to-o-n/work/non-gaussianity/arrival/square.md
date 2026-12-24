# 两条从远处接入的普通桥的相对质量

**研究推导，待复核。** 取[真实盒预测](project.md)及[远腿上界](remote.md)的三维最近邻球面模型，固定 $3\le N<\infty$，周期磁化率端点 $\beta_*$，W。内尺度 $r$ 取可积二荷纪录，外尺度 $s/r\to\infty$，两端均为可积二荷纪录的牛顿平台，且
$$
                    A_s/A_r\to1,\qquad c_s/c_r\to1.                 \tag{1}
$$
$A_d=d g_d$，$c_d$ 是[两普通窗的一访比](../saturation/dust/metric.md)，两端 $\alpha=1/\sqrt2$，所以第二个条件等价于 $(b_s/g_s)/(b_r/g_r)\to1$。取外点 $w,w'$，$w/s,w'/s$ 在与原点分离的固定紧区，**两外点互距至少 $\epsilon_0 s$**。按[远反射](flux.md)取 $W_w=V(0,w)/\sqrt{g_r}$。先取偶周期热力学极限。

## 结论

取内尺度的任意两枚光滑实磁窗 $f,g$，令 $h(f)=\int f$，$z=(X+\mathrm iY)/\sqrt2$，$X,Y$ 为带 $\sqrt2$ 的两个实色。则
$$
  \boxed{\quad d_r(f,g):=
       \frac{\langle z_f z_g\bar z_w\bar z_{w'}\rangle}
                      {2 W_w W_{w'}}
                       \longrightarrow h(f)h(g) .\quad}             \tag{2}
$$
左边等于指定两桥 $(w,f),(w',g)$ 及 $(w,g),(w',f)$ 两种配对的质量平均，除以两端的 $W$ 乘积，分子只除一次真空配分。可以取 $w,w'$ 各自为外尺度的非负光滑磁窗，支撑允许重叠。这时 $W$ 各按相应权混合。逐点的 (2) 没有在 $w=w'$ 给出，甚至在 $w/s,w'/s$ 趋于同一点时都不能在本证明中直接使用。

还有盒内无迹预测的极限。令 $B$ 为固定实心闭直角盒，测试磁窗和张量窗都紧支在 $B^\circ$。记 $\mathbf X$ 为内尺度的 $N$ 份磁高斯场，每轴协方差 $G(x)=1/|x|_2$，$\mathbf m$ 为由[容量势](flux.md#两个远端可分别取真实预测) $e_B$ 给出的各轴线性高斯变量，即 $\lim_j\mathbf X(k_j)$，$G*k_j\to e_B$ 于能量空间，$\operatorname{supp}k_j\subset B^\circ$。用[有号测度](project.md) $\mathcal S_T$，$T$ 任意实对称无迹。对固定有限表上的有界连续测试 $F$，
$$
    \boxed{\quad
       \mathcal S_T(F(\mathbf X_r,D))\longrightarrow
             \mathbb E\big[(\mathbf m^{\mathsf T}T\mathbf m)
                                      F(\mathbf X,Q(\mathbf X))\big],
         \qquad Q=\frac{\alpha}{2}\operatorname{tf}{:\mathbf X\mathbf X^{\mathsf T}:}.
          \quad}                                                    \tag{3}
$$
没有在 (3) 中取格点预测的绝对误差。

## 两枚同号腿的磁源次数

在 $B$ 内取有限维实磁源 $\mathbf f=(f_1,\ldots,f_N)$，记 $\mathbf X_r(\mathbf f)=\sum_a X_r^a(f_a)$。固定有限或可数族磁窗，可先取子列使 $d_r$ 收敛到双线性式 $d$。确实[四腿比较 (1)–(2)](../../continuity/cut.md#两个交叉配对)在外点 $w,w'$ 上给
$$
  h(f)h(g)-d(f,g)=:\Delta(f,g)\succeq0,\qquad
             0\le d(f,g)\le C\|f\|_1\|g\|_1\quad(f,g\ge0).
                                                                    \tag{4}
$$
半正定指实二次型。右边的界在格点上也按两内窗的离散绝对积分一致成立，因外端分离二点一致。这使极限可在紧支内延至 $L^1$。

有如下局部一致收敛，允许源系数复化，
$$
    e^{-\sum_a G(f_a,f_a)/2}\,
         \mathcal S_T\big(e^{\mathbf X_r(\mathbf f)}\big)
                        \longrightarrow \sum_{a,b} T_{ab}d(f_a,f_b).
                                                                    \tag{5}
$$
具体先令 $T=\xi\xi^{\mathsf T}$，$\xi=e_1+\mathrm i u$，$u$ 为垂直于 $e_1$ 的实单位向量。两根同向零腿不能直连。对源从第一色的非负窗 $f$ 发出，全部 Taylor 项非负，每枚弱腿各接一根源，其余按实配对求和。源阶 $2k$ 的每个指定配对质量都相同，因全部磁窗相同。可把各链改色为两根弱负荷、$k-1$ 枚普通负荷 $f$、$k+1$ 枚普通正荷 $f$，除以 $(k+1)!$ 就是这一个指定配对的质量。该值至多为 $V(w,f)V(w',f)V(f,f)^{k-1}$，由[钉点证明中的同号 Rayleigh](../reconnect/pin.md#钉点后的同号源)对固定反号源 $z_f$ 逐次取同号导数。每种实配对的开链颜色内积已按实腿单位一，复腿 $\xi$ 与第一色的内积也为一。故除去 $W_wW_{w'}$ 后，整个指数展开由 $C|t|^2 e^{C|t|^2}$ 上控。一般源取每腿绝对值，按第一色大窗上控，$\xi\cdot\xi=0$ 消去的直连项始终不加回。

让第一色方向为正实磁窗，另外各轴为纯虚磁窗，其逐点虚部欧氏范数小于第一色源。沿这根方向取复倍数 $t$。各接合的系数仍为实非负，纵横分量的锥管和[有限磁阶引理](../insert/phase.md#同一纵轴和多种横向零向量)逐字适用。更明确地，沿额外两枚同向弱腿参数分别取右半平面，场的实纵分量逐点控制横向虚部，故逐次偏导比的正实部论证不变。去掉空源的高斯指数后极限至多二次，因只有两枚固定弱腿。无常数和一次项，二次项在格点上就是 $\sum_{a,b}T_{ab}d_r(f_a,f_b)$，按两种接法求和即可。对给定有限维源族可补一枚大窗取得具有实内点的上述锥，复解析唯一性给全部源。最后这类 $\xi\xi^{\mathsf T}$ 复线性张成全部无迹对称矩阵，见[一般颜色](general.md#总留数计算)。即得 (5)。

## 在一枚真实二荷上定出缺口的对角

取 $T=E_{11}-E_{22}$，$\Sigma$ 和 $D_0(v)=T:D(v)$ 同[远腿三阶界 (4)](remote.md#标记及末图的矩)，$v\ge0$ 光滑紧支于 $B^\circ$。由[实色切口](../tensor/cut.md#原格点恒等式)，
$$
 \begin{aligned}
   \mathcal S_T(e^{\mathrm i t D_0(v)})
     &=2\mathrm i \int \sin(t L(v))
                             \left\langle e^{\mathrm i t D_0^q(v)}\right\rangle_q
                                                        \,d\nu\\
     &= 2\mathrm i t\int L(v)\,d\nu+O_v(|t|^3),\qquad
                    d\nu=d\mu_{ww'}/(W_wW_{w'}).
 \end{aligned}                                                       \tag{6}
$$
第一式可先在每个有限图用实际时间分割求指数级数，$\nu$ 的总质量不需一致有界。第二行由 $\langle D_0^q(v)\rangle_q=0$ 及[三阶正矩](remote.md#标记及末图的矩)，误差在格距上极限中一致。又
$$
     \int L(v)\,d\nu
        =\frac1{m_r W_wW_{w'}}\sum_i v(i/r) B_i(w,w')
                           \longrightarrow \alpha\int v .
                                                                    \tag{7}
$$
确实 $B_i(w,w')=\langle z_i^2\bar z_w\bar z_{w'}\rangle/2$，由外尺度的[分离磁链](../tensor/apply.md#结论)，均匀等于 $(\alpha+o(1))(b_s/g_s)V(0,w)V(0,w')$。这里用到了外点的相互分离。由 (1) 可换回内比。

下一步只在 (6) 左端的**有界**特征函数上使用[盒内点分裂 (2)](project.md#结论)。先以 $Q_\epsilon(v)$ 的有限和近似代入。对固定的有限磁窗表，$\mathcal S_T$ 的像有紧的一致有界变差，由 (5) 的纯虚参数可知其极限。它相对于相应磁高斯律恰有一个二阶 Wick 多项式密度。确实若协方差矩阵非奇异，这由高斯指数二次导数给出；若有线性依赖，先选独立窗即可。记此密度为 $J$。所有选择表给出的 $J$ 均满足
$$
                        \|J\|_2\le C\|J\|_1\lesssim_{B,T}1 .
$$
第一步因为中心化高斯二次型可对角化，四阶矩至多二阶矩平方的绝对常数倍，再插值。第二步由总变差上界。因而对 $T:Q_\epsilon(v)$ 的有限和近似 $Q_{\epsilon,k}$，取格距极限后
$$
     \mathbb E[J e^{\mathrm i t Q_{\epsilon,k}}]
         =\mathrm i t\,\mathbb E[J Q_{\epsilon,k}]
                           +O(t^2\|Q_{\epsilon,k}\|_4^2).
$$
先令有限和细分，后送 $\epsilon\downarrow0$，四阶范数仍有界，因为无迹磁平方在 $G^2$ 局部可积时均方收敛，且是二次高斯式。由 (5) 的二次项，细分后的线性系数为
$$
            2\alpha\int v(x)d(\eta_{\epsilon,x},\eta_{\epsilon,x})\,dx .
$$
把这组按次序取极限的读数与 (6) 的两行比较。对每个 $t$，(2) 的变差逼近可先撤掉有限和，再撤掉平滑；两边的二次余项有同一阶的一致上界。将线性项相减除以 $t$ 后，差的上极限至多 $C|t|$，再送 $t\to0$ 即得
$$
         \lim_{\epsilon\downarrow0}
             \int v(x)\Delta(\eta_{\epsilon,x},\eta_{\epsilon,x})\,dx=0 .
                                                                    \tag{8}
$$

取 $v$ 盖住 $f$ 的紧支撑。由 (4) 中的半正定性，
$$
     \Delta(f*\eta_\epsilon,f*\eta_\epsilon)
        \le\|f\|_1\int |f(x)|\Delta(\eta_{\epsilon,x},\eta_{\epsilon,x})\,dx .
$$
右边由 (8) 趋零。左边由 $L^1$ 连续性趋于 $\Delta(f,f)$。所以 $\Delta=0$，即 (2)。在 (5) 中这时 $J$ 正是 $\mathbf m^{\mathsf T}T\mathbf m$ 在所用磁窗上的条件期望，因 $\mathbb E[m_a X_a(f)]=h(f)$。再用一次 (2) 的有界读数逼近，即得 (3)。$B$ 可先选任意大，故内窗位置不受限制。

最后，对于两个光滑外窗按 $W_w W_{w'}$ 权积分。两点互距小于 $\epsilon_0 s$ 的那部分在归一后至多 $C\epsilon_0^3+o(1)$，由外环带分离二点和 (4) 的有限图上界，且无需两根远腿相互分离。放开 $\epsilon_0$ 即得外窗形式。
