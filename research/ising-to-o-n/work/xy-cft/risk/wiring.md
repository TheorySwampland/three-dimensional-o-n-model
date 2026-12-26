# 单轴真记录对远端接线的双向密度

**格点推导，待复核。** 有限自由零场铁磁 XY 图 $G$，不交非空点集 $A,B$。将 $B$ 中所有自旋接成一个自由方向，所得图记作 $W$。下文也允许仅在 $B$ 上外挂任意有限自由零场铁磁 XY 图，所得图记作 $G'$，可含 $B$ 内新增边，新增边在旧图上的端点都须在 $B$ 中。令
$$
       T=T_G(A,B)
$$
为两组各自钉成统一角后的相对角曲率。置 $\Psi(T)=\min(T^2,T)$。在 $A$ 上只读完整第一坐标 $X_A$，可正可负，以 $p,p',p^{\rm w}$ 记三份边缘密度，底为单点弧正弦律的乘积。存在绝对常数 $C$ 使
$$
 \boxed{\qquad
         \left|\log\frac{p'(x)}{p(x)}\right|\le C\Psi(T),
          \qquad
         \left|\log\frac{p^{\rm w}(x)}{p(x)}\right|\le C\Psi(T).
       \qquad}                                                      \tag{1}
$$
允许任意 $x\in[-1,1]^A$，端点用连续版本。将 $p,p',p^{\rm w}$ 改为在 $A$ 上读**全部真角**的密度，(1) 在实际这组真角被某一共同闭半圆容纳时仍成立。上侧 $p',p^{\rm w}\le e^{C\Psi(T)}p$ 无须半圆限制。这个结论将[单轴记录的能量界](../../ising-ii/prism/hyperplane.md#从固定轴回到任意零场外图)换为曲率，尤其在三维原格的标准柱曲率有界时不付任何格点数因子。

## 垂直向的一对钉扎

以下只用原图 $G$。写 $\xi$ 为第一坐标表 $x$，或为位于共同闭半圆的真角表。真角表情形先旋转到 $Y$ 投影非负。置
$$
    h_\xi(\varphi)
       =\frac{p^G_{\theta_B\mid \xi}(\varphi,\ldots,\varphi)}
                  {p^G_{\theta_B}(0,\ldots,0)} .
$$
以 $h_0$ 记在 $A$ 上全钉零角的同一函数。对所有这两类 $\xi$ 都有
$$
 \boxed{\qquad
  \frac{h_\xi(\pi/2)+h_\xi(-\pi/2)}2\ge h_0(\pi/2)=:c,\qquad
  |\widehat h_\xi(n)|\le \widehat h_0(n)\quad(n\in\mathbb Z).
       \qquad}                                                      \tag{2}
$$
第一式先将 $B$ 上钉扎改成 $\cosh(u\sum_{j\in B}Y_j)$。实际与全零时的条件均值由[单轴记录的横向下界](axis.md#横向下界)或[闭半圆外角的投影比较](half.md#一个投影的全部磁矩)逐项比较。再除以各点钉扎的单点配分乘积，送 $u\to\infty$，就得到两个相反方向的共同平均。对单轴数据，这也可直接用[正交钉扎](../../ising-ii/prism/hyperplane.md#固定第一坐标)。第二式将 $B$ 上条件角密度作多重 Fourier 展开，按总荷分组，逐项用[任意角度与全对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，单轴数据可先补全真角。有限图角密度光滑，求和及任意固定次求导绝对收敛。第二式对任意 $\xi$ 真角无条件成立。

令 $F(\cos\varphi)$ 是两组全钉的配分，故 $h_0(\varphi)=c F(\cos\varphi)/F(0)$。由[正交钉扎负比较](../../ising-ii/annulus/twist.md#正交钉扎的负比较)及[自由角的接线](../stress/hole.md#自由角的接线)，
$$
       c\le1,\qquad 1\le\widehat h_0(0)
            \le c\,\exp\{\min(T^2,2T\log 2)\}.
                                                                    \tag{3}
$$
这里中间的下界也可直接由 $A,B$ 上分别增加星形铁磁键的 Ginibre 正关联再送强度到无穷得到。特别 $c\ge\exp\{-\min(T^2,2T\log 2)\}$。

## 不为一次谐波付费

按[相对角零点乘积](../../lee/phase/angle.md#相对转角的零点)，$F(u)/F(0)$ 是形如 $\prod_j(1+a_j u)$ 的极限，$a_j\in[0,1]$ 且 $\limsup\sum_j a_j\le2T$。因此
$$
 \sum_{n\ne0,\ n\ {\rm even}}\widehat h_0(n)
       =\tfrac12(h_0(0)+h_0(\pi))-\widehat h_0(0)
       \le c(\cosh(2T)-1).
$$
(2) 第一式只含偶次 Fourier 系数。故 $T\le1/4$ 时
$$
     e^{-C T^2}\le c(2-\cosh(2T))\le\widehat h_\xi(0)
                 \le\widehat h_0(0)\le e^{T^2}.                     \tag{4}
$$
对 $T>1/4$，(2) 第二式给
$$
      \sup_\varphi |h_\xi''(\varphi)|
        \le -h_0''(0)=T h_0(0)
        \le c T e^{2T\log 2}.
$$
在 $\pi/2,-\pi/2$ 中至少一处函数值不小于 $c$。在其左右等距取值后平均，一次项消去。在距离至多 $\min(1,T^{-1/2}2^{-T})$ 内，此平均至少为 $c/2$。积分便得
$$
       \widehat h_\xi(0)\ge
                 \frac{c}{2\pi}\min(1,T^{-1/2}2^{-T})
                  \ge e^{-C\Psi(T)} .
$$
又 $\widehat h_\xi(0)\le\widehat h_0(0)$。由于自由接线恰给
$p^{\rm w}(\xi)/p(\xi)=\widehat h_\xi(0)$，接线结论成立。

## 外挂自由图

先读 $A$ 的完整角表。在旧图上加外图，再把 $B$ 接成一点，所得 $A$ 边缘与在 $G$ 上直接作同一接线一致。按[增边的全对齐极值](../../ising-ii/annulus/twist.md#增边只需检查对齐的观测)，
$$
    \sup_\eta\frac{p'(\eta)}{p(\eta)}
          \ \sup_\eta\frac{p^{\rm w}(\eta)}{p'(\eta)}
          =\frac{p^{\rm w}(0)}{p(0)}
          =\widehat h_0(0).
$$
两个上确界都至少为一。投影至 $X_A$ 后两个上界仍成立。因此 (3)、(4) 和大曲率的平均下界给出 (1)。两份外图都允许任意时，将它们各自与 $G$ 比较。把 $X_A$ 再经相同的任意随机通道，密度比较依测度序传递。

例如 $A\subset Q_s$、$B=\partial Q_R$、$1\le s\le R/8$，内部是原格子图，$\beta=\beta_\chi$。若[标准柱曲率](../../os/vector/twist.md)一致有界，由[小接线的严格幂](../smoothing/pin.md)及曲率随增边递增，任意两份有限自由外图所得 $X_A$ 律满足
$$
       \left|\log\frac{dp_1}{dp_2}\right|
                         \le C(s/R)^{1+2\epsilon},\qquad
                  D(p_1\Vert p_2)\le C(s/R)^{2+4\epsilon}.
$$
最后用 $D(p_1\Vert p_2)\le\int(dp_1/dp_2-1)^2\,dp_2$。固定 $A,B$ 后限于相同内部的任意自由外图极限仍满足该式。外图不得改为给定任意固定角的边界。这里下界也还未覆盖在 $A$ 读完整且不限于半圆的角表。
