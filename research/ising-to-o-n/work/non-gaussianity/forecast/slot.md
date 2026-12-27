# 各条磁腿各自的一份势界

**研究推导，待复核。** 在[凸化的报告管](hull.md)与[可见根的四次式](visible.md)的三维最近邻零场模型、取态、W、宽二荷纪录及共同极限上，使用[逐点内积判别式](../frame/dual.md#不用选报告的判别式)。这里把有号窗的限制从一条腿传到任意有限固定组，不需要方向处在同一份报告中。

## 结论

设 $m=4$ 时 $T_m(f,\ldots,f)=V(f)$，$m\ge6$ 偶数时 $T_m(f,\ldots,f)=C_m(f;f)$，分别取对应的对称多线性型。单位时间色记为 $e_0$。对开盒内紧支的实连续标量窗 $h$，定义
$$
       b(h)=\min\big\{
            \|G|h|\|_\infty,\
             \|Gh\|_\infty+\|h\,Gh\|_\infty^{1/2}
                    \big\}.
$$
第二项中的乘积在每个位置计算。取任意常值实单位色 $u_1,\ldots,u_m$，则
$$
       \boxed{\quad
      |T_m(h_1 u_1,\ldots,h_m u_m)|
            \le C_m\, T_m(e_0,\ldots,e_0)\prod_{l=1}^m b(h_l).
       \quad}                                                      \tag{1}
$$
$C_m$ 还可依赖盒、磁单位及 $N$。允许部分窗换成不必内支的连续窗，所换各槽付一致范数即可。特别是任一条高频腿都能独立使用有号卷积给出的增益。第四阶结论只针对可见和，未包括[逃向无穷远的根](residue.md#两种情形)。

## 一根有号腿的次序

以 $a\preceq b$ 表 $b-a\in\overline{\mathscr H}$。对任意空间色 $u\perp e_0$，取
$$
                 \tau=C(\|Gh\|_\infty+\|h\,Gh\|_\infty^{1/2})
$$
其中 $C$ 取充分大。若右边为零可先给 $\tau$ 加任意小正数。则
$$
       -\tau e_0\preceq h u\preceq \tau e_0,\qquad
       -\tau e_0\preceq h e_0\preceq \tau e_0 .                     \tag{2}
$$
第一式取 $F=\tau e_0\pm h u$。$G\mathbf1$ 有正下界，所以 $G F$ 严格未来，且逐点
$$
             F^\top J G F=\tau^2 G\mathbf1-h\,Gh>0,
                  \qquad J=\operatorname{diag}(1,-1,\ldots,-1).
$$
在边界带 $h$ 消失。故[逐点判别式 (1)](../frame/dual.md#不用选报告的判别式)给出第一式。严格说，若判别式中的连续报告需要光滑逼近，则所用方向属于 $\overline{\mathscr H}$，已足够。确实近似测量行时严格正底保留，报告逆在连续函数的一致范数中连续。

对第二式采用[两根色轴](../frame/scalar.md#有号标量的检验)的构造。令 $w=\tau+h,\ v=\tau-h$，有 $Gw,Gv>0$ 及
$$
                 w Gv+v Gw=2(\tau^2 G\mathbf1-h\,Gh)>0 .
$$
对任意 $t>0$，$F_\pm=(w+t v)e_0\pm(w-t v)u$ 满足同一判别式，故取平均再送 $t\downarrow0$ 得 $w e_0\in\overline{\mathscr H}$。互换 $w,v$ 即得 (2)。把一般单位色分成时间色和空间色，至多增大一倍常数。

另有
$$
       -C\|G|h|\|_\infty e_0\preceq h u\preceq
                        C\|G|h|\|_\infty e_0                        \tag{3}
$$
对每个常值单位色 $u$ 成立。为证，任取闭锥 $\overline{\mathscr H}$ 的对偶泛函 $R$。在原未来锥上非负使其时间分量 $\mu$ 为正测度，空间向量测度的模由 $\mu$ 支配。因 $h$ 内支，由[正势包络 (1)](majorant.md#结论)，有
$$
           |R(hu)|\le 2\int |h|d\mu
                 \le 2\int G|h|\,d\nu
                 \le C R(e_0)\|G|h|\|_\infty .
$$
由闭凸锥的分离定理，这就是 (3)。

## 分开全部位置

记 $P_m(f)=T_m(f,\ldots,f)$。由[凸管的单腿式](hull.md#分别凸化两种方向)及[四次式的导数](visible.md#同一张量)，$P_m$ 在 $\overline{\mathscr H}$ 上沿此锥的次序非减。若 $-e_0\preceq d\preceq e_0$，则
$$
                 0\le P_m(e_0+t d)\le 2^m P_m(e_0)
                                          \qquad(-1\le t\le1).
$$
取最高次系数得 $|P_m(d)|\le C_m P_m(e_0)$。有 $m$ 枚这样的 $d_l$ 时，每个带号平均 $m^{-1}\sum_l\pm d_l$ 也在同一次序区间，用实极化得
$|T_m(d_1,\ldots,d_m)|\le C'_m P_m(e_0)$。各腿分别用 (2) 或 (3) 归一，即得 (1)。不必内支的窗用原未来锥的次序即可。

## 磁腿作二阶差分

取 $\varphi$ 为单位一致球内的连续函数，支在开盒固定紧集。对小位移 $y$ 写
$$
            h(x)=\varphi(x+y)-2\varphi(x)+\varphi(x-y).
$$
则 (1) 中该腿的费用至多 $C |y|^{(3-\rho)/2}$。确实 $G$ 为[正 Yukawa 混合](../slow/ball.md#结论)的固定倍，近零有 $C|x|^{-\rho}$ 上界。在距离 $r$ 处二阶导数至多 $C r^{-2-\rho}$，逐个 Yukawa 项求导并以 $r/2$ 处的核乘 $C r^{-2}$ 上控即可。在 $Gh$ 中将二阶差分移到核上，小于 $2|y|$ 的部分直接用原核积分，余部至多
$$
              C|y|^2\int_{2|y|}^{C_D} r^{-\rho}dr
                       \lesssim |y|^{3-\rho}.
$$
因而 $\|Gh\|_\infty\lesssim|y|^{3-\rho}$。可同时给多根腿取不同的位移，幂次逐腿相乘。

特别地，固定其余各腿，在所留位置得到的线性泛函在开盒中有局部一次可积密度 $p$，满足
$$
     \int_K |p(x+y)-2p(x)+p(x-y)|\,dx
                             \lesssim_K |y|^{(3-\rho)/2}
$$
于每个内紧集 $K$。绝对连续性由 (3) 的费用直接得到，因为 $\|G\mathbf1_E\|_\infty\lesssim |E|^{1-\rho/3}$；二差分界由上面的连续测试取上确界。此项还可直接用于单个实根的归一梯度，代价中用其在 $e_0$ 上的值，因为 (2) 与 (3) 本身就是闭锥次序。
