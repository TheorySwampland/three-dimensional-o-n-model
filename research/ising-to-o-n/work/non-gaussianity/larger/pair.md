# 高斯磁窗下横向二荷方差的全部增长仅来自奇异点对

**研究推导，待复核。** 固定有限铁磁球面图列，允许任意确定半径。至少留三根空轴，其他实轴允许任意实线性场。用 $X,Y,Z$ 记三根空轴的实际坐标乘 $\sqrt2$，$z=(X+\mathrm iY)/\sqrt2$，$\zeta=(Y+\mathrm iZ)/\sqrt2$。下标 $t$ 表按 $e^{tX_F}$ 归一倾斜。设 $F,v\ge0$，
$$
     \langle X_F^2\rangle=1,\qquad
              1-\tfrac13\langle X_F^4\rangle\to0,\qquad
     Q=\sum_i v_i z_i^2,\qquad \langle |Q|^2\rangle\le C.
$$
记
$$
 \begin{aligned}
 b_i(t)&=\tfrac12\langle \zeta_i^2\bar\zeta_F^2\rangle_t,\qquad b_i=b_i(0),\\
 k_{ij}(t)&=\langle\zeta_i^2\bar\zeta_j^2\rangle_t,\qquad
 l_{ij}(t)=\int T_i^\gamma T_j^\gamma\,d\mu_{FF}^t(\gamma),\\
 w_{ij}(t)&=\int T_i^\gamma T_j^{\gamma'}\,
                                   d\Pi_{(F,F),(F,F)}^t(\gamma,\gamma').
 \end{aligned}
$$
$\mu^t$ 和 $\Pi^t$ 读[实际时间](../traceaxis/active.md#普通链的绝对时间)，一条或两条指定普通桥只除同一份配分，不接场腿，余图保留所有实场。切一次即得 $\int T_i\,d\mu_{FF}^t=b_i(t)$。不带 $t$ 的二荷矩均在未加 $tX_F$ 的图上计算。

## 结论

有一列非负数表 $e_{ij}$ 满足 $\sum_{ij}v_i v_j e_{ij}\le C'$，对任意固定实数 $t$，
$$
   \boxed{\begin{aligned}
     \sum_{ij}v_i v_j\big(&|w_{ij}(t)-b_i b_j|
                       +|l_{ij}(t)-l_{ij}(0)|\\
                      &+|k_{ij}(t)-k_{ij}(0)-t^2 e_{ij}|\big)
                                         \longrightarrow0,\\
       \sum_{ij} v_i v_j\min(e_{ij},b_i b_j)&\longrightarrow0 .
   \end{aligned}}                                                    \tag{1}
$$
所以单条桥双访与两条桥各一访都以总变差稳定。两条桥的一访乘积还渐近分解为独立乘积。横向二荷方差至多按场强平方增长，若有非零增长，其点对测度渐近支在 $v_i b_i\,v_j b_j$ 质量趋零的点对集上。这里允许对角线。若 $b=\sum_i v_i b_i\to0$，末项没有给出限制。

## 有限图上按磁端接法分开

令 $R(t)=\langle e^{tX_F}\rangle$，$m_{ij}(t)=\langle z_i^2\bar z_j^2\rangle_t$。有
$$
 \begin{aligned}
    \langle z_i^2\rangle_t&=\tfrac12 t^2 b_i(t),\\
    \langle z_i^2 z_j^2\rangle_t&=\tfrac14 t^4 w_{ij}(t),\\
    m_{ij}(t)&=k_{ij}(t)+t^2 l_{ij}(t)+\tfrac14 t^4 w_{ij}(t).
 \end{aligned}                                                      \tag{2}
$$
这是[场路两次读数](../armmass/extension.md#一条带场桥的两次读数)的逐点式。每条接到场的标签给 $t/\sqrt2$。四枚标签全接场时在 $i,j$ 各切一条 $F,F$ 路，即 $w_{ij}(t)$。标签间只连一条 $i,j$ 段时有四种选法，剩余标签接场，因一条桥在 $i,j$ 的两次标记含两个顺序，恰给 $t^2 l_{ij}(t)$。全不接场的项为 $k_{ij}(t)$。这些公式适用于有其余实场的图，因为[带场实际时间](../twoplane/observe.md#逐臂更新)只须将实场保留在剩余半径的配分中。各项乘 $R(t)$ 后为 Taylor 系数非负的偶整函数，$t$ 的幂不算入 $w,l,k$。

还可将 $z_i,\bar z_j$ 分别换成
$$
           Z_\alpha=(X+\mathrm i\,\alpha\cdot(Y,Z))/\sqrt2,\qquad
           Z_\beta=(X+\mathrm i\,\beta\cdot(Y,Z))/\sqrt2 ,
$$
$\alpha,\beta$ 为平面单位向量。记 $d=(1-\alpha\cdot\beta)/2$。每条 $i,j$ 段再乘 $d$，故 (2) 末行相应变成
$$
             m_{ij}^{(d)}(t)=d^2 k_{ij}(t)+d t^2 l_{ij}(t)
                                                  +t^4 w_{ij}(t)/4 . \tag{3}
$$

## 按位置的归一化

在每张图取
$$
             D_{ij}=R(1)m_{ij}(1)+b_i b_j .
$$
舍去 $D_{ij}=0$ 的项。由[两种非负性 (1)](../armmass/imaginary.md#两种非负性)、磁窗上界及 $b=\langle Q\bar z_F^2\rangle/2$ 的 Cauchy，
$$
                        \sum_{ij} v_i v_j D_{ij}\le C' .
$$
所引非负性论证只涉及当前空平面的正负源，按[球面锥管 (3)](../../continuity/cone-source.md#两个独立荷源及定向作用)可保留其余实场。加 $tX_F$ 以前，若 $i,j$ 不连通，则 $k_{ij}=0$；若其中有一点不连到 $F$，则同时触及两点的桥读数为零，而有 $k_{ij}>0$ 时两点同属不连到 $F$ 的分量，读数不随 $t$ 改变。相应情形可直接取 $e_{ij}=0$。以后只需考虑 $b_i b_j>0$。

对图列中任取的一对 $i,j$，可取子列使
$$
 \begin{gathered}
    b_i b_j/D_{ij}\to a,\qquad
    k_{ij}(t)/D_{ij}\to k(t),\quad
    l_{ij}(t)/D_{ij}\to l(t),\quad
    w_{ij}(t)/D_{ij}\to c ,\\
    b_i(t)/b_i\to1,\qquad b_j(t)/b_j\to1 .
 \end{gathered}                                                     \tag{4}
$$
其中 $k(t)=k_0+k_1t^2+k_2t^4,\ l(t)=l_0+l_1 t^2$，收敛在复紧集上一致，$k_2,l_1,c\ge0$。

事实上 $R(t)\to e^{t^2/2}$，由[磁根乘积](high.md#沿一条射线的表示)。先将 (3) 乘回 $R(t)$，除以 $D_{ij}$，在一处的值至多一。对 $d=0,1/2,1$，用[三根空轴的相邻比证明](../armmass/triangle.md#三圈的比较)和[有限磁阶](../tensor/flag.md#按固定标签逐次加一条腿)，取子列并除回 $R(t)$ 后为次数至多四的多项式。
解三个 $d$ 的线性方程，再除去原点已有的幂，给出 (4) 第一行。各最高次系数的符号由在实轴上的非负性即得。最后两项用同一论证，因同号两枚标签的[交错上界](../../large-charge/uniformtilt.md#有限图估计)，(2) 首式除以 $b_i$ 后在 $t=1$ 处有界。其二次系数为 $1/2$，故极限恰为 $t^2/2$。

## 两个二次因子的判别式

任意固定的 $\lambda,\mu\ge0$，有
$$
      \left\langle(1+\lambda z_i^2)(1+\mu\bar z_j^2)
                                  e^{t X_F}\right\rangle\ne0
                         \qquad(\Re t>0).
$$
确实在各标签的右半平面源上，$1+\lambda\partial^2$ 是
$(1+\mathrm i\sqrt\lambda\partial)(1-\mathrm i\sqrt\lambda\partial)$。每个一阶因子保半平面无零性，因为在开右半平面内非常数稳定多项式的一元对数导数有严格正实部。若有降次，可先对严格内点作特化，再由 Hurwitz，或逐变量取最高次项仍稳定。最后将两个标签源置零，取[平面荷逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)的极限。常数项至少一，故不会恒为零。

取任意 $\rho>0$，逐图选择
$$
           \lambda\mu D_{ij}=\rho^2,\qquad \lambda b_i=\mu b_j .
$$
按 (2)、(4) 除回 $R$ 取极限，得关于 $x=t^2$ 的多项式
$$
    1+\rho^2 k_0+
         [\rho\sqrt a+\rho^2(k_1+l_0)] x
                   +\rho^2 (k_2+l_1+c/4)x^2 .
$$
其零点都在负实轴。判别式非负，除以 $\rho^2$ 再送 $\rho\downarrow0$，得到
$$
                       0\le 4 k_2+4 l_1+c\le a .                  \tag{5}
$$

这一步按每个点对进行。把 (4) 的四元组看作按权 $v_i v_j D_{ij}$ 放置的有限测度，函数取紧开拓扑。严格地说先用乘回 $R$ 的整函数作坐标，取限后除回高斯指数。由 (4) 的逐对紧性可作共同取限，记极限测度为 $\nu$。各坐标的任一固定阶系数和在任一实点的函数值均可积分取限。不连到 $F$ 而 $k_{ij}>0$ 的位置也可按 $k$ 为常数、$a=c=l=0$ 放入。取子列令 $b\to b_*$，则 $\int a\,d\nu=b_*^2$，且 (5) 在支集上成立。

用 $\langle(\Re Q)^2\rangle_t\ge\langle\Re Q\rangle_t^2$，其中
$$
            \langle(\Re Q)^2\rangle_t
                      =\tfrac12\langle |Q|^2\rangle_t
                                      +\tfrac12\langle Q^2\rangle_t.
$$
按 (4) 首式所用的同号两腿论证，$\langle\Re Q\rangle_t\to b_* t^2/2$，误差相对于 $b_i$ 一致。先对固定 $t$ 取图列极限，再比较四次系数，即
$$
         b_*^2 \le \frac12\int(4k_2+4l_1+c)\,d\nu+
                                      \frac12\int c\,d\nu \le b_*^2 .
$$
故 $\nu$ 几乎处处有 $k_2=l_1=0,\ c=a$。此时 $k_1\ge0$。

## 再固定横向的一个实场

固定 $r\ge0$。令 $s$ 为复变量，
$$
             \left\langle\zeta_i^2\bar\zeta_j^2
                                 e^{rX_F+sY_F}\right\rangle
$$
在 $\Re s>0$ 无零或恒零，仍由固定两类平面荷标签、保留其余实场。对实数 $s$，按 (2) 的同一配对计算，除去场配分和 $D_{ij}$ 后为
$$
        \frac{k_{ij}(\sqrt{r^2+s^2})+
                     s^2 l_{ij}(\sqrt{r^2+s^2})+
                     s^4 w_{ij}(\sqrt{r^2+s^2})/4}{D_{ij}} .
$$
因为接到标签的场腿只能沿 $Y$，余图上的普通场配分只读总长度。以上均为偶函数，解析延拓不需选择平方根的支。故对 $\nu$ 几乎处处的参数，按 (4) 和上一节，以下关于 $x=s^2$ 的多项式或者恒零，或者只有非正实根，
$$
                      k_0+k_1 r^2+(k_1+l_0)x+a x^2/4 .
$$
只取非负整数 $r$ 已足够。由判别式
$(k_1+l_0)^2\ge a(k_0+k_1 r^2)$ 即得 $a k_1=0$。

回到图列，取 $e_{ij}=(k_{ij}(1)-k_{ij}(0))_+$。有 $e_{ij}\le D_{ij}$。每个聚点上 $e_{ij}/D_{ij}$ 对应的坐标恰为 $k_1$。故 (1) 的所有绝对误差及最小项在任一聚点上积分都是零，得到所述结论。
