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
结合 (5) 即得 (2) 的比值至多 $C\rho^l$。

## 等长通道与整盒平均

还可取 $m=l$。因为 $u_j\le t^{|j|}$，对三端中性表 $q=(q_x,q_y,q_z)$ 有
$$
        \sum_{\sum r_i=0}\prod_i u_{q_i-r_i}^l u_{r_i}^l
                \le C_q a^{\sum|q_i|}.
$$
事实上先取出 $a^{\sum |q_i|}$，剩余各项至多是 $t$ 的 $\sum_i(|q_i-r_i|+|r_i|-|q_i|)$ 次幂，求和有界。全零表由 $r=0$ 一项给常数下界。两点普通荷取 $r=0$，两点双荷取 $r=q/2$，一枚双荷与两枚普通反号腿取 $r$ 只运一对，分别给匹配下界。于是
$$
       G(x,y)\asymp a^2,\quad H_x\asymp H_y\asymp A\asymp a^4,
                    \qquad L\le C a^6\rho^l .
$$
各种两腿、四腿在各自普通配对尺度上都有上下界，这仍不足以控制三条指定桥的下界。事实上也有
$$
       \frac{L\,G(x,y)G(x,z)G(y,z)}
       {C(2x-y-z)C(2y-x-z)C(2z-x-y)}\longrightarrow0 .
$$

对每个 $i=x,y,z$ 在该点另接任意有限连通图 $D_i$，与主图只交一点 $i$，彼此不接。可取为用一段短链接到 $i$ 的立方格盒。具体用双中心图中侧向走 $\lfloor l/2\rfloor$ 步的画法，从三个标记点分别沿本侧向再伸两步到边长 $\lfloor l/10\rfloor$ 的格盒，盒子沿本侧向向外展开，第一接触点在盒面中央。这仍是三维最近邻格的诱导子图。

取 $x'\in D_x,y'\in D_y$，端窗 $f\ge0$ 支在 $D_z$ 上，不全为零。令
$$
  d_x=G_{D_x}(x',x),\quad e_x=C_{D_x}(2x'-2x),
       \quad e_z=C_{D_z}(2z-2f),
$$
$y$ 同样定义。固定各接点角后按整体转动积分三个附图，有
$$
 \begin{aligned}
     G(x',y')&\asymp d_xd_y a^2,& A_{x'y'}&\asymp d_xd_y e_z a^4,\\
     H_{x'}&\asymp e_xe_z a^4,& H_{y'}&\asymp e_ye_z a^4 .
 \end{aligned}
$$
在指定三角上，各附图的两枚外腿必须各自到达接点。只做附图内部的实色配对，保留接点不配对，限制这两腿都到接点。取接点为零角时得到的质量恰为 $e_i$。确实将两腿同时改成正复腿，在 $D_z$ 则都改成负复腿，同号直接相配给零，其余收缩与第一实色外腿完全相等。由此接点角恢复任意值后，每块只给一个系数 $e_i$、两枚第一实色端口及可能的接点自回段。该表述也允许外腿本来就在接点。每个接点仍须有两次离开本接点的贯通段，否则无法完成指定三角。附图配分作条件化后为与接点角无关的常数。按 (4)–(5) 同算，得到
$$
   L_{x'y'}\le C e_x e_y e_z a^6\rho^l,\qquad
      \frac{L_{x'y'} A_{x'y'}}{G(x',y')H_{x'} H_{y'}}
                                \le C\rho^l .
$$
所有常数与附图和位置一致，故即使 $f$ 是第三个整盒的均匀概率、在前两盒分别对该乘积比较的两侧求和，仍有指数反例。完整三维临界格上缺少这种单点分割，以上计算未处理该情形。
