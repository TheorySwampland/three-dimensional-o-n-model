# 镜像角差的两尺度读数与严格超一次相对增长

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。记全格复二点为 $G$，$g_n=G(ne_1)$，
$$
     X_R=\sum_{Q_R}G,\qquad a_R=X_R/R^3,\qquad A_R=X_R/R .
$$
以 $x_1=0$ 为格点镜面，写 $\bar x$ 为镜像，$z_x=e^{\mathrm i\theta_x}$，$S_x=\sin(\theta_x-\theta_{\bar x})$。对二进 $R,s$ 和整数 $L\ge1$ 定义
$$
 x=R e_1,\qquad
 \Gamma_L(R,s)=
     \frac{\sum_{v\in[-LR,LR]^2\cap\mathbb Z^2}
                    \langle S_x S_{(s,v)}\rangle}
           {g_{2R}\,A_s} .
                                                                    \tag{1}
$$
只在 $1\le s\le R/4$ 读取。没有假定磁场定标极限唯一，也无需角流两点极限。

## 判据

以下给出失去严格相对增长时必须出现的现象。若不存在 $C<\infty,\eta>0$ 使
$$
          X_s/X_R\le C(s/R)^{1+\eta}\qquad (1\le s\le R),           \tag{2}
$$
则有二进 $s_n\to\infty,\ R_n/s_n\to\infty$，满足
$$
 \boxed{\qquad
   g_{2R_n}\gtrsim a_{R_n},\qquad
   A_{s_n}\gtrsim A_{R_n},\qquad
   \sup_{s_n\le j\le2s_n}\Gamma_L(R_n,j)\longrightarrow0
                  \quad\text{对每个固定 } L .
       \qquad}                                                      \tag{3}
$$
这里对整数 $j$ 用同一定义，不限于二进数。可额外要求 $g_{2s_n}\gtrsim a_{s_n}$。亦即只需排除 (3)，便可得到 (2) 以及[每个半径都是二荷近纪录](../pole/history.md)。本页没有证明排除 (3) 的格点下界。

## 两个上界

取 $y=(s,v)$。按[同一迹表示 (13)](../../sector/residue/fold-moment.md#镜面角差的正表示)和[定向数 (2)](../../switch/identity.md#四个外腿)，
$$
 \begin{aligned}
   0\le 2\langle S_x S_y\rangle
     &=C(x+\bar y-\bar x-y)-C(x+y-\bar x-\bar y)\\
     &\le C(x+\bar x-y-\bar y) \lesssim a_R^2 .
 \end{aligned}                                                     \tag{4}
$$
$C$ 是归一角荷读数。在同一份无向边表上，两项之差是两种配对权之差，绝对值不超过它们的和，即第三项。末步用复 Wick，$s\le R/2$ 时每对正负标签都相距至少 $R/2$。于是 $g_{2R}\gtrsim a_R$ 时
$$
                     \Gamma_L(R,s)\lesssim_L A_R/A_s.               \tag{5}
$$

另一个上界只在伸缩不变概率上使用。设 $\mu$ 是一份有非零分离二点的磁场聚点律，复场记为 $Z$，在分离点按标度极限读 (4)，记角差乘积的相应读数为
$$
       J_\mu(t,v)=\langle
        \Im(Z(e_1)\bar Z(-e_1))
        \Im(Z(t,v)\bar Z(-t,v))\rangle_\mu .
$$
任意固定 $L$，对于[盒换元](../../non-gaussianity/selection/return.md)下任意不变概率的几乎每份这种律，
$$
               \lim_{t\downarrow0}
                     \int_{[-L,L]^2} J_\mu(t,v)\,dv=0 .             \tag{6}
$$
事实上对非高斯律，由[不变概率的同号点裂](orbit.md)，(4) 中的第三项趋于零。两枚负腿合并为零反射态时，可用与这两腿的团分离的反射面作 Cauchy。对 $v\ne0$，取垂直于 $(0,v)$ 的平面即可。高斯律则直接在差的两项用 Wick，内部直配完全抵消，剩下两项的差趋零。由分离二点局部有界及 (4)，在 $0<t\le1/2$ 有共同上界，故得 (6)。这里可以有非伸缩协变的样本。

## 右方近极小值

令 $R$ 只取满足
$$
                    A_R\le\tfrac43\inf_{l\ge R} A_l               \tag{7}
$$
的二进半径，右侧也取二进。任意二进 $u$ 后可以选到这样的 $R\ge u$ 且 $A_R\le4 A_u/3$，由[所有半径的下界](../growth.md)还可取真正极小值。对 (7) 有 $X_{2R}\ge3X_R/2$，从而 $g_R\gtrsim a_R$，再用 $g(R/2)\lesssim a_R$ 及轴向对数凸性得 $g_{2R}\gtrsim a_R$，见[自由二点比较](../../infrared/scale.md)。

若 $\sup_{s\le R}A_s/A_R=\infty$，其中上确界同时遍历两个半径，就可令 $R$ 具有 (7)，$s$ 取至 $R$ 的历史最大点，仍有 $A_s/A_R\to\infty$。于是 $X_{s/2}\le X_s/2$，同样有 $g_{2s}\gtrsim a_s$。由 $A_R\to\infty$ 及 $A_s/A_R\le R/s$，可知 $s,R/s$ 都趋于无穷。用 $A_j\ge A_s/2$ 于 $s\le j\le2s$ 和 (5) 即得 (3)。

## 长区间上的有界振幅比

剩下的情况有 $A_s/A_R\le C_0$ 对全部二进 $s\le R$ 成立。此时 $g_{2R}\gtrsim a_R$ 于每个充分大二进 $R$。确实取固定大整数 $m$ 使 $C_0 2^{-m}\le1/2$，先在 $R/2^m$ 外取壳再用轴向对数凸性。若有一个固定整数 $k$ 使 $A_{2^k r}/A_r\ge2$ 对每个二进 $r$ 成立，迭代并补余数即得 (2)，由单调及固定倍率比较补到整数。故反设下存在长度趋于无穷的二进指标区间 $[i_n,j_n]$，其上所有 $A$ 之比在 $[(2C_0^2)^{-1},2C_0^2]$ 内。事实上只须取端点比小于二的区间。可在两侧各删去四分之一长度，仍记同样指标。

在这些区间均匀取根，按[全矩和磁场律的取根](../../non-gaussianity/selection/return.md)取一份平移不变经验极限。这里是长区间平均，固定移位时仍只有有界个边界项；不要求区间从一格起始。每份样本有分离二点且无接触，由 $X_l/X_R\le C_0 l/R$ 及 $g_{2R}\gtrsim a_R$。取支撑中满足 (6) 的一份样本 $\mu$，由区间内部的实际格点指标实现。每个固定 $k\ge3$，在此实现列上令 $s=2^{-k}R$。由[分离点收敛](../../ward/flux/chart.md)及 Riemann 和，
$$
 \limsup \sup_{s\le j\le 2s}\Gamma_L(R,j)
      \le C \sup_{2^{-k}\le t\le2^{1-k}}
                               \int_{[-L,L]^2} J_\mu(t,v)\,dv .    \tag{8}
$$
分离构形在每个固定 $k,L$ 下有统一正间隙，故分离核及积分对 $t$ 一致收敛。常数 $C$ 不依赖 $k,L$，因为分母只用 $g_{2R}/a_R$ 正下界和区间内 $A$ 的固定比。由 (6) 送 $k\to\infty$，再对有限个 $L$ 及足够大的根作对角选取，得 (3)。第一种情形中 $A_s/A_R$ 可以无界，第二种情形只用有界比。

## 一条真实触面迹

先在充分大的反射对称自由盒，按含 $x$ 的触面迹份额 $L_p(x)$ 加权真空并选迹 $p$，总质量是 $G_{\rm box}(x,\bar x)$。记这份概率为 $\Pr_{*,x}$。由[触面标记 (13)](../../sector/residue/fold-moment.md#镜面角差的正表示)，同一点 $y$ 的所有内闭迹项均非负，故
$$
 \limsup_{\rm box}
     \mathbb E_{*,x}
       \sum_{s\le y_1\le 2s,\ |y'|_\infty\le LR} L_p(y)
   \ \le\ \sum_{j=s}^{2s} A_j\Gamma_L(R,j).
$$
沿 (3) 右端为 $o_L(X_s)$，由 $X_{2s}\lesssim X_s$。若能在固定倍横截面内给出这一条带的 $cX_s$ 平均份额下界，也会排除 (3)。几何穿越只保证路径经过各层，尚不能换成所需的加权驻留量。
