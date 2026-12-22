# 两个固定整层的中部比较和跨端路径数

三维单位圆铁磁，固定 $\beta>0$。偶周期正方截面面积 $A=L^2$，时间层从 $-r$ 到 $r$，两端整层自旋固定为同一方向 $e$。设 $r/A\to T>0$，还允许在第零层加 $H e\cdot M$，$M$ 是该层自旋平均，$H\ge0$ 可任意大。去掉固定端点，得到两张有场层 $S,V$，层号依次为 $-r+1,r-1$，各点场为 $\beta e$。记
$$
     L_-=\beta\mathbf1_S,\qquad L_+=\beta\mathbf1_V,\qquad
     L_0=(H/A)\mathbf1_{\Lambda_0},\qquad h=L_-+L_++L_0 .
$$
$\Lambda_0$ 为第零层。$Y$ 为与 $e$ 正交的单位分量，$K_{ij}=\mathbb E_h Y_iY_j$。以下为研究推导，待复核。

## 一　中部相对于真空的密度

在[平稳转移](gap.md) $P$ 下记 $p_l(x,y)$ 为 $P^l$ 相对于平稳概率 $\pi$ 的密度。以 $\mathbf e$ 表示全为 $e$ 的一层。有
$$
        0<p_l(\mathbf e,x)\le p_l(\mathbf e,\mathbf e)
                            \le \exp(C_\beta A/l),\qquad l\ge2 .       \tag{1}
$$
第一个上界是[任意角边界比较 (2)](../../continuity/order.md#正边界的极端性与四单位电荷)。具体地，在无限时间的真空柱上固定一层为 $x$，在距离 $l$ 的另一层加同向场 $a e$，其配分比按 Fourier 展开在 $x=\mathbf e$ 时最大。比较先用于两侧很长的有限柱，再由正转移取极限。除以未固定时加同场的配分比，送 $a\to\infty$ 即得。这里固定的一个参数必须为全对齐层。第二个上界用[对齐边界的精确归一化 (4)](../../lee/spectrum.md#对齐边界的精确归一化)，其中两硬端角曲率至多 $\beta A/l$，因在 $l$ 层间线性变角即可。该归一化的证明只用有限连通截面及重复的横边权，对周期截面相同。

只在真空柱第零层以 $e^{H e\cdot M}$ 重权并归一，记所得概率为 $\mathbb P_H$，第零层边缘为 $\pi_H$。实际硬端柱在 $[-l,l]$ 上相对于 $\mathbb P_H$ 的密度为
$$
         \frac{p_{r-l}(\mathbf e,s_{-l})\,p_{r-l}(\mathbf e,s_l)}
                       {\pi_H[p_r(\mathbf e,\cdot)^2]} .
$$
分母至少为一。确实，真空下 $\pi p_r(\mathbf e,\cdot)=1$，且 $\pi_H p_r(\mathbf e,\cdot)\ge1$，后者由两层同向正场的 Ginibre 正关联，再把距离 $r$ 的场送至无穷得到。也可直接使用[同向压强比较](../../os/vector/angle.md#两组正源的混合压强)。因此
$$
    \boxed{\quad \mathbb P_h|_{[-l,l]}\le C_{\beta,T}\,
                    \mathbb P_H|_{[-l,l]}\qquad(0\le l\le r/2).\quad} \tag{2}
$$
这里 $s_j$ 在转移核中表示整个第 $j$ 层。常数不依赖 $H$。

## 二　端点总数虽大，送往其它组的路径数有界

按球面的实坐标配对展开作概率，各条场到场的路径按两个端点所在组分类。记 $B_+$ 为一端在 $V$ 而另一端在其它两组的路径总数，$B_-$ 同理。对任一固定 $a>0$ 有
$$
 \boxed{\qquad
    \mathbb E (\cosh a)^{B_\pm}\le
          \exp\!\left[\beta A(r-1)
                            \big(\cosh(a/(r-1))-1\big)\right] .
    \qquad}                                                         \tag{3}
$$
取沿 $e$ 的场，将 $V$ 上的场单独旋转纯虚角 $\mathrm i a$。原来每条开路径给出的两端单位方向点积是一，变化后恰为所列左端的因子。也可在未展开的角积分中，把这个虚移从零层到 $V$ 作线性插值，另一侧不动。各角的被积函数整且周期，移线后各场项复原，只有这 $r-1$ 道竖边的余弦实部乘了 $\cosh(a/(r-1))$。逐边取模得 (3)。另一端相同。

特别有
$$
       \mathbb E B_\pm=L_\pm^{\mathsf T}K(h-L_\pm)\le C_{\beta,T}.
                                                                         \tag{4}
$$
等式可对指定两枚场腿拆下一条标记路，使用空轴的精确读数。下面还要用 (3) 的二阶矩结论。

## 三　给定象限角以后

为估计[角度输运](pin.md)的局部化误差，令
$$
        e=(\cos\theta,\sin\theta),\qquad
        \pi/6\le\theta\le\pi/3,\qquad
        \ell=h\cos\theta,\quad d=h\sin\theta .
$$
这里 $\pi/6,\pi/3$ 中的 $\pi$ 表示圆周率。给定象限角表 $\alpha$，两套符号的[标记路核](../../continuity/scalar-variance/transport.md)分别记为 $K^1,K^2$。以 $\mu_\theta$ 表示角表边缘。则
$$
     \mu_\theta\big[(L_+^{\mathsf T}K^j L_-)^2\big]
                                    \le C_{\beta,T},\qquad j=1,2.    \tag{5}
$$

事实上先按实坐标展开两套符号系统，在各点各色内独立均匀配对。同一张条件图中，第二色从 $V$ 到 $S$ 的路径数的条件均值恰为
$\sin^2\theta\,L_+^{\mathsf T}K^2 L_-$。可按[单符号的标记路](../center/ghost.md)指定两枚场腿，拆下连接路径得到此式。这里 $K^2$ 的上标是颜色。再积掉象限角，若某点两色半度为 $p,q$，原来的两套均匀配对分母 $(2p-1)!!(2q-1)!!$ 被该点的半径矩消去，留下 $2^{p+q}(p+q)!$ 的球面分母。故忘色后恰是 (3) 的图，闭圈求和给二，开路径求和给一。第二色所数不超过 $B_+$，由条件 Jensen 及 (3) 得 (5)。第一色相同。
