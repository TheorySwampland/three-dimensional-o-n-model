# 任意分量的球面 Lee–Yang 定理

取有限图，每点先验为 $S^{N-1}$ 上均匀概率，整数 $N\ge2$。写 $s_i=(X_i,V_i)$，$V_i\in\mathbb R^{N-1}$。本页给出一个任意分量的无零点定理，含多项式稳定逼近。使用[波算子闭包](cone-heat.md)，与[四分量高斯行列式](../dimer-hit/complex.md)走不同的证明。以下为研究推导，待独立复核。

## 实铁磁图

除复外场 $\sum_i (h_i X_i+k_i\cdot V_i)$ 外，指数中的作用取
$$
   \sum_{ij}\left[J_{ij}X_i X_j+V_i^{\mathsf T}L_{ij}V_j\right]
                   -\sum_i V_i^{\mathsf T}A_i V_i ,
       \qquad J_{ij}\ge\|L_{ij}\|_{\rm op},\qquad A_i\succeq0 .
$$
每条边取一个方向，计一次。矩阵实，点积在复化时双线性。记配分为 $Z$。则
$$
  \boxed{\qquad
      Z(h,k)\ne0\quad\text{若每个 } i\text{ 都满足 }
                  \operatorname{Re}h_i>|\operatorname{Im}k_i| .
  \qquad}                                                             \tag{1}
$$
右侧取欧氏长度。且 $Z(-\mathrm i x_0,x')$ 是实系数多项式在复紧集上一致的极限，每个逼近在
$\operatorname{Im}x_{i0}>|\operatorname{Im}x_i'|$ 上无零点。允许 $k_i$ 在实方向任意大并随点改变。

## 两个独立荷源及定向作用

再写 $V_i=(Y_i,u_i)$，$z_i=X_i+\mathrm i Y_i$。允许改用
$$
   \sum_{ij}\left[J^+_{ij}z_i\bar z_j+J^-_{ij}\bar z_i z_j+
                       u_i^{\mathsf T}L_{ij}u_j\right]
       +\sum_i\left[p_i z_i+q_i\bar z_i+
                        a_i\cdot u_i-u_i^{\mathsf T}A_i u_i\right],
 \qquad
 \begin{cases}
 J^\pm_{ij}\ge0,\quad \|L_{ij}\|_{\rm op}\le 2\sqrt{J^+_{ij}J^-_{ij}},\\
 A_i\succeq0,\quad a_i\in\mathbb R^{N-2}.
 \end{cases}                                                         \tag{2}
$$
矩阵仍实。则
$$
   \boxed{\qquad Z(p,q)\ne0\qquad
                       (\operatorname{Re}p_i,\operatorname{Re}q_i>0). \qquad} \tag{3}
$$
事实上可同时让 $a_i$ 复化，要求
$4\operatorname{Re}p_i\operatorname{Re}q_i>|\operatorname{Im}a_i|^2$
且两个实部为正。无定向偏差时原来的各向同性边取 $J^+_{ij}=J^-_{ij}=J_{ij}/2$。

对实 $a_i$，$Z(-\mathrm i x,-\mathrm i y)$ 有实稳定多项式逼近，且在原变量 $p,q$ 下逼近式中每个单项式的两类总次数相等。下文还会说明原变量下系数非负。特别可以对任意多个非负方向作源微分，结果仍在原半平面无零点或恒零。这允许在[两种荷源的协方差](../center-plane/charge.md)之前作任意固定次同号或异号插入。

## 单点逼近

置 $\nu=N/2$，$Q(x)=x_0^2-|x'|^2$。均匀方向的偶矩给
$$
 \int e^{-\mathrm i x_0 X+x'\cdot V}\,d\sigma
    =\sum_{j\ge0}\frac{(-Q(x)/4)^j}{j!(\nu)_j}.
$$
右边以如下齐次多项式在 $s=1$ 的值逼近，
$$
     H_m(x,s)=\sum_{j=0}^m
         \frac{\binom mj}{(\nu)_j}
              \left(\frac{-Q(x)}{4m}\right)^j s^{2m-2j}.
                                                                         \tag{4}
$$
视为 $Q$ 的多项式，$s=1$ 时根全正。确实作变量代换 $Q=4m t$ 后等于
$$
   \frac{t^{1-\nu}e^t}{(\nu)_m}
       \left(\frac{d}{dt}\right)^m(e^{-t}t^{m+\nu-1}).
$$
按权 $e^{-t}t^{\nu-1}$ 在正半轴积分，对低于 $m$ 次的多项式都正交，分部的零端边界项因 $\nu>0$ 消失。若变号点少于 $m$ 个，取这些点上的一次因子的乘积相乘即矛盾。故 $H_m$ 是常数乘若干 $Q(x)-c s^2$，$c>0$。每个因子都沿 $x_0>|x'|$ 双曲，因为沿任一这样的方向直线，时间坐标为零处函数非正，最高项系数为正。所有点取乘积，以同一个 $s$ 齐次化，得到沿乘积锥双曲的多项式。

## 一条边

令 $D_{i0},D_{i\ell}$ 是在 $x_{i0},x'_{i\ell}$ 上的偏导。对原单点积分插入 $X_i$ 对应 $\mathrm i D_{i0}$，插入 $V_{i\ell}$ 对应 $D_{i\ell}$。同时对两点取方向
$$
                  b_\alpha=(e_\alpha,\Lambda e_\alpha)
                              \quad (0\le\alpha<N)
$$
其余点取零。$\Lambda$ 为保持 $Q$ 及未来锥的实线性变换。故满足[波算子的球条件 (1)](cone-heat.md#陈述)。对 $\gamma\ge0$ 施行
$$
       \exp\left[-\frac{\gamma s^2}2
                  \left(D_{b_0}^2-\sum_{\ell=1}^{N-1}D_{b_\ell}^2\right)\right].
                                                                         \tag{5}
$$
保留双曲性。两份同点项各对应插入 $\gamma|s_i|^2/2$ 的指数（取齐次变量 $s=1$），在单位球上只给常数。交叉项在 $\Lambda=1\oplus O$、$O$ 正交时对应
$\gamma (X_i X_j+V_i^{\mathsf T}O^{\mathsf T}V_j)$。任意实收缩都是正交矩阵的凸组合，由奇异值分解后将每个奇异值写成 $\pm1$ 的凸组合即可。因此把一条边拆成有限条平行边便得 (1) 所需的作用。

对 (2) 的单边，先取两个强度都正，设
$$
        \gamma=2\sqrt{J^+J^-},\qquad
        t=\tfrac12\log(J^+/J^-),\qquad
        \Lambda=
          \begin{pmatrix}\cosh t&-\sinh t\\-\sinh t&\cosh t\end{pmatrix}
                    \oplus O .
$$
这是允许的变换。交叉项的前两坐标给
$$
 \gamma\big[\cosh t\,(X_iX_j+Y_iY_j)
               +\mathrm i\sinh t\,(Y_iX_j-X_iY_j)\big],
$$
即所需的两向作用。其余坐标仍取正交矩阵的凸组合。若只有一个方向有边权，所需的纯定向项就是
$-J^+ (D_{i0}+D_{i1})(D_{j0}-D_{j1})$
或换向版本。这也是两个闭锥方向的负混合微分，对应 $b_0$ 取两方向的半和、$b_1$ 取半差。没有多余的同点项。

最后，单点的 $-a V_{i1}^2$ 可在球面上写成
$a(X_i^2+\sum_{\ell\ne 1} V_{i\ell}^2)-a$。所需微分正是只在该点取时间方向及除第一根空间轴外其余空间方向的负波算子，满足同一闭锥条件。旋转空间坐标再按谱分解就得到任意 $A_i$。在 (2) 中只在 $u$ 块上选受惩罚的方向。每次操作都保留齐次化变量 $s$，最后置一并除去所有已知的正标量因子。

## 传到整个积分

上述指数微分在多项式上都只是有限和。为证整个构造在紧集上收敛，可逐项展开总的二阶微分指数。$s=1$ 时，所有 $H_m$ 的单项式系数取绝对值后，由
$$
      \sum_{j\ge0}
        \frac{((x_0^2+\sum_\ell (x'_\ell)^2)/4)^j}{j!(\nu)_j}
              =\int e^{x_0 X+x'\cdot V}\,d\sigma
$$
逐项支配。右边在有界非负实参数上，每一个任意阶混合偏导的绝对值都至多为同一个常数，因为每个自旋坐标的模至多一。各点相乘后亦然。将二阶微分写成有限个常系数单项的和并取系数绝对值和 $B$，则指数中的第 $l$ 项在给定复紧集上一致至多为 $C B^l/l!$。可逐项取极限，恢复球面积分内的实际指数作用。这一步没有让微分阶数随逼近阶数作未经控制的替换。

由 Hurwitz 定理，极限在锥管中仍无零点，除非恒零。实图可在零场得严格正值。定向作用情形，在 $p=q=0$ 及 $a$ 实时先给定所有 $u$，按平面角的指数展开，保留逐点荷平衡的非负项，常数项为一。故也不恒零。此处连通的锥管上虽可能在边界才给出非零测试值，但整个函数连续，恒零仍不可能。

## 平面荷的逼近系数

在 (2) 中代入
$$
              x_{i0}=\mathrm i(p_i+q_i),\qquad
              x'_{i1}=\mathrm i(p_i-q_i),\qquad x'_{i,\perp}=a_i .
$$
这使得锥管条件正好给出 (3) 及其复化。令 $a_i$ 为实。单点 (4) 在原两个荷中只含 $p_iq_i$。各双点及同点微分保持两类总次数之差为零，因前两坐标中只用到一正一负的导数，其余只对 $a$ 求导。设得到的实多项式为 $R(p,q)$。取各 $y_j$ 的足够高次数 $k_j$，则
$$
     \prod_j y_j^{k_j}\,R(-\mathrm i x,\mathrm i/y)
                   =\prod_j y_j^{k_j}\,R(x,1/y)
$$
是实齐次稳定多项式。等号来自两类总次数相同，稳定性用 $-1/y$ 保持上半平面。实齐次稳定多项式的非零系数同号。事实上在正实正交象限它不为零，因可同时乘 $\mathrm i$。对任一未消失的单变量偏导，乘回该正变量后的符号与原式相同，因为其余变量固定在正轴时只有非正实根。这一点可将其余变量从上半平面取极限，并用实系数。偏导仍稳定或恒零，由一元对数导数及 Hurwitz 定理。迭代至最高阶即得同号。由于 $R(0,0)$ 收敛到正数，对一切充分大的 $m$ 得到非负系数。

对 $R(-\mathrm i x,-\mathrm i y)$ 取非负方向导数也保持稳定或给零，可加一个沿此方向的上半平面变量再微分、特化。由紧一致收敛，这传到整个函数。因而 (2) 在任意有限 $N$ 给出[三分量平面荷](heisenberg.md#配分函数的稳定逼近)所列的三种性质。它处理一个指定的平面及受范数条件限制的其余作用，尚未由此推出各向同性点积对任意另一条键的正关联。
