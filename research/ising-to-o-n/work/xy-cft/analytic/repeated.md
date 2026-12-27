# 磁矩的任意阶导数等于逐次球孔有限部

**研究推导，待复核。** 沿[实际解析不动弧](selection.md)取[定向的单位参数](curvature.md)。$W$ 为有限个互离点上的固定词，允许颜色磁腿 $\phi^\alpha$、首中性单位态 $E$ 及单位切向三次态 $A$，均取有限点。位置不随弧变化。以下将角平均的球孔作用逐次用在这种词上，记
$$
  T_0(W)=\langle W\rangle,\qquad
  T_{n+1}(W)=
       \operatorname{Fp}_{y}\int_{\mathbb R^3}T_n(A(y)W)\,d^3y .
$$
每次在当时仍留的各个外点用普通欧氏球孔。在截断半径 $\epsilon$ 的展开，略去所有发散的 $\epsilon^\alpha\log^k\epsilon$ 项，取常数。允许每个孔独立取常数。无穷远不用扣项。

## 结论

在这种次序下有
$$
       \boxed{\quad
         \frac{d^n}{ds^n}\langle W\rangle_{Q(s)}=T_n(W),\qquad
                    |T_n(W)|\le C_W C^n n! .
          \quad}                                                    \tag{1}
$$
在固定小闭弧及固定的互离紧构形族上取共同常数，$C_W$ 允许依赖该族。右边完全取自一个场的分离矩及球孔，不含跨场比较。特别是对三个 $A$ 的真空三点，$T_n(A A A)=0$ 对所有 $n$。一阶为[自四点的条件](../copy/fourpoint.md)。对一般词可保留非零的一阶磁斜率和中性斜率。该结论不声称所有积分改为同时去孔仍保持常数，也未假定固定阶数的各碰撞区域分别绝对可积。

## 交换参数微分与球孔

由[活动极点的计算](thermal.md#活动极点)，$T_0$ 在一个复圆盘有有界解析延拓，半径及界在所给构形族上一致。[一次插入](thermal.md#有对数的外腿)给 $T_0'=T_1$。只需证明任意次参数导数可与本次球孔取常数交换。固定外点 $x$，端点为 $U=\phi^\alpha,E,A$ 之一，能量 $b=h,d,3$。记
$$
       K_s(r)= r^{3+b(s)}
                    \int_{S^2}
                           \langle A(x+rn)W\rangle_{Q(s)}\,dn.
$$

在所选小弧上取基点谱的一个小正余量 $\gamma$，使实谱的 $b$ 以上至 $b+3\gamma$ 间没有相关其它层。这里 $A$ 端只读内部和空间不变部分，三次层恰为 $A$，其系数因自三点零而消失。$E$ 端的 $b$ 以下只有真空且系数零，磁端没有更低层。故实参数的整个低展开是

* 磁端 $K_s^{\rm low}(r)=4\pi\lambda\,r^h\langle W\rangle$。
* $E$ 端 $K_s^{\rm low}(r)=4\pi\kappa\,r^d\langle W\rangle$。
* $A$ 端 $K_s^{\rm low}(r)$ 为全部能量低于三的纯幂。允许真空。此处若有重数，不逐一选随参数解析的特征向量。

具体地，将小半径写成 $r=\rho B^{-m}$，$\rho$ 在固定的闭倍比区间内，$m\ge0$。$K_s(r)$ 以此 $m$ 作生成函数。内端合放 $A$ 和 $U$，其余作外端，缩放内端时各腿用本身单位。内外端中所有非磁点各自先用[加链围道](resolvent.md#从外面读取一点)和[多臂的极点](thermal.md#活动极点)。可从 $K_s(r)$ 所选的端点单位多出关于 $\rho$ 的有界解析系数。角平均及这一整套生成函数在圆周 $|z|=B^{b(0)+2\gamma}$ 有有界解析延拓，对 $\rho$ 一致。必要时缩小 $\gamma$ 和小弧，保证[共同收敛域](spectrum.md#接入解析路径)及圆周可逆。半径单位在层中一起变化，未另付 $m$ 次的几何损失。

在该圆周上作 Cauchy 系数积分，实参数时与真正的 $m$ 次系数之差正好来自圈内的极点。故得余项的统一解析界
$$
       |K_s(r)-K_s^{\rm low}(r)|\le C r^{b(0)+2\gamma}.
$$
右边的含义是差有此有界解析延拓。对复参数再限制 $|\operatorname{Re}b(s)-b(0)|<\gamma/2$，故乘 $r^{-b}$ 后可以 $dr/r$ 积分，且任意固定阶导数也如此。

低展开中的对数孔取常数与微分显然交换。再说明 $A$ 端多重低层的情形。用[径向谱投影围道](resolvent.md#两端的更新式)分别圈住真空及三以下的其它低簇，固定一处小半径 $r_0$ 的带外测角平均生成函数记作 $K_s(z;r_0)$。以各小正向圆周之和作 $d\mu_s(z)=-K_s(z;r_0)\,dz/(2\pi iz)$，取 $\alpha(z)=\log z/\log B$ 在正轴的分支。只须同一端群型，别的谱的留数为零。对实参数
$$
     K_s^{\rm low}(r)=
               \oint (r/r_0)^{\alpha(z)}\,d\mu_s(z).
$$
这由各真极点的留数得到，适用于全部小半径。可要求 $\operatorname{Re}\alpha(z)<3-\gamma'$，$\gamma'>0$。乘 $r^{-3}dr/r$ 在 $[\epsilon,R]$ 积分，有限常数是
$$
           \oint r_0^{-\alpha(z)}
                  \frac{R^{\alpha(z)-3}}{\alpha(z)-3}\,d\mu_s(z).
$$
求任意固定次导数后，下限项在实参数处仍只有发散负幂乘对数的多项式。确实 $K_s(z;r_0)$ 的参数导数至多将有限矩阵逆的极点提高有限阶，留数因而只需取关于 $\alpha$ 的固定阶导数。这里没有默许能量分裂时各留数单独连续。

无穷远先取反演中心与所有端点分离。$A(y)$ 的三次权正好消去体积，外点的固定倍率是 $h,d$ 的解析函数，故这一处为互离紧族上的积分。中间区域同理。于是
$$
       \partial_s^n \operatorname{Fp}_y
           \int \langle A(y)W\rangle\,d^3y
      =\operatorname{Fp}_y
           \int\partial_s^n\langle A(y)W\rangle\,d^3y .
$$
对固定互离的 $y$ 在右边用归纳假设，得到 (1)。阶乘上界直接用原词的局部复圆盘，无须在每次碰撞附近另择逐阶增长的截断。

## 一枚二阶读数

若 $W$ 只有磁腿及 $E$ 腿，记 $m_X,m_E$ 为两种腿数，
$\Lambda=m_X\lambda+m_E\kappa$。令 $W_\epsilon$ 表去各半径 $\epsilon$ 球后的空间。特别地
$$
 \begin{aligned}
       T_2(W)=\lim_{\epsilon\downarrow0}\Big\{
          &\int_{W_\epsilon}\operatorname{Fp}_z
                   \int\langle A(z)A(y)W\rangle\,d^3 z\,d^3 y\\
         &-4\pi\log(1/\epsilon)
                     \left((m_X I_X+m_E I_E)\langle W\rangle
                                      +\Lambda T_1(W)\right)\Big\}.
 \end{aligned}                                                      \tag{2}
$$
这是对外层 $4\pi\Lambda\langle W\rangle\log(1/\epsilon)$ 直接求导。两个 $I$ 可由[混合谱表](mixed.md)分别读取。若取单位距归一的单色二点，(2) 的结果为零。若取相距 $R$ 的二点，结果为
$$
       R^{-2h}\left((8\pi\lambda\log R)^2+8\pi I_X\log R\right) .
$$
两点式体现即使外词中没有 $A$，逐次扣除也会用到 $AA$ 的接触。
