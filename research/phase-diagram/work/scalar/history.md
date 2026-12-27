# 低于体积幂的记录保留整球范数

研究推导，待复核。三维最近邻零场自由 XY，先取 $\beta_\chi$。用原单元的[柱曲率及全尺度幂](../../../ising-to-o-n/work/xy-cft/aperture/kernel.md)、[单镜传递](../../../ising-to-o-n/work/xy-cft/screen/crossbox.md)、[强磁分箱](../../../ising-to-o-n/work/xy-cft/aperture/cube.md)和[球内外真投影](../../../ising-to-o-n/work/xy-cft/aperture/germ.md)。本页允许任意磁聚点。

记 $Q_r$ 为最大范数格盒，$B_r$ 为欧氏开球。$P_r$ 是给定 $B_r$ 外全部真角的条件期望。对支于 $Q_s$ 的全格中心化实读数 $U$，置
$$
                    D(r)=\|P_r U\|_2 .
$$
$s\ge1$ 可变。要求在全格和所有包含其支撑的有限自由子图中，按各自的零场律有 $E\exp(c|U|)\le C$，中心化常数一直取全格值。还要求平移差分满足下文 (4)。具体会用一条真键或两个相隔正比例的非负光滑磁窗的实点积，窗取各自在尺度 $s$ 的磁单位。后者由铁磁比较和[逐色 Wick 界](../../../ising-to-o-n/work/os/cluster.md)满足要求，差分平移到光滑系数即可。

取 $0<\rho<3$，沿 $R/s\to\infty$ 的一列，假设
$$
 \boxed{\qquad
    \max\left\{s^\rho,\ \sup_{s\le r\le R} r^\rho D(r)\right\}
                          \le C_* R^\rho D(R) .
 \qquad}                                                          \tag{1}
$$
只在二进半径检验也够，因为 $D$ 不增。记 $V=U/D(R)$。对每个固定 $a>0$，在任一磁场收敛耦合上，$P_{aR}V$ **强二阶预紧**。可对所有正有理半径共同取极限 $v_a$，有
$$
 \begin{gathered}
   v_a\in L^2(\mathcal J_{\partial B_a}),\qquad
   E[v_a\mid\mathcal M(B_b^{\rm ext})]=v_b\quad (a<b),\\
       E v_a=0,\qquad \|v_1\|_2=1,\qquad
                 \|v_a\|_2\le C_* a^{-\rho}\quad(0<a\le1).
 \end{gathered}                                                     \tag{2}
$$
$\mathcal M$ 是极限磁记录，$\mathcal J$ 是共同面芽。若 $U$ 内部正交不变，$v_a$ 也如此。

## 先恢复高阶可积性

写 $H=R^\rho D(R)$。对 $Cs\le n\le R$，任意固定 $p\ge1$，在全格有
$$
         \left\|E[U\mid\partial Q_n]\right\|_p\le C_p H n^{-\rho}.
                                                                    \tag{3}
$$
下面给出使用[全阶位移](../../../ising-to-o-n/work/xy-cft/channel/spacing.md)与[后验矩](../../../ising-to-o-n/work/xy-cft/channel/power.md)时需要修改的细节。起点用整面反射范数
$$
      t_h(U)=\|E[U\mid\{x_1\ge h\}]\|_2\le D(h)
                                    \qquad(h\ge2s).
$$
这是[全格整面分隔](../../../ising-to-o-n/work/ising-ii/plane.md)及嵌套投影。取任意固定差分阶 $k$，由[位置差分式 (5)](../../../ising-to-o-n/work/xy-cft/channel/spacing.md#位置差分与反射范数)，$h\ge C_k s$ 时
$$
            t_h(\nabla^\nu U)\le C_k h^{-k}D(\lfloor h/2\rfloor)
                             \le C_k H h^{-k-\rho}.
$$
记 $m_l$ 为在 $Q_{4l}$ 自由图中给定 $\partial Q_l$ 的预测一阶范数。对 $U$ 用[单镜式 (11)](../../../ising-to-o-n/work/xy-cft/screen/crossbox.md#任意幂的传递)取 $b>\rho$，起始 $m_s(U)\le C$，得 $m_l(U)\le C H l^{-\rho}$。对差分若从 $s$ 直接用该式，会在起始项多出 $s^k$。这就用到假设的平移差分界
$$
             \|\nabla^\nu U\|_p\le C_{\nu,p}s^{-k}
                                                                    \tag{4}
$$
在前述各图含有差分支撑时成立。对 (4) 的读数从 $C_k s$ 起，取 $b>k+\rho$，即得
$$
          m_l(\nabla^\nu U)\le C_k H l^{-k-\rho}\qquad(l\ge C_k' s).
                                                                    \tag{5}
$$
由[切四倍盒](../../../ising-to-o-n/work/xy-cft/channel/spacing.md#只按二幂求和一次)，可在以位置为心的较小盒先预测，再取得全格或大自由盒内给定远壁的相同一阶界。
令 $M_x^{(n)}$ 为给定同一座 $2n$ 盒壁后，在 $x$ 处预测平移读数。把[位置平均式 (2)–(3)](../../../ising-to-o-n/work/xy-cft/channel/power.md#先控制给定同一张壁后整组位置的和)中的归一改为
$$
             A_n=\frac{n^\rho}{H|Q_n|}\sum_{x\in Q_n}|M_x^{(n)}|.
$$
全格和当地 $128n$ 自由图上有 $E A_n\le C$。当 $n\ge16Ks$ 时，用 $m=\lfloor n/K\rfloor$ 的小盒覆盖，条件 Jensen 给
$$
            A_n\le E\left[C K^{\rho-3}\sum_i A_{m,i}
                                      \mid \partial Q_{2n}\right].
$$
小盒各从自己的 $2m$ 壁预测。固定分色后的同色联合律由相应 $128m$ 自由律乘积乘 $C^{K^3}$ 支配。因 $\rho<3$，可固定 $K$ 使两倍的系数再乘颜色数仍不超过一。取 $4s\le n<16Ks$ 时，$n^\rho/H$ 有界，原读数的统一小指数矩和 Jensen 给起始指数矩。原证明在这一段用的是有界性，此处只需小指数矩。由同一[固定高度截断](../../../ising-to-o-n/work/xy-cft/channel/self.md#有限分块的指数提升)得 $\sup_{4s\le n\le R} E\exp(c' A_n)\le C'$。不需要其更强的超指数尾。

由此按[点值分档式 (4)–(6)](../../../ising-to-o-n/work/xy-cft/channel/power.md#同时使用低阶大矩和高阶小矩)使用尺度 $l\le c_b n$ 的平移卷积。各卷积的 $2p$ 阶范数至多 $C H l^{-\rho}$，其中 $l=O(s)$ 时用原读数的 $2p$ 阶矩即可。相邻两档之差按 (5) 取阶数 $b>(2p-2)\rho$，一阶范数至多 $C_b H n^{-\rho}(l/n)^b$。插值到 $p$ 得严格正幂 $(l/n)^{(b-(2p-2)\rho)/(2p-1)}$，故可求和。这证明 (3)。所有步骤只需 $n\le R$。

## 范数的保留

固定 $a$。在原点先取足够小的固定比例立方壳，整个壳包含于某个与 $B_{aR}$ 外部有正比例间隙的立方盒中。由 (3) 此壳上的 $V$ 预测有一致四阶矩。给定外部可先用壳预测替代 $V$。将它在大常数处截断，二阶误差任意小。对截断量先投到一张中间立方盒外部，由[外侧分箱 (2)](../../../ising-to-o-n/work/xy-cft/aperture/cube.md#结论)所获真角预测沿子列强二阶收敛到磁变量。再投到球外，按[球外投影 (2)](../../../ising-to-o-n/work/xy-cft/aperture/germ.md#条件绝对连续性)及压缩性保留强收敛。解除截断即得预紧及 (2) 的范数、相容性。

为看出内侧可测性，对每个固定略小的半径先取其球外极限，继而投到 $B_a$ 外。原格较小球的预测可由其格厚边界层读出，故也可在任何严格较大的球内读取，强收敛及内侧投影给出其极限是球内变量。由[共同面芽 (1)](../../../ising-to-o-n/work/xy-cft/aperture/germ.md)得 $v_a$ 是面芽变量。固定内部群变换的不变性由同一强投影或与磁柱配对得到。
