# 在整个环面上比较软标量与严格冻结

**研究推导，待复核。** 这里保留一个**固定的非零**格点电荷 $g$，要求它充分小。将标量势的优选半径送到无穷，不先固定一小组测试或一段距离。结论直接比较[原格权](../lattice/maxwell.md#有限环面和方向)和[严格冻结的整数权](../lattice/villain.md#结论)下外荷及周期配分的对数。不同于[局部角消去](../lattice/subdivision.md#局部消去紧链角)，不要求盒体积相对半径小。

## 结论

记
$$
           A=2\pi^2/g^2,\qquad L=\kappa g^2,\qquad
       v^2=\lambda_{\rm B}^2\epsilon/e^2,\qquad
         a=\lambda_{\rm B}\epsilon=gv .
$$
对应[偏粗格距的裸参数](mesh.md#偏粗格距的定量估计)。使用 $\rho_x\ge0$、主值键角 $\theta$、整数面表 $m$，单点权是 $\rho\,d\rho\,e^{-L(\rho^2-v^2)^2}$，键作用 $\tfrac12|e^{i\theta_l}\rho_y-\rho_x|^2$，磁作用 $A\|m+d\theta/(2\pi)\|^2$。$m$ 可同一地看成对偶边流。正方环面边长 $n\ge6$。取[任意荷表与周期类](network.md#格点参数) $\mathcal A,\mathcal A_0$，记 $z_v$ 为软标量两个类的配分比。记 $z_\infty$ 为只在 $m$ 上用 $e^{-A\|m\|^2}$ 两类求和的比值。

有绝对 $A_0$ 和依赖 $\kappa$ 的 $a_0,C$，当 $A\ge A_0$、$a\ge a_0$ 时，
$$
  \boxed{\quad
     \left|-\log z_v(\mathcal A)+\log z_\infty(\mathcal A)\right|
                     \le \frac{C}{a^2}\,[-\log z_\infty(\mathcal A)] .
      \quad}                                                       \tag{1}
$$
常数不依赖 $A,a,n$ 或整数数据。作用于所有电荷和绕数，特别给固定 $g$、$t\to-\infty$ 时的长距离谱率比较。这里 $a$ 大与 $g$ 小是两项独立条件。

## 插入一组分离的整数面

令 $W_v(m)$ 表固定全部整数面后的积分除以整数全零的积分。两个不同面若同属一三胞或有公共键，称为相邻。若整数表 $p,r$ 支撑互离且不相邻，则
$$
 \left|\log\frac{W_v(p+r)}{W_v(r)}+A\|p\|^2\right|
                \le \Delta \|p\|^2,\qquad \Delta=C A^2/v^2.        \tag{2}
$$
尤其对任意大的外部整数 $r$ 一致。证明用到实际模长，即使预先指定 $r$ 之后也不冻结它。

先固定全体角。记 $y_x=\rho_x^2-v^2$，允许各站的四次系数在 $[L/2,L]$。有
$$
         \max_x\mathbb E y_x^2
                  \le C (v^2+|\log L|+1)/L                       \tag{3}
$$
在 $v^2 L$ 足够大时成立。确实条件于邻点，$y_x$ 在 $[-v^2,\infty)$ 用 Lebesgue 测度，其余发生在该站的键能非负，在 $0\le y_x\le1$ 上又至多 $C(1+v^2+\sum_{x'\sim x}|y_{x'}|)$。用这一段下界条件分母，在分子用高斯尾，给
$$
   \Pr(y_x^2>u\mid\text{其余模长})
    \le \min\left(1,\exp\big\{-Lu/4+
       C(1+L+|\log L|+v^2+\sum_{x'\sim x}|y_{x'}|)\big\}\right).
$$
积分后取最大二阶矩，右端邻点项至多其平方根乘 $C/L$。在本参数范围 $L$ 有上界，$v^2 L\ge c_\kappa a_0^2$，于是 (3) 成立，常数允许依赖 $\kappa$。对任一指定站集 $S$，在其上逐渐把四次系数减到 $L/2$，用 (3) 控制对数配分改变量。由指数 Markov 不等式得
$$
       \Pr(\rho_x<v/2\ \forall x\in S\mid\theta)
                                    \le e^{-c L v^4 |S|}.          \tag{4}
$$
因为 $|\log L|+1\le C_\kappa v^2$，改变量 $O_\kappa(v^2|S|)$ 可由增大 $a_0$ 吸收。此界也适用于固定 $r$ 后的角平均。

设 $D$ 为 $p$ 支撑上的所有边界键，$\ell_l=-(A/\pi)(d^*p)_l$。在固定整数 $r$ 的律中只需估计 $\mathbb E e^{\langle\ell,\theta\rangle}$。给定模长及 $D$ 外角，$r$ 给 $D$ 的直接线性源为零。其余与 $D$ 有关的磁作用变化，扣常数后为
$$
         h\cdot\theta_D-\frac{A}{4\pi^2}\|d(\theta\mathbf1_D)\|^2
       \quad\text{在对数密度中},\qquad
                 |h_l|\le C A .
$$
逐键参考角用独立的 $e^{J_l\cos\theta_l}$，$J_l=\rho_x\rho_y$。两端模长均 $\ge v/2$ 时，
$$
     \mathbb E_{\rm ref}\theta_l^2\le C/v^2,\qquad
      \log\mathbb E_{\rm ref}e^{u\theta_l}\le C u^2/v^2
                   \quad(u\in\mathbb R).
$$
由 $1-\cos\theta\asymp\theta^2$ 得偶矩上界 $C^k k!v^{-2k}$，直接展开即可。对其余坏键只用 $|\theta_l|\le\pi$。分子中丢掉负二次项，分母用 Jensen，得到条件矩母函数的上界
$$
  \exp\!\left\{\frac C{v^2}\sum_{l\in D}(A^2+\ell_l^2)
                 + C v^2\, \#\{\text{坏键}\}\right\} .
$$
这里坏键上线性项用 $C|\ell_l|\le C'v^2+\ell_l^2/v^2$，并用 $v^2\ge A$。按 (4) 展开坏站上的指标乘积，最后一项平均后至多付 $C |D| e^{-c' L v^4}$ 的对数。$|D|\le4\|p\|^2$，$\|\ell\|^2\le C A^2\|p\|^2$。下界由相反线性源同一上界及 Cauchy 得到。合并两边即 (2)。

## 无荷分量的删面比

令 $\mathcal E$ 是全体面。对 $G\subset\mathcal E$，$Y_v(G)$ 为支撑在 $G$ 中、每个非零连通分量都闭合且三个周期均为零的 $W_v(m)$ 的和，包括整数全零的单位项。$Y_\infty$ 同样定义。记
$$
        D_v(G,f)=\log Y_v(G)-\log Y_v(G\setminus\{f\})\quad(f\in G).
$$
则
$$
           |D_v(G,f)-D_\infty(G,f)|\le C e^{-A/4}\Delta .          \tag{5}
$$
对任一非零连通表 $\gamma$，记 $N(\gamma)$ 为支撑连同相邻面。$p(\gamma)=\|\gamma\|^2$ 控制 $|N(\gamma)|$ 乘绝对常数。含某一指定面的连通表且 $p(\gamma)=l$ 的个数至多 $C^l$，用有界度树回路枚举支撑，再对整数表乘 $e^{l-\sum m^2}$ 求和即可。

按 $f$ 含有的唯一分量分拆，由 (2)，
$$
     e^{D_v(G,f)}
       =1+\sum_{\gamma\ni f} e^{-A p(\gamma)+u_\gamma}
                  \frac{Y_v(G\setminus N(\gamma))}
                       {Y_v(G\setminus\{f\})},
             \qquad |u_\gamma|\le\Delta p(\gamma).
$$
$\gamma$ 限于 $G$ 中容许的闭零周期分量，$u_\gamma$ 只给平均后的对数误差，未假定不同分量独立。冻结式有 $u_\gamma=0$。对 $|G|$ 归纳，假设较小集合的 (5) 右端先用 $\Delta$。将商按逐面删去写成乘积，故每个对应加数的对数差至多 $C\Delta p(\gamma)$。每个加数本身至多 $e^{-(A-\Delta)p(\gamma)}$，故两个加数的差至多
$C\Delta p(\gamma)e^{-(A-\Delta)p(\gamma)}$，用正数差不超过较大值乘对数差。取 $a_0$ 使 $\Delta\le A/8$，求和后得 (5) 并闭合归纳。特别，同时禁去 $B$ 中的面只需把 (5) 乘 $|B|$。

## 指定荷表与周期

对 $m\in\mathcal A$，保留触及外荷的所有分量，以及其余具有非零周期的各个分量，合为 $p$。同一三胞上的各面必在同一分量，故 $p\in\mathcal A$，剩余分量的允许集合恰为 $\mathcal E\setminus N(p)$ 内的闭零周期气体。给定 $p$ 后无其它限制。把 $Z_v(\mathcal A)$ 除以整数全零的积分，再除以 $Y_v(\mathcal E)$，所得为正项和 $B_v(\mathcal A)=\sum_p b_v(p)$，由 (2)、(5)
$$
  b_\infty(p)=e^{-A\|p\|^2}
          \frac{Y_\infty(\mathcal E\setminus N(p))}
               {Y_\infty(\mathcal E)},\qquad
   |\log b_v(p)-\log b_\infty(p)|\le C\Delta\|p\|^2 .              \tag{6}
$$
另有两种 $b$ 均至多 $e^{-(A-\Delta)\|p\|^2}$。对 $p=0$ 均取一。

按[有根分量计数 (6)](network.md#与外荷或非零周期相连的整数面)，给定 $\mathcal A$ 后，$\|p\|^2=l\ge1$ 的表至多 $C^l$ 种。此处邻接半径固定，非外荷分量至少 $n$ 张面，整数值仍用高斯和计数。若 $\mathcal A\ne\mathcal A_0$ 则 $p=0$ 不可取，两份和在乘 $e^{A\|p\|^2/2}$ 后仍小于 $1/2$。在 (6) 取 $\eta=C'\Delta/A\le1/2$，用 Hölder 得
$$
       B_v(\mathcal A)\le B_\infty(\mathcal A)^{1-\eta},
              \qquad B_\infty(\mathcal A)\le B_v(\mathcal A)^{1-\eta}.
$$
分母 $B_v(\mathcal A_0)$ 有单位常数项，其余项从 $l\ge n$ 开始。由 (6)，两种分母对数差至多 $C\Delta e^{-A n/4}$，可吸收到 $C\Delta/A$ 乘 $-\log B_\infty(\mathcal A)$。故 $z_v(\mathcal A)=B_v(\mathcal A)/B_v(\mathcal A_0)$ 满足 (1)，因 $\Delta/A=C A/v^2=C'/a^2$。若 $\mathcal A=\mathcal A_0$ 则直接成立。
