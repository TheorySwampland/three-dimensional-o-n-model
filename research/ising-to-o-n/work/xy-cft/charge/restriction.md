# 远处删边时整张局部流表的比较

**研究推导，待复核。** 有限铁磁 XY 图 $G$，无场，零荷，$H$ 是只删若干边的图。选一组两图共同的观测边 $D$，端点集为 $A$。假定从 $A$ 到删去的所有边有分隔面 $B$，满足[删边密度比较 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)的条件。用 $p_G(n),p_H(n)$ 表观测边上的全体有向箭头数联合律。则
$$
    \boxed{\qquad
         p_G(n)\ge e^{-\mathcal T_{H\setminus D}(A,B)}p_H(n).
           \qquad}                                                   \tag{1}
$$
$\mathcal T$ 为对齐和正交钉扎的对数配分差。特别是局部流表在大图下具有小图自由律成分，其余质量至多为 $1-e^{-\mathcal T}$。这与角边缘密度的**上**界方向相反。

## 观测边与余图

记 $Z_F$ 为自由配分，$C_F(p)=\langle z^p\rangle_F$ 为任意整数荷的归一化积分。给出 $D$ 上全部箭头数 $n$ 后，只在 $A$ 产生一组确定荷 $q(n)$，故
$$
   p_G(n)=w(n)\frac{Z_{G\setminus D}}{Z_G}
                            C_{G\setminus D}(q(n)).
$$
$w(n)$ 只用 $D$ 上的有向指数展开，换成 $H$ 不变。Ginibre 给 $C_{G\setminus D}\ge C_{H\setminus D}$。另一方面 $Z_G/Z_{G\setminus D}$ 是只读 $A$ 的正函数
$\exp(\sum_{xy\in D}J_{xy}s_x\cdot s_y)$ 在余图的期望。对 $G\setminus D,H\setminus D$ 用角边缘密度比较，得
$$
     Z_G/Z_{G\setminus D}
       \le e^{\mathcal T_{H\setminus D}(A,B)}
                              Z_H/Z_{H\setminus D}.
$$
这就给 (1)，包括小图某些荷不可能实现的情形。

## 柱曲率有界时

以下取三维最近邻自由态 $\beta_\chi$，**假定标准柱曲率一致有界**。若 $D$ 在边长 $s$ 的小盒内，$H$ 保留距其中心 $l$ 内的全部边且 $l\ge4s$，则有固定 $C,c>0$，
$$
          \|p_G-p_H\|_{\rm TV}\le C(s/l)^c .                         \tag{2}
$$
对任意固定分隔倍率，例如半径相差八倍的一对方壳，曲率有统一上界，由[六面比较](../../os/vector/twist.md#把三维环带压到一个标准柱体)及增边即可。[接线二点](../../lee/series.md#串联与分片)与一减它的比值和曲率可比，故每一相邻壳的接线二点至多为某个 $\rho<1$。在 $s$ 到 $l$ 间串联 $c'\log(l/s)$ 道壳，得两端接线二点至多为 $C(s/l)^c$。增边时允许先把小盒与远端壳各自全接线。这些比较同样适用于 $H\setminus D$。再用[两端角压强 (1)](../../lee/phase/angle.md#定理)及 (1) 即得 (2)。当倍率有界时直接放大常数。可先取大有限自由图再送 $G$ 至全格。

特别对支于上述小盒内一张时间缝的读数
$$
         Q_s(f)=\sum_x f((x-y)/s) I_{(0,x),(1,x)}
$$
取统一有界且有统一 Lipschitz 常数的紧支测试族，支撑半径有共同上界，允许任意实中心 $y$。按固定比例放大小盒不改变 (2)。[单缝对数矩](../screen/gauge.md#在一侧加接线)给两图一致的
$$
              \mathbb E Q_s(f)^4\le C\log^2(2s).
$$
实际上其对数矩母函数在参数 $\pm1/\sqrt{\log(2s)}$ 一致有界。对 $H$ 也可由实流偏移的增边比较放大到全格。于是 (2) 配合 Cauchy 给
$$
       \left|\operatorname{Var}_G Q_s(f)
               -\operatorname{Var}_H Q_s(f)\right|
                       \le C(s/l)^{c/2}\log(2s).                    \tag{3}
$$
对固定 $s$ 或随 $l$ 增长的 $s$ 均适用。这里未假设给定外流后的方差上界。
