# 有偏移的层差与逐荷间距

沿用[有序长柱](spectrum.md)的 $N\ge2$、周期正方形截面、$A=L^2$ 和无限时间。整数荷允许取负，$E_{-q}=E_q$，首向量给出的单层概率是 $\mu_q$。记
$$
  d_j=E_j-E_{j-1},\qquad
  \gamma_q=d_{q+1}-d_q,\qquad
  u_q=(d_q+d_{q+1})/2 .
$$
本页在两个相邻斜率的正中作层差比较。这样消去一阶漂移，也适用于 $E_q$ 本身很大的荷。以下为研究推导，待复核。

## 结论

在固定有序点 $m=m_*(\beta)>0$，对 $0\le q=o(A)$ 有
$$
      \boxed{\qquad
        0<\gamma_q\le C_{\beta,N}
                     \big[A^{-1}+(q/A)^2\big].
              \qquad}                                                \tag{1}
$$
对 $1\le q=o(L)$ 还有
$$
      \boxed{\qquad
                   \limsup A\gamma_q\le 1/(\beta m^2) .
              \qquad}                                                \tag{2}
$$
其中固定荷在 $N\ge3$ 时由[球面本征值的凹性](concavity.md)给出。$\gamma_0=2E_1$，故不在 (2) 内。对 $N=2$，(2) 可扩大到 $0\le q=o(A)$。对 $N=3,4$，任意 $q=o(A)$ 还满足 $\limsup A\gamma_q\le N/(\beta m^2)$。后两项见末节。圆周的这一间距上界也可直接由[双副本上界](../../large-charge/quadratic.md#结论) $\gamma_q\le 2 E_1$ 与[固定一荷 (1)](spectrum.md#结论)得到。末节同时涉及偏移后的整层均值。

例如把 $E_q$ 按 $q/L$ 线性插值，在每个有界区间上可取一致收敛的子列，且斜率同时一致趋于一个 Lipschitz 函数。任一极限是偶的凸函数 $e$，满足
$$
            t^2/(2\rho)\le e(t)\le t^2/(2\beta m^2)
$$
以及 $0\le e''\le C_{\beta,N}(1+t^2)$ 几乎处处。确实由 (1) 把每格常斜率改为相邻斜率的线性插值，一致误差为 $O(1/L)$，用[首能量的两界](spectrum.md#结论)即可。$q/L$ 为固定正数量级时，未由此确定极限函数。

## 一　复旋转后的高斯平移

令 $T_u=e^{u Q}T$ 为实化学势 $u$ 的转移，$Q$ 是第一平面的层荷，$P_u=T_u/\|T_u\|$。$P_u$ 为正自伴压缩，但其自旋核可取非实值。取各点任意实向量 $b_x$，写 $b_x^\parallel$ 为它在第一平面的投影，$b_x^\perp$ 为余部，$F=\sum_x b_x\cdot s_x$。则
$$
 \boxed{\quad
        \|e^{tF}P_u e^{-tF}\|\le
         \exp\left\{\frac{t^2}{2\beta}
             \sum_x(|b_x^\perp|^2+\cosh u\,|b_x^\parallel|^2)\right\},
                       \qquad t\in\mathbb R .
       \quad}                                                        \tag{3}
$$
这里 $b_x$ 可在活动平面内，$F$ 不需要保持荷。零偏移见[时间键的高斯表示](../../large-charge/commutator.md#高斯平移)。

为证 (3)，合并一层的实向量，写竖核为 $\exp(\beta s^{\mathsf T}D s')$，其中 $D$ 逐点为第一平面的纯虚转动及其余恒等，方向按 $Q$ 选取。矩阵 $D$ 正定 Hermite。置 $w(s)=\sqrt{\beta}D^{1/2}s$，对复向量 $w$ 在对称张量空间取指数向量
$$
                    e_w=(1,w,w^{\otimes 2}/\sqrt{2!},\ldots).
$$
竖核就是 $\langle e_{w(s)},e_{w(s')}\rangle$，内积对第二变量线性。给指数向量附上原来的层内半权和归一化平方根，所得积分映射 $C$ 满足 $C^*C=P_u$。对 $v=t D^{-1/2}b/\sqrt{\beta}$，算子
$$
             U_v e_w=e^{-|v|^2/2-v^*w}e_{w+v}
$$
保持内积，逆为 $U_{-v}$。于是
$$
                e^{tF}P_u e^{-tF}=e^{|v|^2/2} C^*U_v C .
$$
计算 $b^{\mathsf T}D^{-1} b$ 即证 (3)。相同范数界在复 $t$ 上只需用其实部，因为虚部给幺正共轭。

## 二　支撑斜率的中点

由[严格荷凸性](../../continuity/charge-face.md)，取 $u=u_q$ 时 $P=P_{u_q}$ 的唯一首态为 $\psi_q$，首值一，相邻两荷的首值都是 $\exp(-\gamma_q/2)$。由 (3) 在首态上取实部二次系数，
$$
    2\langle F\psi_q,(1-P)F\psi_q\rangle
          \le \beta^{-1}\sum_x
                         (|b_x^\perp|^2+\cosh u_q\,|b_x^\parallel|^2).
                                                                    \tag{4}
$$
这是因为二阶导数为 $[F,[F,P]]$，且零点导数的实部为零。对第一平面复坐标 $z=X+\mathrm iY$ 在边长 $R$ 的正方块取平均 $Z_R$，对两个实坐标用 (4)，再用 $Z_R,\bar Z_R$ 各移动一荷，得
$$
       \boxed{\quad
       (1-e^{-\gamma_q/2})\,\mu_q |Z_R|^2
                         \le \frac{\cosh u_q}{\beta R^2}.
              \quad}                                                 \tag{5}
$$
(3)–(5) 都无需有序。按[整层试探](../../phase-diagram/flux.md)和凸性，对 $q=o(A)$ 有 $E_q\le Cq^2/A$ 及 $|u_q|=O((1+q)/A)$，后一项用到 $2(q+1)$ 的割线。

回到有序点。$q\to\infty,\ q=o(A)$ 时[方向选取](neutral.md)给
$$
                        \lim_{r\to\infty}\lim_L\mu_q |Z_r|^2=m^2.
$$
对固定 $q$，右侧改成 $m^2(q+1)/(q+N/2)$，见[固定荷方向律](direction.md)。对 $r\le R\le L$ 有
$$
              \mu_q |Z_r-Z_R|^2\le C(1/r+R^2 E_q/A) .                \tag{6}
$$
这正是[两种平均 (6)](neutral.md#二横向的两种平均)在两个平面坐标上的用法。平方和乘子保持荷，在取转移范数时可直接取全空间。选 $R=\max(1,\lfloor c\min(L,A/(1+q))\rfloor)$，$c>0$ 取充分小的固定数。则 $R\to\infty$，(6) 给 $\liminf\mu_q |Z_R|^2>0$，其中常数统一于固定荷和趋于无穷的荷。由 (5) 得 (1)。

## 三　单位相位只付切向代价

设沿所取列 $q=o(A)$ 有 $|Z_L|\to m$ 依 $\mu_q$ 概率。则 (2) 成立。这个假设在 $q\to\infty,\ q=o(L)$ 时由 (6) 可取 $R=L$ 得出。固定 $q$ 时若 $N=2$ 同理。

写 $Z=(\Re Z_L,\Im Z_L)$，$\psi=\psi_q$，$B_{ij}=[Z_i,[Z_j,P]]$。由 (3) 及半径 $\sqrt A$ 的 Cauchy 估计，任意固定 $k$ 重的坐标交换子范数为 $O_k(A^{-k/2})$，多个坐标用极化。这使得对实多项式 $f$ 有
$$
       [f(Z),[f(Z),P]]
          =\sum_{i,j}(\partial_i f)(Z)B_{ij}(\partial_j f)(Z)
                                          +O_f(A^{-3/2})              \tag{7}
$$
按算子范数成立。用乘积规则展开，每将一个坐标因子移过二重交换子只损失三重交换子。

若 $\mu$ 为 $Z$ 的任一极限律，则沿进一步子列，$A\langle g(Z)\psi,B_{ij} h(Z)\psi\rangle$ 对一切实多项式 $g,h$ 有实部极限。由三重交换子界，极限只依赖 $gh$。它可写成 $\int gh\,dB_{ij}^*$，其中实对称矩阵测度满足
$$
                        0\preceq B^*\preceq \beta^{-1}I\,\mu .        \tag{8}
$$
事实上令 $v=g(Z)\psi$，则 $\|(1-P)v\|=O_g(A^{-1/2})$ 且 $\langle v,(1-P)v\rangle=O_g(1/A)$，由一重交换子及 (7) 即得。对任一实单位向量 $a$，用 (3) 于
$$
              \Re\langle v,e^{t\sqrt A\,a\cdot Z}
                           P e^{-t\sqrt A\,a\cdot Z}v\rangle .
$$
常数项趋于 $\int g^2\,d\mu$，奇数项为零，二次以上余项为 $O_g(t^4)$，由复盘上一致界得到。先送 $A$ 再送 $t\to0$，得 (8) 的上界。为证下界，可在 (7) 对 $f=g(Z)\cos(k a\cdot Z)$ 和 $g(Z)\sin(k a\cdot Z)$ 的两份能量求和。这里可先对每个固定 $k$ 用幂级数，(7) 的误差常数至多按单项式次数的固定幂增长并乘系数绝对值之和，因 $|Z_i|\le1$。能量非负，极限中交叉项相消，扣除与 $k$ 无关的 $g$ 的能量后得 $k^2$ 乘 $g^2$ 对 $a^{\mathsf T}B^*a$ 的积分。送 $k\to\infty$ 即得下界。上述极限泛函在一致范数下有界是因为 $A\|B_{ij}\|\le C$，故可先取矩阵测度再用平方逼近。

取复多项式
$$
       f(Z)=(Z_1+\mathrm i Z_2)
                \left[\frac1m-\frac{|Z|^2-m^2}{2m^3}\right] .
$$
在半径 $m$ 的圆上模长为一，径向导数为零，切向单位导数的模为 $1/m$。由 (7)–(8) 作用于其实虚部，合计的两份 $2A$ 倍能量上极限至多 $1/(\beta m^2)$。而合计下界为 $2A(1-e^{-\gamma_q/2})\mu_q|f|^2$。这给 (2)。

## 四　正关联允许直接使用整层

若 $N=2,3,4$，任取 $q$ 及同层两点 $x,y$，有
$$
        \mu_q\Re(z_x\bar z_y)\ge\mu_0\Re(z_x\bar z_y) .               \tag{9}
$$
先取有限时间周期，把化学势置为 $u_q$。给定全部活动平面半径 $r$ 及余部，按[纯虚偏移的增边不等式 (2)](../../lee/potential.md#纯虚偏移的单调性)，在 $x,y$ 间添一条**无偏移**的平面边并在零强度处求导。条件平面点积在偏移后不小于未偏移时。同一不等式也说明用来改变半径律的两份平面配分比随每个半径不减。未偏移的条件点积是 $r_xr_y$ 乘条件圆周余弦均值，也是非负递增函数。这里平面积分已经是实数，后面的半径权同样为正。

两块维数为 $2$ 与 $N-2$ 时，在所列范围内零偏移半径律有[正关联](../../embedding/association/rank.md#适用范围)，$N=2$ 则半径固定。故再按两份半径律比较得到同一结论。最后送时间趋于无穷，由第二节的单重首态即得 (9)。这只比较每个荷与零荷，没有比较两个非零荷。

所以 $\liminf\mu_q |Z_L|^2\ge 2m^2/N$。代入 (5) 即给所列 $N=3,4$ 的上界。对 $N=2$，还知道 $|Z_L|\le m+o_{\Pr}(1)$。事实上各平移的 $Z_r$ 平均正是 $Z_L$，故 $\mu_q(|Z_L|-m)_+\le\mu_q(|Z_r|-m)_+$，先取局部极限再令 $r\to\infty$ 即得。因而整个层均值的模依概率趋于 $m$，可用第三节。更高分量在 (9) 处缺余部的两键比较，(1) 及 (2) 的原范围没有使用此条件。
