# 在双角原点取得平移通量的绝对收敛和

**条件定理，研究推导待复核。** 取[轴上导数](slope.md)的条件，特别取 $B=0$ 分支。记 $Q=2q/\pi$，$q=2\Delta\in(1,3/2)$。用[实角谱和](wave.md)的 $a,c$，$P_\nu$ 为 Legendre 函数。设
$$
     \alpha_{dj}=w_{dj} C_d,\qquad
     W_j=\sum_d\alpha_{dj},\qquad U_j=\sum_{l\ge j} W_l ,
$$
$j,l$ 均取至少二的偶数。则
$$
 \boxed{\qquad
       -\frac q\pi=-\frac Q2
            =\sum_{d,j}\alpha_{dj}P_{d-2}'(0) P_j''(0).
       \qquad}                                                       \tag{1}
$$
右端对全部 $d,j$ **绝对收敛**，在 $d>L$ 的尾绝对和为 $o(L^{q-2})$。这一次只要控制一份有各阶截断意义的实数和，无须对[原来的两自旋极限](legendre.md#消去全部大自旋)交换次序。尚未排除满足 $d-j>1$ 的家族共同产生 (1)。

## 逆积分

定义
$$
 \begin{aligned}
   H(a,c) &=
       \sum_{d,j}\alpha_{dj} P_{d-2}(a)P_j''(c),\\
   H_0(a,c)&=\sum_{j\ge4}U_j\big[
           P_{j-2}(a)P_j''(c)-P_j(a)P_{j-2}''(c)\big] .
 \end{aligned}
$$
在开三角形 $|c|<a<1$ 上有
$$
 \boxed{\qquad
       H(a,c)-H_0(a,c)=3U_2+\frac Q2(1-a).
       \qquad}                                                       \tag{2}
$$
由[球面平均的两条相邻自旋式 (2)](../pairball/diamond.md#球面平均只留下相邻项)，差的二次 $a$ 导数为零。仅用该文的相邻项公式即可，以下不必用双余弦变换。对任一紧支于 $(-1,1)$ 的光滑 $c$ 测试，$a$ 足够靠近一时，$H,H_0$ 均可按这个测试取值，$H_0$ 还可直接取 $a$ 导数到一。因角基 $P_j''$ 在权 $(1-c^2)^2$ 下正交，光滑内测试的投影按 $j$ 任意幂快降，全部整数级 Legendre 多项式在闭段上的固定阶导数只有多项式增长。

给出 $H$ 的两个边界数据。用 [Poisson 方程](slope.md#满足的方程)中的 $F(a,c)$，考虑
$$
     J(a,c)=\sum_{d,j} w_{dj} L_d(a) P_j''(c),
                       \qquad \partial_a^2 J=F/(a^2-1)^2 .
$$
在 $a>1$ 及相邻上半面成立。由[过径向角的边值 (3)–(6)](wave.md#径向因子到虚轴)，对 $0<a<1$ 的上岸有 $\Im J=-\pi H$。这里积分后的 $L_d$ 比该文所用的二阶导数更容易求和，亦可对每个内闭段直接用式 (3) 及同一权的上界。写 $b=a-1$。根据[对数项的展开 (8)](wave.md#端点的对数项)，
$$
       F(a,c)=F(1,c)+bF_a(1+,c)+O\big(|b|^2(1+|\log|b||)\big)
$$
在上述角测试上，弱地一致到上半圆两条实边。外侧一阶导数由[轴上的等式 (8)](slope.md#一侧导数的存在)给出。将 $\partial_a^2 J$ 积分两次，得
$$
      J=-\frac14 F(1,c)\log b+
               \frac14\big(F_a(1+,c)-F(1,c)\big)b\log b
         +J_0+bJ_1+O\big(|b|^2(1+|\log|b||)\big).
$$
扣除对数项后，二阶导数只余对数大小，在小半圆上积分说明两份常数 $J_0,J_1$ 与方向无关，故由右边界为实。取左边界的虚部得到
$$
        H(1-,c)=F(1,c)/4,\qquad
        H_a(1-,c)=\big(F(1,c)-F_a(1+,c)\big)/4 .                   \tag{3}
$$
这里同样保留了 $c$ 测试。没有对 $\sum_d d^2\alpha_{dj}$ 先假设普通收敛。

第一式中 $P_j''$ 的系数是 $W_j$，而 $H_0(1,c)$ 的系数为 $W_j-\mathbf1_{\{j=2\}}U_2$。第二式中将[一侧导数公式 (1)](slope.md#满足的方程)代入，得到
$$
     \frac{(j-1)(j-2)}2 W_j
                 -2(2j+1)U_{j+2}-\frac Q6\mathbf1_{\{j=2\}} .
$$
由 $P_l'(1)=l(l+1)/2$，去掉末项便是 $\partial_a H_0(1,c)$ 的系数，包括 $j=2$ 时消失的第一项。故利用 $P_2''=3$，差的轴值是 $3U_2$，轴导数是 $-Q/2$。沿 $a$ 把仿射关系用至 $a>|c|$ 即得 (2)。

## 低正则的另一端

在实内段 $|x|\le1/2$ 上，对 $\nu\ge1$ 有
$$
             |\partial_x^k P_\nu(x)|\le C_k(1+\nu)^{k-1/2}.
                                                                    \tag{4}
$$
简述证明。取 $x=\cos s$，正规 Legendre 解满足
$$
 P_\nu(\cos s)=\frac{\sqrt2}{\pi}
         \int_0^s\frac{\cos((\nu+1/2)t)}
                             {\sqrt{\cos t-\cos s}}\,dt ,
                    \qquad 0<s<\pi .
$$
可按[径向反解的 Beta 积分](../pairball/diamond.md#从径向角零点反解)作相同的 $1-\cos t$ 换元，幂 $3/2$ 改为 $-1/2$ 后，级数的超几何参数为 $-\nu,\nu+1,1$，变量 $(1-\cos s)/2$，由 Legendre 方程和一点归一即得。取距上端 $(1+\nu)^{-1}$ 的邻域直接积分，余下分部积分一次，得 $k=0$。其余导数由 $(1-x^2)P_\nu'=\nu(P_{\nu-1}-xP_\nu)$ 及二阶方程得到。

由[端点的单位窗估计](slope.md#到轴的两个估计)，对 $E\ge j$ 和 $L=1+E-j$ 有
$$
 \sum_{|d-E|\le1}|\alpha_{dj}|
    \lesssim j^{-3/2}E^{\Delta-5/2}L^{\Delta-1}
                \left(\sum_{|d-E|\le1}|r_{d,j}|^2\right)^{1/2},
             \qquad \sum_{d,j}|r_{d,j}|^2<\infty .                 \tag{5}
$$
在 $|a|,|c|\le1/2$，每项先对 $a$ 或 $c$ 作一次导数后，用 (4) 付至多 $C E^{1/2} j^{3/2}$。按单位窗和 $j$ 对 (5) 使用 Cauchy，余下的平方和为
$$
           \sum_{E\ge M} E^{q-4}
                    \sum_{2\le j\le E}(1+E-j)^{q-2}
                     \lesssim M^{2q-4}.
$$
因此 $H$ 在原点的实邻域连续可微，且有 (1) 声明的尾界。对 $a$ 远离零与一的紧片有同样的局部估计。

对 $H_0$ 需保留两项抵消。由[自旋尾 (6)](slope.md#到轴的两个估计)及 Cauchy，
$$
                |U_j|\lesssim j^{q-4}.
$$
故 $H_0$ 在内紧片上连续。写 $p_j=P_j''(0)=-j(j+1)P_j(0)$。由 Legendre 的三级递推，
$$
 \begin{aligned}
 P_{j-2}(a)p_j-P_j(a)p_{j-2}
      =p_j\left[
        \frac{2j-1}{j-1}\,a P_{j-1}(a)
           -\frac{4j-2}{j^2-1}\,P_j(a)\right] .
 \end{aligned}
$$
用 (4)，右边相对 $a=0$ 的一阶差商至多为 $Cj$。它乘 $U_j$ 可和，且每项在零点的一阶导数都是零，所以 $\partial_a H_0(0,0)=0$。在 (2) 中固定 $c=0$ 并取 $a\downarrow0$ 的导数即得 (1)。这一点特意使用了辅助和的反对称排列，两份和分开求导的绝对上界在这里不够。
