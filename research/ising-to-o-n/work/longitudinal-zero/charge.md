# 由一个四点读数给出任意高荷下界

取有限零场铁磁球面图，$N\ge2$。记 $z_i=X_i+\mathrm iY_i$，$X,Y$ 是两个正交坐标。对两个非负实窗 $f,g$，写
$$
    z_f=\sum_i f_i z_i,\qquad U=\langle z_f\bar z_g\rangle>0,\qquad
    D_n=\frac{\langle z_f^n\bar z_g^n\rangle}{n! U^n},\qquad d=1-D_2 .
$$
这里 $U$ 是[转角比较](angle.md)中实单分量交叉二点 $q$ 的两倍。此处还可允许[高斯降维模型](localization.md#球面图的应用)中平面场为零、平面外任意实场和凹二次单点项的情形。

## 结论

对每个整数 $n\ge1$，
$$
 \boxed{\qquad 0\le d\le1,\qquad
       \prod_{k=1}^{n-1}(1-kd)_+\ \le\ D_n\ \le\ 1 .\qquad}            \tag{1}
$$
因此 $nd\le1/2$ 时 $D_n\ge e^{-n}$。窗口和图规模任意，常数不依赖 $N$。同一不等式还给 $d>0$，因为若 $d=0$ 则所有 $D_n=1$，与 $|z_f\bar z_g|$ 有界矛盾。

由 $X,Y$ 平面正交对称，$\langle z_f^2\bar z_g^2\rangle=8\langle X(f)X(g)Y(f)Y(g)\rangle$。确实可以在旋转前展开两边，再将平面内的四阶矩写成三个两两配对张量，两个同号的复向量内积为零，异号内积为二。于是这里的 $d$ 等于[四点刚性](../dimer-hit/rigidity.md)中的 $d(f,g)/q^2$，只用一种荷分配。特别对 $f=g$，$d=-\kappa_4(X(f))/(3\langle X(f)^2\rangle^2)$。

## 降维前只保留一个数

在任一[稳定逼近适用的三分量图](localization.md#稳定性适用范围)中，(1) 来自[独立电荷变量](../dimer-color/sphere.md#三分量的两种稳定多项式)。具体地，在平面荷配分中代入 $p_i=2t f_i$、$q_i=2t g_i$，按 $t^2$ 展开。归一近似的常数项为一，所有根负实。将变量除以相应的一次系数后得到
$$
                    \prod_j(1+\lambda_j x),\qquad
                    \lambda_j\ge0,\quad\sum_j\lambda_j=1 .
$$
$n!$ 乘 $n$ 次系数正是按 $\lambda$ 独立抽取 $n$ 次不重复的概率。重复两次的概率参数为 $\delta=\sum_j\lambda_j^2$。给定前 $k$ 次不重复，下一次重复的概率至多 $k\delta$。为见此，给定不重复时首个被选到的指标 $j$ 的权重正比于 $\lambda_j e_{k-1}(\lambda_{\ne j})$。最后的初等对称式随 $\lambda_j$ 增大而不增，故首个指标的 $\lambda_j$ 条件均值至多 $\delta$。按交换性求和即可。若不重复概率为零，最先为零的步必满足 $(k-1)\delta\ge1$，由支撑大小的 Cauchy 不等式也可直接看出。相乘并取极限得到 (1)。同理可直接用于圆周。

现在用[高斯观测定位](localization.md#一个球体)保持 $U$ 不变。它是 $\Re(z_f\bar z_g)$ 的期望。由于平面反号对称，原图和新图中各阶均可只读实部。于是 $D_n,d$ 都是固定实读数的线性期望。$0\le d\le1$ 和 $D_n\le1$ 可各自选择另一个读数作定位。

对下界，注意
$$
                L_n(s)=\prod_{k=1}^{n-1}(1-ks)_+
$$
在 $[0,1]$ 是凸函数。所有因子为正时，其二阶导每项均非负；到第一个零点后恒为零，衔接处的斜率只会上升。取在原图 $d$ 处的一条支撑直线 $l$。若 $D_n<L_n(d)$，就在保持 $U$ 的同时使 $D_n-l(d)$ 不增。降维后的模型会违反 $D_n\ge l(d)$，与已证的三分量不等式矛盾。此处不把不同降维图的零点平均起来。

## 无源厚面压强

在[任意分量数的磁荷与体积流](../dimer-color/vector.md)所列的三维选态和支撑条件下，固定 $\rho_0>0$，再要求
$$
         U\ge\rho_0\langle |z_f|^2\rangle^{1/2}
                      \langle |z_g|^2\rangle^{1/2}.
$$
具体可取 $f$ 支在 $[-R/4,R/4]^3$、$g$ 支在 $4Re_1+[-R/4,R/4]^3$，以该文的 $P_R(T)$ 表示无源净流通过一张平滑厚面时的对数矩母函数。则存在固定 $T<\infty$ 和 $c>0$，使
$$
             \boxed{\quad P_R(T)\ge c\min\{R,1/d\}-1 .\quad}          \tag{2}
$$
确实，固定窗口和任意固定整数 $n$，先在有限图证明 (1)，再传到该文所列的相应无限态。该文的定理 (1) 取 $b=1$，给出固定 $\delta>0$ 和 $T$。取 $n=\lfloor\min\{\delta R,1/(2d)\}\rfloor$，若 $n\ge1$，则 (1) 使其高荷条件成立，故 $P_R(T)>n$。若 $n=0$，由 $P_R(T)\ge0$ 即可。

因此若能证明这一固定 $T$ 的压强一致有界，所述两窗的 $d$ 就一致离开零。当前 (2) 是无条件的定量下界，未证明所需上界。它和[有限场曲率条件](angle.md#三维临界正窗)分别使用无源与有源量。

## 单一荷分配与有限场曲率

还可直接比较同一个 $d$ 与[有限场角度](angle.md)的 $T(t)$。写
$$
 F_t(\theta)=\sum_{k\in\mathbb Z} c_k(t)e^{\mathrm i k\theta},
 \qquad K=\langle X(f+g)^2\rangle .
$$
则对任意 $t>0$、整数 $n\ge1$，
$$
 \boxed{\qquad
           T(t)\ge \frac{t^2 U}{8}\,D_n^{1/n}
                        \exp\left(-\frac{t^2K}{2n}\right).
 \qquad}                                                              \tag{3}
$$
第一步是
$$
                 \frac{c_n(t)}{c_0(t)}\le\frac{(2T(t))^n}{n!}.         \tag{4}
$$
在[转角代价](angle.md#给定曲率的转角代价)的三分量有限乘积中，取 $0\le a_j\le1$ 使 $p_j=2a_j/(1+a_j)^2$。各因子正是
$|1+a_j e^{\mathrm i\theta}|^2/(1+a_j)^2$。以 $e_k$ 为这些 $a_j$ 的初等对称式，有
$$
  \frac{\sum_k e_{k+n}e_k}{\sum_k e_k^2}\le e_n
             \le\frac{(\sum_j a_j)^n}{n!}
             \le\frac{(2\sum_j p_j)^n}{n!}.
$$
再送稳定逼近到极限。对原图仍保持 $F_t''(0)+T(t)F_t(0)$ 为零，使 $c_n(t)-c_0(t)(2T(t))^n/n!$ 在降维时不减。两个 Fourier 系数都可用角度的余弦积分读取，$T(t)$ 在降维前固定，故是实线性读数。这就证明 (4)。

另一方面，$F_t$ 按各个磁场腿展开，平面同号荷与异号荷的所有匹配项都非负。具体地给定其余坐标后，平面角是零场铁磁圆周模型，各整数荷期望由正系数展开非负。故只取产生第 $n$ 个 Fourier 系数的最低次数，再用[总响应上界](reciprocal.md#总磁化)，有
$$
     c_n(t)\ge D_n\frac{(t^2 U/4)^n}{n!},\qquad
     c_0(t)\le F_t(0)\le\exp(t^2 K/2).
$$
与 (4) 合并即为 (3)。

取 $n=\lfloor1/d\rfloor$，由 (1) 有 $D_n\ge n!/n^n\ge e^{-n}$。令 $t^2=2n/K$，并用 $nd\ge1/2$，便得
$$
                     d T(t)\ge\frac{U}{8e^2K}.                         \tag{5}
$$
两窗可以分别乘正数，使 $\langle |z_f|^2\rangle=\langle |z_g|^2\rangle$，这不改变 $d$ 及
$\rho=U/(\|z_f\|_2\|z_g\|_2)$。此时 $U/K=\rho/(1+\rho)$，所以 (5) 右侧至少为 $\rho/(16e^2)$。

在便于涂抹的三维分离窗口上，[局部旋转的能量上界](angle.md#三维临界正窗)给 $T(t)\le CR$，一致于上述强度的选择。因而在该文的选态上，
$$
             \frac{d(f,g)}{q^2}=d\ge\frac{c\rho}{R},
$$
左边的 $d(f,g)$ 使用[正窗四点刚性](../dimer-hit/rigidity.md)的定义。若 $\rho$ 一致离开零，且平衡后场强 $t^2=2\lfloor1/d\rfloor/K$ 处的 $T(t)$ 一致有界，则直接有正的双窗归一化亏损下界。这里仍缺该曲率界。特别地，(5) 没有对给定整个内部振幅后的两组端点施加全锁定。
