# 三条指定桥的奇圈损失

**研究推导，待复核。** 有限零场铁磁 XY，令 $C(P)=\langle z^P\rangle$，普通复桥 $\mu_{uv}$ 总质量 $G(u,v)=C(u-v)$，$T_x$ 是[实际时间](../../os/vector/suffix.md)。给定非负端窗 $f$，在下式中 $-2f$ 表示插入 $\bar Z_f^2$，$Z_f=\sum_i f_i z_i$。取两点 $x\ne y$，记
$$
   H_x=C(2x-2f),\quad H_y=C(2y-2f),\quad
   A=C(x+y-2f),\quad L=\int T_x T_y\,d\mu_{ff}.
$$
将两枚时间切开给[指定三段](../drift/triangle.md#两处时间切口)。若将来自 $x,y$ 的两条到 $f$ 的同图桥先读完，余平方振幅为 $q$，则
$$
            L=\int G^q(x,y)\,dQ_{x+y-2f},\qquad
                  Q_{x+y-2f}(1)=A.                                 \tag{1}
$$
这里 $Q$ 计两种末端分派，余核包括端点振幅。

对任意固定边强 $J>0$，存在三维最近邻格的连通有限诱导子图列，取 $f=\delta_z$，三个指定点 $x,y,z$ 可由图对称任意置换，且
$$
     \boxed{\qquad
       \frac{L A}{G(x,y)\, H_x H_y}\longrightarrow0 .
     \qquad}                                                       \tag{2}
$$
所以不能在任意图上以统一正因子将 (1) 中的条件期望下界为 $G(x,y)H_xH_y/A^2$。例子是[二荷三角乘积的双中心图](../../switch/triangle.md)。这里估计的是同一份真实图上的三条指定桥，证明还需要保留链内的实际接线。

## 链内的贯通段数

取长 $l$ 的自由链，除以 $I_0(J)^l$，固定两个末端自旋，夹角为 $\theta$。在所有内部点作实色配对，保留末端不配对，内部闭圈给二，回到同端的段给一，每条穿到另一端的段给 $\cos\theta$。由此
$$
 \sum_{n\ge0} w_{l,n}\cos^n\theta
      =\sum_{j\in\mathbb Z} u_{|j|}^l e^{\mathrm ij\theta},
 \qquad w_{l,n}\ge0,\qquad u_j=I_j(J)/I_0(J).
$$
左侧 $n$ 记录的是真实贯通段数，右侧为逐边 Fourier 积分。对 $k=0,1,2$，
$$
                   \sum_{n\ge k} w_{l,n}\le C_J u_k^l .             \tag{3}
$$
确实 $\cos^n\theta$ 的 Fourier 系数是 $n$ 步公平均匀号之和的概率质量。$n\ge k$ 时，前 $k$ 步全正，其余和非负的概率至少 $2^{-k-1}$。所以右侧所有 $j\ge k$ 的系数和上控左侧所求尾。最后 $u_j\le u_k$ 对 $j\ge k$，$\sum_{j\ge k}u_j<\infty$，即得 (3)。这里也可用所引双中心图的[单边对数凹性](../../switch/triangle.md#fourier-计数)。

## 两条通道

每个终端 $x,y,z$ 各以长 $l$ 的链接到 $o$，又以长 $m>l$ 的链接到 $v$，六条链内部互不相交。此图的格点实现见[双中心图的图和耦合](../../switch/triangle.md#图和耦合)。取
$$
       t=u_1,\quad \rho=u_2/t^2,\quad a=t^l,\quad
       \lambda=t^{m-l},\qquad 0<\rho<1,\quad 0<t<1 .
$$
普通桥两次切口后，来自每个终端的两枚指定腿必须各到一个其它终端，每对终端间恰有一条指定路。其质量 $L$ 至多为固定倍数的实色六腿
$\langle X_x^2 X_y^2 X_z^2\rangle$
中保留这种配对的贡献。因为实色路径上所有指定段的收缩为一，复桥切开后的各段只多固定的颜色因子，标号与行进方向亦只有固定种选择。

先只做六条链内部的配对。各终端 $i$ 发向两中心的贯通段数记为 $n_i,n'_i$。保留指定三角必须有
$$
           n_i+n'_i\ge2,\qquad n_i+n'_i\ \text{偶},\qquad
                        \sum_i n_i\ \text{偶}.                     \tag{4}
$$
第一条来自两枚外腿最终都要离开该点。回到本端的链段可以被其中一条路使用，但不提供离开本点的端口。第二、三条来自终端及 $o$ 的配对奇偶。因此恰有零个或两个终端的 $(n_i,n'_i)$ 都是奇数。

固定满足 (4) 的六个数后，放开剩余五点上的指定配对限制只增不减，因为实色配对权非负。剩余完整收缩是这五点上各个 $\cos^n$ 及终端 $X_i^2$ 之积的积分，模至多一。配分分母在除去六条链的 $I_0$ 因子后至少为一，取全零 Fourier 流即可。故用 (3)，偶偶终端每处至多付
$C(u_2^l+u_2^m)\le C a^2\rho^l$，
奇奇终端每处至多付 $C u_1^l u_1^m=C a^2\lambda$。于是
$$
                    L\le C a^6(\rho^{3l}+\rho^l\lambda^2).          \tag{5}
$$
这里正是奇数个终端带来的额外同向双段费用。

## 比值

取 $m=l+\lceil l\log\rho/(2\log t)\rceil$，则 $\lambda^2\asymp\rho^l$。由[双中心图的 Fourier 计数](../../switch/triangle.md#fourier-计数)，
$$
     G(x,y)\asymp a^2,\qquad
     H_x=H_y\asymp a^4(\rho^{2l}+\lambda^2),\qquad
     A\asymp a^4(\rho^l+\lambda^2).
$$
结合 (5) 即得 (2) 的比值至多 $C\rho^l$。这里没有对完整临界立方格、平滑端窗或壳平均的下界作否定。
