# 触面边数的上尾与镜像增边

取三维零场最近邻铁磁 XY，在关于顶点面 $t=0$ 反射对称的有限自由盒中工作。记反射为 $\vartheta$，$G$ 为当前盒的自旋点积二点矩阵，$g$ 为全格自由态的点积二点。按[边副本标记](fourth.md#边副本的二次计数)，$M_e$ 是折叠后底边 $e$ 中落在 $\alpha$ 触面迹上的带号副本数，$M(D)=\sum_{e\in D}M_e$。本页只在正时间半格的内边上计数。

## 结论

若非空边集 $D$ 位于边长 $C_0 R$ 的立方块内，块与反射面的距离允许任意，则

$$
 \boxed{\quad
 \mathbb E\exp\bigg(
  c\frac{M(D)-\mathbb E M(D)}{\sqrt{|D| B_R}}
               \bigg)\le C,\qquad
 B_R=\sum_{|x|_\infty\le R}g(x)^2 .
 \quad}                                                                  \tag{1}
$$

此处 $R\ge1$，$c>0$ 和 $C<\infty$ 只依赖 $\beta,C_0$。特别地，$\|(M(D)-\mathbb E M(D))_+\|_p\le C' p\sqrt{|D| B_R}$ 对 $p\ge1$ 成立。这里对上尾取指数，不要求同一估计控制下尾。

## 颜色与折叠边

对有限内边集上的 $t_e\ge0$，有
$$
 \mathbb E\prod_e (1+t_e)^{M_e}
 \le \left\langle
   \exp\left(\beta\sum_{e=xy} t_e
   [s_x\cdot s_{\vartheta y}+s_y\cdot s_{\vartheta x}]\right)
                           \right\rangle .                                 \tag{2}
$$

令两侧角分别为 $\psi_x+\varphi_x,\psi_x-\varphi_x$，面上取 $\varphi=0$。置 $X_x=\cos\varphi_x,Y_x=\sin\varphi_x$。右侧插入使成对内边的指数从
$2\beta\cos(\psi_x-\psi_y)(X_x X_y+Y_x Y_y)$ 变成
$$
 2\beta\cos(\psi_x-\psi_y)
       [(1+t_e)X_x X_y+(1-t_e)Y_x Y_y].
$$
按[触面迹的实坐标配对](../sector/residue/fold-moment.md)展开。为核对，固定折叠重数后 $\psi$ 给平衡的 $\eta$ 定向计数乘 $2^{-\#\text{副本}}$。$\varphi$ 的每个内点度数 $2k$，每个无向配对要求相接两半边同色，权 $1/(2^k k!)$，由单位圆坐标偶矩给出。面端只能取 $X$ 色，所以每条触面迹全为 $X$ 色；其余闭圈有两种颜色。未加权时所得无向配对律与 $\alpha$ 条件均匀方向后的配对律一致。确实，方向表示中每条触面迹有两个方向，每圈也有两个方向，每个副本有 $1/2$ 因子；副本总数减所有内点的 $k$ 之和恰为触面迹数。面内边可单独处理，不影响内边读数。

因此右端是对原配对律取期望，每条触面迹乘沿迹的 $\prod(1+t_e)$，每条闭圈 $\lambda$ 乘
$$
 \frac12\left[\prod_{e\in\lambda}(1+t_e)
                   +\prod_{e\in\lambda}(1-t_e)\right]\ge1 .
$$
这里乘积按副本，最后一步因展开只留偶数个标记的非负项，故也容许 $t_e>1$。各有限图级数绝对收敛。常数项与一次项均给等号，特别 $\mathbb E M_e=2\beta G(x,\vartheta y)$。

## 精确减去一次项

取 $t_e=t=e^s-1$ 于 $D$，其余为零。以 $z_x=e^{i\theta_x}$，把右侧指数写成 $t z^* A z$，矩阵 $A$ 实对称且逐项非负，每对点积沿两个方向各用系数 $\beta/2$。只在相关端点及其镜像上取有限矩阵 $G,A$。由[复 Wick 上界](../loop/overlap.md)，对指数逐项展开可用协方差 $G$ 的圆对称复高斯向量替代 $z$ 取得上界。令 $B=G^{1/2} A G^{1/2}$，在 $t\|B\|<1$ 时，
$$
 \log\mathbb E e^{s M(D)}\le -\log\det(I-tB),\qquad
 \operatorname{Tr}B=\mathbb E M(D).
$$
$A$ 的行和有固定上界。对 $G$ 的两端都在同一块的一项，平方行和至多 $C B_R$，由自由增边和[坐标压缩](scale.md#自由态与两个方向的反射)。分属两镜像块时，可把点与镜像点的时间距缩到同侧两点的时间距，仍有同一上界。于是
$$
 \|B\|_{\rm HS}^2\le\|A\|^2\|G\|_{\rm HS}^2\le C |D| B_R .
$$
第一式也可在 $G$ 的特征基上用 $2\lambda_i\lambda_j\le\lambda_i^2+\lambda_j^2$。故 $0\le s\le c/\sqrt{|D|B_R}$、$c$ 足够小时，
$$
 \log\mathbb E e^{s(M(D)-\mathbb E M(D))}
 \le(t-s)\mathbb E M(D)+C t^2\|B\|_{\rm HS}^2
 \le C' s^2 |D| B_R.
$$
这里 $\mathbb E M(D)\le2\beta|D|$，$B_R\ge1$。这就证明了 (1)。
