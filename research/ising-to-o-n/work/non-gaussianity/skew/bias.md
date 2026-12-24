# 第三色交量的正增量对一份振幅差有严格负偏

**研究推导，待复核。** 采用[共用一轴的两份真交](../reconnect/threearm.md#两枚交点的下界)的三维最近邻周期磁化率端点 $\beta_*$、W、固定有限 $N\ge3$ 和可积牛顿纪录。先取偶周期体积，再取格距极限。把两份交量中一份放入[开边运动](../reconnect/rotation.md)的生成元，保留第三色及其开边。这里尚未排除所得负偏。

## 有限图和结论

磁色 $X,Y,Z$ 含 $\sqrt2$，各自按绝对值开边，块记为 $C,D,E$。三份非负非零光滑紧支磁窗 $f,g,q$，各取 $1/(R^3\sqrt{g_R})$ 单位，块质量分别记为 $u_C(f),v_D(g),t_E(q)$ 等。令 $m_R=R^3 b_R$。非负光滑紧支母窗 $w$ 非零，在 $p$ 处用 $h=h_{l,p}=l^{-3}w((\cdot-p)/l)$。写
$$
 \begin{aligned}
      D(h)&=\frac{1}{2m_R}\sum_i h(i/R)(X_i^2-Z_i^2),\\
      T(h)&=\frac{1}{m_R}\sum_i h(i/R) X_i Z_i,\\
      U(h)&=\Gamma^{XY}(h),\qquad V(h)=\Gamma^{XZ}(h)
                =\widehat{T(h)X(f) Z(q)} .
 \end{aligned}
$$
帽表示给定全部绝对值及三套开边以后，平均各块的独立等概符号。取 $A=A_{XY}$ 为只动 $X,Y$ 两轴、用磁窗 $f,g$ 的正向生成元，$J=\widehat{X(f)X(g)-Y(f)Y(g)}$。

对任意非负非零光滑紧支窗 $\phi$，置 $l_j=2^{-j}$。正性逐个有限图成立，并有下列必要的严格负偏，
$$
   \boxed{\begin{aligned}
       &A V(h)\ge0,\qquad
          \limsup_R\mathbb E[A V(h)]\lesssim 1,\\
       &\limsup_{n\to\infty}\limsup_R \frac1n\sum_{j=1}^n
         \sqrt{l_j}\int\phi(p)\mathbb E[D(h_{l_j,p}) A V(h_{l_j,p})]\,dp<0 .
   \end{aligned}}                                                   \tag{1}
$$
首行的常数在 $p$ 留于固定紧区、$0<l\le1$ 时一致，仍然先固定 $l$。特别第二行与将 $D(h)$ 换成 $D(h)+o(l^{-1/2})$ 的确定误差相容。

## 正导数

在状态 $x_i=|X_i|,\ y_i=|Y_i|,\ z_i=|Z_i|$ 写
$$
      V(h)=\frac1{m_R}\sum_i h(i/R)x_i z_i
                               u_{C_i}(f)t_{E_i}(q).
$$
运动中 $x_i$ 不减、$X$ 块只合并，而 $z_i$ 和 $Z$ 块始终不变，所以 $A V(h)\ge0$。由[旋转分部 (6)](../reconnect/rotation.md#跳率)，
$$
        \mathbb E A V(h)=\mathbb E[J V(h)] .
$$
两色的条件符号律对同色磁单项式的协方差非负，三色独立亦然。将 $J$ 的负项删去，合并帽号，得到上界
$$
           \mathbb E[X(f)^2 X(g) Z(q) T(h)] .
$$
在[纯张量极限](../frequency/residual.md#等式)中，$T(h)$ 是 $\alpha\int h X Z$，这两根内腿只能各接光滑外窗，故有首行所需界。

$D(h)$ 在每次开边跳跃下不变，且 $A D(h)=U(h)$。用 (6) 作用于 $D(h)V(h)$ 得
$$
      \mathbb E[D(h) A V(h)]
           =\mathbb E[J D(h) V(h)]-\mathbb E[U(h)V(h)] .             \tag{2}
$$
这些分部允许这里的测试。固定格点后先在真实角度下平均开边，开边概率在符号不变的各段光滑。过零时所涉同色边的开边概率同时消失，依赖该点自身符号的因子均带相应幅度，其余块质量在隔离该点后连续。也可在开角域分部，边界消失如[能量恒等式 (8)](../reconnect/rotation.md#密度及能量)。对第二项用[两枚交点的下界 (1)](../reconnect/threearm.md#两枚交点的下界)即可。因此只须证第一项对中心平均后是 $o(l^{-1/2})$。

## 同一时刻的符号平均

$J,D$ 都是状态函数。把 $V$ 的帽号拿掉，令
$$
       Q_{R,l}=\sqrt l\int\phi(p)\,D(h_{l,p})T(h_{l,p})\,dp .
$$
则待证为
$$
        \limsup_{n\to\infty}\limsup_R
           \frac1n\sum_{j=1}^n
                 \left|\mathbb E[J X(f)Z(q) Q_{R,l_j}]\right|=0 .      \tag{3}
$$

固定 $l$ 时 $Q_{R,l}$ 收敛到相应的高斯读数
$$
     Q_l=\frac{\alpha^2\sqrt l}2\int \phi(p)
        \left[\int h_{l,p}({:X^2:}-{:Z^2:})\right]
        \left[\int h_{l,p} X Z\right]\,dp .
$$
也有任意固定套的二阶矩收敛，先对光滑测试用联合极限，中心积分用固定尺度的高矩上界支配。

$Q_l$ 只有四次混沌。确实，第一次缩并可能留下的二次项是
$$
  2\iint h_{l,p}(x)h_{l,p}(y)G(x-y)
              [X(x)Z(y)-Z(x)X(y)]\,dx\,dy=0 .
$$
对 $l\le s$，这给
$$
             |\mathbb E Q_l Q_s|\lesssim_\phi \sqrt{l/s}.
$$
四根核全跨两份中心。中心距大于 $C s$ 时按距离负四次积分，付 $C/s$。中心距至多 $C s$ 时固定小窗中的两个位置，大窗中每一位置各接两条边，用 Cauchy 及牛顿核的平方积分后每一位置付 $C s^{-2}$。乘中心近区体积再乘 $\sqrt{ls}$ 即得。计算可先对磁场作更细的共同平滑，估计一致。

在 (3) 的每一项前取一个确定的符号，吸收绝对值。由 $J X(f) Z(q)$ 的二阶范数有界及 Cauchy，只需上界 $n^{-1}\sum_j\pm Q_{R,l_j}$ 的二阶范数。固定 $n$ 的符号表有限，故格距上极限由上面的等比和至多为 $C/\sqrt n$。这就证明 (3) 及 (1)。

若先固定一份共同联合聚点，保留 $J$ 和所有二进尺度的磁窗与张量读数，则对该聚点可逐个 $j$ 取极限，不用 Cesàro 平均。事实上 $Q_{l_j}$ 在二阶空间弱趋零，因它与任意固定光滑磁窗多项式配对后四条内腿全接外窗，仍有 $\sqrt{l_j}$。用多项式稠密和一致二阶界即可。把 $J X(f)Z(q)$ 投影到高斯场后与它配对。这里没有把 $J$ 直接认成高斯场的确定函数。

## 只有第一色的并块能承担负偏

记 $X$ 和 $Z$ 的交量为 $L_{CE}(h)$，用[正向开边率 (3)](../reconnect/rotation.md#跳率)的 $q_{ij}^+$，写
$$
    V_C^Z(h)=\sum_E L_{CE}(h)t_E(q),
$$
以及
$$
    W(h)=\sum_{\substack{ij\text{ 闭于 }X\\ C_i\ne C_j}}
             q_{ij}^+\big[u_{C_i}(f)V^Z_{C_j}(h)
                            +u_{C_j}(f)V^Z_{C_i}(h)\big].
$$
每条无向边只收一次。则 $W$ 是 $A V$ 的跳跃部分，且
$$
       \boxed{\qquad
         \limsup_R\mathbb E|A V(h)-W(h)|^p=0
                       \qquad (1\le p<\infty)
                       \qquad}                                      \tag{4}
$$
对每个固定光滑窗成立，固定 $l$ 后也可对中心积分。因此 (1) 两式的 $A V$ 可直接换成 $W$。这一部分只在原最近邻图上作，不加入额外边。

先说明一次插入的比较。固定绝对值和各边的开闭状态计算非负单项式时，可在常数费用内给指定位置 $i$ 额外乘一枚 $x_i$，只要求原单项式在该点的总次数有固定上界。这里指对开边状态和绝对值的联合律取期望，且允许其它开块信息作非负系数。确实展开 FK 权后给定开边表及其它点的绝对值，第 $i$ 点的密度相对球面绝对值先验与
$$
       \prod_{a=1}^N |s_i^a|^{\deg_a(i)}
$$
只差上下界为常数的因子。$\deg_a(i)$ 是该色从 $i$ 出发的开边数。
开边因子 $\exp(J_{ij}x_i x_j)-1$ 与 $x_i x_j$ 可比，其余指数有界，开块数的因子由边表固定。点的总度数有界，故所述比较由有限多个球面积分的正性得到。重复固定多次亦可，点允许重复。这里只需要开三色，剩余颜色给定真实坐标时应先把这些固定条件积分掉再用全图比较。

下文简记 $u_i=u_{C_i}(f),v_i=v_{D_i}(g),t_i=t_{E_i}(q)$，$f_k$ 表已经含磁单位的格点系数，$h_i=h(i/R)/m_R$。由正向角速度及 $X$ 块不分裂，
$$
 \begin{split}
      A V(h)-W(h)
         &=\sum_i h_i y_i z_i v_i t_i u_i^2
               +\sum_i h_i x_i z_i t_i u_i
                      \sum_{k\in C_i} f_k y_k v_k .
 \end{split}                                                        \tag{5}
$$
两项都非负，每项有任意固定高矩。首项用 $Y,Z$ 交量乘 $\sup_C u_C(f)^2$，第二项用 $V(h)$ 乘 $\sum_D v_D(f)v_D(g)$，绝对值、块符号条件 Jensen 及磁与张量高矩即可。

在首项先将 $u_i^2$ 换成 $u_i$。补一枚 $x_i$ 后，期望至多为常数乘
$$
            \sum_i h_i
             \left\langle X_iY_iZ_i X(f)Y(g)Z(q)\right\rangle .
$$
单点三色的这项至多 $C g_R^{3/2}$。取一份共同非负上包络磁窗 $b_0$，将三枚外腿都放大到它。球面积分配对时，本点三种颜色必须分别接到外端。
把三根内腿都换成 $z=X+\mathrm iY$，外腿换成 $\bar z$，所有这样的配对仍保留且只增加正常数因子。由[单向荷源 (2)](../spur/field.md#一侧荷源)，
$$
         \langle\exp(t z_i+\bar z(b_0))\rangle
                 \le \exp(t\langle z_i\bar z(b_0)\rangle).
$$
取 $t$ 为该二点的倒数，再只留 $t^3$ 的非负系数，即得所需界，因为单点与磁窗的二点由[轴值的增长](../discovery/tilt/leg.md#普通点的高阶预测和差分)及行和至多为 $C\sqrt{g_R}$。因此所求和至多 $C_h g_R^{3/2}/b_R=o(1)$，用 $g_R\lesssim R^{-1}$ 及 $b_R\gtrsim R^{-\rho},\ \rho<3/2$。把 $u_i$ 换成 $u_i^3$ 则仍有固定上界，按 Cauchy 即得原首项的一次均值趋零。

对第二项，内和只须控制各块的上确界。用前述两次插入比较及 $X,Y$ 的交量 $L^{XY}$，
$$
 \begin{aligned}
  \mathbb E\sum_C\left(\sum_{k\in C} f_k y_k v_k\right)^2
    &\lesssim \mathbb E\sum_C\left(\sum_{k\in C} f_k x_k y_k v_k\right)^2\\
    &=\frac{b_R^2}{g_R}
             \mathbb E\sum_C\left(\sum_D L^{XY}_{CD}(f)v_D(g)\right)^2
         \ \lesssim\ \frac{b_R^2}{g_R}=o(1).
 \end{aligned}
$$
末步由 Cauchy，$\sum_{C,D}L^{XY}_{CD}(f)^2$ 是一枚实际无迹张量窗平方的块符号平均，$b_R\lesssim g_R\to0$ 由同一荷源上界。故 (5) 两项的一次均值都趋零，结合任意固定高矩给出 (4)。

## 正的并块权下不动的量

如果 $F$ 是在 $X,Y$ 运动时保持不变的有界测试，例如只用 $X_i^2+Y_i^2$ 和第三色坐标，则有
$$
       \mathbb E[F\, A V(h)]
                   =\mathbb E[F J V(h)] .
$$
这可先对光滑振幅测试及固定开边外的第三色资料作分部，再用有限测度的唯一性。两边固定尺度 $h$ 下，左侧由 (4) 还可换成 $W(h)$ 加趋零的误差。因此在并块增量的正权下，不动部分的取点仍受一份 $X,Z$ 交量与磁窗的矩控制。这个约束与 (1) 中会变化的 $X^2-Z^2$ 偏置需要同时满足。
