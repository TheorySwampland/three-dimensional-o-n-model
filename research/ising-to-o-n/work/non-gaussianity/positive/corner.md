# 两个镜面的交替差与各半面上的资料

**研究推导，待复核。** 在[整层条件律](mirror.md)的高斯假设下，取两张正交的坐标镜面。这里给出一项乘积测试的结论。每个半面可同时读全部格点，各半面的测试可以随格距变化。证明需要两次反射正性，使用两种不同的非负二次型分别给同一个特征函数下界和上界。

## 结论

记两坐标反射为 $\theta_x,\theta_y$，平面均取整格。将 $x$ 镜面按 $y$ 的正负两侧分为 $a,b$，将 $y$ 镜面按 $x$ 的正负两侧分为 $c,d$。这里字母代表对应开半面上的全部真自旋。通过镜射将 $a,b$ 标为同一空间，将 $c,d$ 也标为同一空间。两平面交线上的真自旋另记为 $l$。

取实向量读数 $U_R$，支在两个正侧的交中，令
$$
          Z_R=(1-\theta_x)(1-\theta_y)U_R .
$$
假设全格律在两种反射下都不变且有反射正性，并有
$Z_R\Rightarrow Z\sim\mathcal N(0,V)$。例如取[磁链](../tensor/apply.md#结论)中满足 W 的固定未来光滑磁窗及其三个镜像即可。允许 $V$ 退化。

任取实函数
$$
         F_R=f_1(a,l)f_2(b,l)g_1(c,l)g_2(d,l),
            \qquad |f_i|,|g_i|\le1 .
$$
对任一有界连续测试 $h$，有
$$
  \boxed{\qquad
       \sup_{F_R}\left|\mathbb E[F_R h(Z_R)]
               -\mathbb E F_R\,\mathbb E h(Z)\right|\longrightarrow0 .
         \qquad}                                                    \tag{1}
$$
若 $Z_R$ 有全部固定高阶矩的一致界，也可取任意多项式 $h$。因而可在极限中同时保留四份半面上各自读出的任意有限组取值于紧度量空间的资料以及交线上的这类资料，$Z$ 与其联合独立。对这些资料的连续测试可用有限乘积和作一致逼近，取极限后再由单调类推广到有界可测测试。结论没有对整个格点交叉面上的任意联合测试取上确界，尤其不能由此直接给出整个交叉面下的条件律。

## 两种反射正性的补项

固定实向量 $z$，写 $T=z\cdot Z_R$。以下先在格点上做，略去资料 $l$。令
$$
 \begin{aligned}
     A_\pm(a,b)&=\tfrac12(f_1(a)f_2(b)\pm f_2(a)f_1(b)),\\
     A_0(a,b)&=\tfrac12(f_1(a)f_1(b)+f_2(a)f_2(b)),
 \end{aligned}
$$
同样从 $g_1,g_2$ 作 $B_\pm(c,d),B_0(c,d)$。在 $F_R$ 的四项展开中，$A_+B_-,A_-B_+$ 的特征函数均为零，因为同时反射保持 $T$，却使这两个乘子变号。另两项取
$$
  H=A_+B_+\quad\text{或}\quad H=\mathrm i A_-B_-,
     \qquad D=\frac12+\delta (B_0-A_0),\qquad \delta=\tfrac18 .
$$
对任一实参数 $t$，有
$$
        0\le\mathbb E[(D\pm\delta H)e^{\mathrm i tT}]
                              \le \mathbb E e^{\mathrm i tT}.         \tag{2}
$$
先看 $x$ 反射。此时 $a,b,l$ 在反射面上，$1/2-\delta A_0\ge0$。在这一面给定的系数下，$B_0\pm H$ 都是 $c,d$ 的半正定核。确实 $B_0\pm B_+$、$B_0\pm\mathrm i B_-$ 分别是由 $g_1\pm g_2$、$g_1\pm\mathrm i g_2$ 给出的一半秩一核，乘在 $B_+$ 或 $\mathrm i B_-$ 上的系数均在 $[-1,1]$。可把非负组合系数的平方根直接并入两侧函数。又 $T$ 是一个正 $x$ 侧函数与其镜像的差，所以乘 $e^{\mathrm i tT}$ 后反射正性给出下界。

对 $1-D\mp\delta H$ 用 $y$ 反射，$c,d,l$ 在这张面上，$1/2-\delta B_0\ge0$，现在由 $A_0\mp H$ 的半正定性得到上界。这证明 (2)。有界可测半面函数可先取局部逼近再用二阶闭包。两边相减并合并两个 $H$ 的结论即有
$$
         |\mathbb E[F_R e^{\mathrm i tT}]|
                     \le \delta^{-1}\mathbb E e^{\mathrm i tT}.      \tag{3}
$$

## 取极限

对任一组随格距而变的测试，取 $(F_R,Z_R)$ 的收敛子列，记其极限为 $(F,Z)$。令 $a=z^*Vz$。由 (3)，函数
$$
                     L(t)=\mathbb E[F e^{\mathrm i t z\cdot Z}]
$$
在实轴上模至多 $\delta^{-1}e^{-a t^2/2}$。另一方面 $|F|\le1$，故 $L$ 有整延拓，$|L(x+\mathrm i y)|\le e^{a y^2/2}$。若 $a>0$，由[临界型的 Hardy 论证](mirror.md#一对条件独立样本)，$e^{a t^2/2}L(t)$ 为常数。这里 $L$ 不用偶，直接在四个象限分别使用扇形上的估计即可。$a=0$ 时也有相同等式。对全部 $z$ 作 Fourier 唯一性检验，得到 $\mathbb E[F\mid Z]=\mathbb E F$。这对任意所选子列成立，故有 (1)。

例如取 $h$ 为一阶坐标并使用高矩界，在所有上述乘积测试下有
$$
    \mathbb E[F_R U_R]
       =\mathbb E[F_R(\theta_x U_R+\theta_y U_R
                                    -\theta_x\theta_y U_R)]+o(1).
$$
这是一条只用一个象限的三个镜像的积分恒等式。
