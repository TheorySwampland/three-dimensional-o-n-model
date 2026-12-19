# 任意多个端角的弦长下界

考虑任意有限铁磁 XY 图，$B$ 为一组端点，端点的角 $\theta_j$ 固定，所有其余顶点按圆周 Haar 概率积分。端点之间允许有边，每个非负外场也可写成与某个端点相连的边。记所得配分函数为 $Z(\theta)$。在整数流展开里只对内部点要求守恒，记零端角权下的端点净荷为 $Q=(Q_j)_{j\in B}$，并令

$$
 L=\operatorname{Cov}(Q)=\left.\nabla^2_\theta \log\frac{Z(0)}{Z(\theta)}\right|_{\theta=0}.
$$

总荷为零，$L\mathbf 1=0$。下文给出任意多端的估计，包含[两端相位下界](../lee/phase/angle.md)的情形。

**定理。** 记 $z_j=e^{\mathrm i\theta_j}$。则

$$
 \boxed{\quad
 \tfrac12 z^*Lz\le \log\frac{Z(0)}{Z(\theta)}
 \le\tfrac12\inf_{k\in\mathbb Z^B}(\theta+2\pi k)^{\mathsf T}L(\theta+2\pi k).
 \quad}                                                         \tag{1}
$$

若记 $c_{ij}=-L_{ij}$，$i\ne j$，则 $c_{ij}\ge0$，左端恰为
$$
 \sum_{i<j}c_{ij}(1-\cos(\theta_i-\theta_j)).
$$
因此在任意长为 $\pi$ 的共同半圆上，两侧相差至多 $\pi^2/4$ 倍。在全圆上，下界无需选择实提升。

## 齐次稳定多项式

设 $p$ 是总次数 $d$ 的齐次实稳定多项式，系数非负，$p(\mathbf1)=1$。即各变量虚部都严格为正时 $p$ 无零点。令指数向量 $N$ 按单项式系数抽样。对任意 $|z_j|=1$ 有

$$
 |p(z)|\le\exp\!\left(-\tfrac12\,\mathbb E\left|\sum_j z_j(N_j-\mathbb E N_j)\right|^2\right).
                                                                    \tag{2}
$$

常数情形直接成立。否则写 $z=x+\mathrm i y$，$x,y$ 实。三元形式
$$
 F(t,u,v)=p(t\mathbf1+ux+vy)
$$
在 $(1,0,0)$ 方向双曲，因为固定实数 $u,v$ 时关于 $t$ 无上半平面零点，实系数给全部根为实。用 [Helton–Vinnikov 定理，Hanselka 定理 1](https://arxiv.org/pdf/1411.1661#page=1)，在该方向归一化得
$$
 F(t,u,v)=\det(tI+uA+vD)
$$
其中 $A,D$ 为 $d$ 阶实对称矩阵，只要求对当前这两个方向存在。行列式在 $(1,0,0)$ 的二阶对数导数给

$$
 \operatorname{Tr}A^2
 =-\left.\frac{d^2}{ds^2}\log p(\mathbf1+sx)\right|_{s=0}
 =\sum_j x_j^2\mathbb E N_j-\operatorname{Var}(x\cdot N).
$$

同理处理 $D,y$。令 $M=A+\mathrm iD$，由 $x_j^2+y_j^2=1$ 和总次数固定，

$$
 \operatorname{Tr}(M^*M)=\operatorname{Tr}(A^2+D^2)
 =d-\operatorname{Var}(x\cdot N)-\operatorname{Var}(y\cdot N).
$$

若 $M$ 奇异则 (2) 显然，否则
$2\log|p(z)|=\log\det(M^*M)\le\operatorname{Tr}(M^*M)-d$，得证。事实上若 $s_1,\dots,s_d$ 是 $M$ 的奇异值，(2) 在负对数上的余量正好为
$\frac12\sum_j(s_j^2-1-\log s_j^2)$。

## 应用到端点净荷

取 $w_i=e^{\mathrm i\phi_i}$，端点上 $w_i=z_i$，内点角 $\phi_i$ 待积分。将每条无向边的指数近似为

$$
 \left(1+\frac{J_{ij}}{2n}\frac{w_i}{w_j}\right)^n
 \left(1+\frac{J_{ij}}{2n}\frac{w_j}{w_i}\right)^n .
$$

清去分母后各因子均为非负系数齐次线性形式，乘积实稳定。内角积分只是在清分母后的多项式中提取各个内变量的指定次数，故得到端点变量的齐次实稳定多项式。这一步与[单点条件角的逼近](../walsh/finite/site.md#单点条件角的正分式)相同，求偏导用 Gauss–Lucas，代入零用 Hurwitz，常量选项保证没有取到恒零多项式。

把端点多项式在 $\mathbf1$ 归一。其指数向量只比近似流的端点净荷多一个固定整数向量，协方差相同；在单位圆上还原分母也不改变模。由 (2) 得到近似版的下界。近似边权及任意固定阶角导数一致收敛，配分函数在实角处严格正，因此可取极限。上界为[任意实边相位的二次上界](../walsh/finite/opposite.md#任意相位)，逐个实提升使用后取下确界。

若 $h^{(i)}_x=J_{ix}$ 是端点 $i$ 到各内点的耦合，令 $h=\sum_i h^{(i)}$，$K_h$ 是内图加齐向场后的横向核。直接在零角求混合偏导得
$$
 c_{ij}=J_{ij}+(h^{(i)})^{\mathsf T}K_h h^{(j)}\ge0.
$$
这也表明实际需要的弦长权取自所有端点对齐的图。

## 分隔面与若干子图的粘接

若 $H_1,\ldots,H_r$ 的内部点不交而各自端点均取自 $B$，在 $B$ 上按同名顶点粘接，端点边各计一次，则给定 $B$ 的配分函数为各子图相乘。令 $L$ 为各子图端点净荷协方差之和，缺坐标处补零。以 $d\mu_B$ 表示乘积 Haar 概率。若将所有 $B$ 也积分，则相对于全部对齐时的比值在以下两式之间：

$$
 \int \exp\!\left[-\tfrac12\inf_{k\in\mathbb Z^B}
 (\theta+2\pi k)^{\mathsf T}L(\theta+2\pi k)\right]d\mu_B(\theta)
 \ \le\ \frac{Z_{\rm free}}{Z(0)}
 \ \le\ \int e^{-z^*Lz/2}d\mu_B(\theta).
$$

右侧为边权 $c_{ij}$ 的端点 XY 图的配分函数除以其对齐权。该结论控制单次边缘化的归一常数。直接以两侧分别估积分再取比，会付出随端点数量增长的代价，未给出粘接后任意两点关联相对于这个端点图的单调比较。
