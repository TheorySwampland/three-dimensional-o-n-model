# 从一张平面半径表读出长波刚度

三维最近邻单位球面铁磁，$2\le N<\infty$，固定 $\beta>0$。在[磁化长度定理](../../continuity/sphere.md)中的平移遍历态 $\nu_e$ 取样，磁化为 $m e$，$|e|=1$。任取固定内部平面 $P$，也用 $P$ 表示投影，置
$$
   p=|Pe|,\qquad r_i=|Ps_i|,\qquad
   c=\begin{cases}
          \rho p^2,\quad \rho=m^2/A_T,&m>0,\\
          \rho_*,&m=0 .
       \end{cases}
$$
$A_T$ 是单横向牛顿核系数，$\rho_*$ 用[零磁化曲率式 (3)](../../continuity/pressure-reverse.md#一　零磁化时的格点输入)。无磁化时 $c=0$ 已知覆盖 $N=2$ 和 $N\ge4$，这里容许 $N=3$ 的未知值。下文为研究证明，待复核。

## 两个读数

仅取 $r$，令 $\langle\cdot\rangle_{\beta,r}^+$ 是整格圆周模型的齐向边界态，边强为 $\beta r_i r_j$，边界角为零。角坐标记为 $\theta_i$，$X_i=r_i\cos\theta_i$。从原态取得角时，$Pe\ne0$ 就将第一轴取成 $Pe/p$，否则任取。对有限支撑的实边表 $b$ 和非负点表 $h$，置
$$
 \begin{aligned}
   L_r(b,h)
     &=\log\left\langle
          \exp\left\{\sum_i h_i X_i+\beta\sum_{ij}r_i r_j
          [\cos(\theta_i-\theta_j-\mathrm i b_{ij})
                      -\cos(\theta_i-\theta_j)]\right\}
                                     \right\rangle_{\beta,r}^+,\\
   K_r[b]&=\left.\frac{d^2}{dt^2}\right|_0 L_r(tb,0).
 \end{aligned}
$$
只数正向边。两者均为非负实数。$K_r$ 是给定半径后**整数电流**的协方差二次型。若用实自旋流的协方差来算，还需用接触项减去它。

取光滑紧支的实向量场 $u$ 和非负标量场 $f$，按下式采样，
$$
 b^R_{x,j}=u_j((x+\mathbf e_j/2)/R),\qquad f^R_x=f(x/R).
$$
$\mathsf P$ 是 $\mathbb R^3$ 上投影至无散场的正交投影。则
$$
 \boxed{\qquad
       R^{-3} K_r[b^R]\ \longrightarrow\ c\|\mathsf P u\|_2^2 .
       \qquad}                                                        \tag{1}
$$
还有，对任意 $\epsilon_R>0,\ \epsilon_R\to0$，
$$
 \boxed{\quad
   \frac{L_r(\epsilon_R b^R,\epsilon_R^2 f^R)}{\epsilon_R^2 R^3}
          \ \longrightarrow\
       m p\int f+\frac c2\|\mathsf P u\|_2^2
                  \qquad\text{若 } \operatorname{div}u=0
                                      \text{ 或 } f=0 .
        \quad}                                                       \tag{2}
$$
收敛均在半径律下的任意有限阶 $L^q$ 中成立。$R$ 取正整数。特别是 (2) 不限于中心极限的偏移强度 $R^{-3/2}$，也允许比 $1/R$ 大的趋零偏移。磁项不为零时，径向常数 $m p$ 和流系数 $c$ 在**同一张**条件图上出现。

## 先取条件律

由[平稳替换与条件方向](../../embedding/charge-axis.md#给定正交补的方向律)，给定整个平面外投影后，角律就是上述齐向边界态，它只依赖 $r$。$N=2$ 时直接用圆周分类。因而给定半径也有这个条件律。对任意固定有限支撑的测试，可先在有限盒用齐向边界，再送到全格。固定外角可以作为同一个角零标签，所有局部指数和导数都能直接传递。

由[共同定向式 (1)、(3)](../../continuity/cumulant.md)和[纯虚偏移的单调性](../../lee/potential.md#纯虚偏移的单调性)，有
$$
 \begin{aligned}
       0\le K_r[b]&\le\beta\sum b_{ij}^2,\\
 L_r(b,h)&\ge
        \sum h_i\langle X_i\rangle_{\beta,r}^++\tfrac12 K_r[b],\\
 L_r(2b,4h)&\ge4L_r(b,h),\\
 L_r(b,h)&\le\sum h_i+\beta\sum(\cosh b_{ij}-1).
 \end{aligned}                                                       \tag{3}
$$
第二行先取实场的 Jensen 下界，再将有实场的纯虚偏移增量降到无场。第三行将实场单独按凸性放大，偏移增量先在固定实场下倍增，再将实场提高到四倍。最后一行直接对角积分取模。条件下角流均值为零，故 $\mathbb E K_r$ 恰为原自旋的相位曲率。由[有序点刚度张量 (1)](../../continuity/stiffness.md#定理)或无磁化曲率式，按 Fourier 变换有
$$
            R^{-3}\mathbb E K_r[b^R]\longrightarrow
                                  c\|\mathsf P u\|_2^2 .              \tag{4}
$$
这里用有界乘子及离零的长波极限，采样后频率缩放为 $1/R$，其余频带可由光滑性舍去。磁项的条件均值和除以 $R^3$ 由遍历定理趋于 $mp\int f$，因为条件均值是半径表的平移协变函数。

## 用半径本身补偿选向

先设 $\operatorname{div}u=0$。要点是直接估计**取对数以前**的自旋积分，同时在单点加一项依赖半径的补偿。单用[紧支撑键变形 (2)](gauge.md#结论)中的方向上确界会把 $p$ 换成一。

具体地，设 $\epsilon=\epsilon_R\downarrow0$，$v$ 为任意固定实光滑紧支函数，记 $v^R_i=v(i/R)$。有
$$
 \begin{aligned}
 &\limsup_R\frac{1}{\epsilon^2 R^3}
       \log\mathbb E\exp\big\{L_r(\epsilon b^R,\epsilon^2 f^R)
                           +\epsilon^2\sum_i v^R_i r_i^2\big\}\\
 &\qquad\le
   \int\sup_{|e'|=1}\left[
       m f(x)\,e'_X
        +v(x)\nu_{e'}(r_0^2)
        +\tfrac12 c(e') |u(x)|^2\right]\,dx .                        \tag{5}
 \end{aligned}
$$
$c(e')$ 用 $e'$ 代替 $e$ 定义。说明对所引键变形证明的改动。条件期望还原为原态积分后，边仍为单平面的复转动。另有实单点项 $\epsilon^2(f^R_i X_i+v^R_i r_i^2)$。在反射复制中此项只随点移动，在镜面上平分。在[有限盒展开 (4)](gauge.md#继续折叠与条件方差)中将它除以 $\epsilon^2$ 后加到 $H$，不影响二阶的条件方差。固定窗的倾斜仍是 $O_l(\epsilon^2)$。有序时每个局部方向上多出前两项，见[单点二次项的同时极限](../../continuity/charge-length-limit.md#二　正磁化时同时选择方向)。无磁化时方向只有同一态，在[频率上界](gauge.md#以谱估计扣除后的代价)中只用一个单位转动表及无磁化曲率式即可。所有涉及输入单元大小的 $R^{-1}$ 只用于剖面在固定格窗内渐近常数及接缝占比趋零。小偏移参数则处处用 $\epsilon$，固定盒的三次误差除以 $\epsilon^2$ 后趋零。铺满的单元仍取边长 $O(R)$，先对每个 $R,\epsilon$ 取足够大的辅助周期，所有分母和复制误差均可取 $o(\epsilon^2 R^3)$。这就给 (5)。

当 $N=2$ 时 $p=1$，(5) 取 $v=0$ 即已在 $e$ 处取到上确界。以下选补偿时只考虑 $N\ge3$。当 $m>0$ 时，记 $a=\nu_{e_X}(X_0^2-Y_0^2)>0$，$Y$ 是平面内另一坐标。由[单点球谐下界](../../embedding/charge-axis.md)及稳定子对称，
$$
        a\ge m^4,\qquad
        \nu_{e'}(r_0^2)=2(1-a)/N+a|Pe'|^2 .
$$
对 $p>0$ 取
$$
            v=-\frac1{2a}\left(\rho |u|^2+\frac m p f\right).
$$
于是 (5) 右侧的被积式在 $e'=e$ 取到上确界，因为剩下的变项至多是 $mf(t-t^2/(2p))$，$t=|Pe'|$。若 $p=0$，用任意小的 $p'>0$ 代替分母中的 $p$，上确界与在 $e$ 处的值之差至多为 $m p'f/2$。若 $m=0$，直接取 $v=0$。

先要求 $\epsilon\ge1/R$。由 (5) 对补偿后的读数使用指数 Markov 界，超过上界任意固定正数的概率至多为 $e^{-c'R}$，其中 $c'$ 可依赖这份误差。再按遍历定理去掉补偿项。$p=0$ 时对可数个 $p'\downarrow0$ 使用。因而 (2) 左边的上极限几乎处处不超过右边。任意更小的 $\epsilon$ 可用 (3) 第三行逐次放大到 $[1/R,2/R]$，所得归一化读数只会变大。这给出每条指定序列的几乎处处上界。

由 (3) 第二行和 (4)，(2) 左边均值的下极限已经达到同一常数。又有 (3) 的一致上界，故得到所有有限阶的收敛。同一个夹逼也给出 (1)，因为条件磁项已由遍历定理识别。

## 去掉梯度

现在取一般 $u$，只看 $f=0$。任一紧支格点函数的梯度可在 $L_r$ 和 $K_r$ 中自由加减，在有限盒中沿角度变量平移即可。对 $\varphi\in C_c^\infty(\mathbb R^3)$，取格点函数 $R\varphi(x/R)$，其格梯度与 $(\nabla\varphi)^R$ 一致相差 $O_\varphi(1/R)$，只涉及 $O_\varphi(R^3)$ 条边。因此 (5) 可用 $u+\nabla\varphi$ 代替 $u$，因为该处的推导不使用无散性。也可直接在 (5) 的边表中加精确格梯度，固定格窗上的剖面极限相同。补偿后得到 (2) 左边的上极限至多为 $c\|u+\nabla\varphi\|_2^2/2$。取一列紧支梯度逼近 $-(1-\mathsf P)u$，再用 (4) 和 (3) 即得 (1)、(2) 的全体断言。

特别地，偏移强度取 $R^{-3/2}$，任意有限族边测试的条件整数电流趋于协方差 $c\,\mathsf P$ 的高斯场，条件律依半径概率收敛，且各阶条件矩也依概率收敛。可在每一子列中抽取使有理线性组合的矩母函数几乎处处收敛的子列，再用 (3) 在紧集上的一致指数矩界。以上没有把整个条件核替换成平均核。尚未证明沿全尺度的几乎处处下界。
