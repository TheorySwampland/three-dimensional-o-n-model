# 一列周期盒中整条奇绕圈的时间与易轴场

**原格定理，研究推导待复核。** 取三维最近邻铁磁 XY 在 $\beta_\chi$，在[全周期二荷 (2)](total.md)选出的共同二进长度列上。三只周期盒分别取自己的零场横向行和 $\chi=\chi_0$，保留 $A_n=n^3[p_n(0)-p(0)]$。则有固定 $\epsilon>0$，使三盒的任意实角 $\phi_i$ 和任意 $|g_i|\le n^\epsilon/\chi$ 满足
$$
 \boxed{\qquad
     0\le\log E_0\exp\left(\sum_i g_i\cos(2\theta_i-\phi_i)\right)
             \le C n^{-\epsilon}(1+A_n) .
       \qquad}                                                      \tag{1}
$$
此处只有二荷场，没有纵场。这个界还允许 $\phi_i$ 用确定的任意空间变化。

若该列上 $\liminf A_n<\infty$，则已经得到[圆盘共终上界](scale.md)。余下考虑 $A_n\to\infty$。每个 $n$ 选[三只周期盒](field.md)之一，使它在零场的一道 $Y$ 反射缝费用 $r(0)\ge A_n/28$。对任何 $0\le g_i\le n^{\epsilon/2}/\chi$ 的平行易轴场 $g_i\cos(2\theta_i)$，
$$
                 r(g)=(1+o(1))r(0).                                 \tag{2}
$$
对[带实际时间的未着色配对](axial.md#时间和反射比)，有固定 $\eta,c>0$，使零场及上述易轴倾斜下均有
$$
 \boxed{\quad
      \Pr\{\text{至少 }c A_n\text{ 条奇绕闭圈各有 }
           T_\ell\le\chi n^{-\eta},\ N_\ell\le\chi n^{-\eta}\}
                      \longrightarrow 1 .
       \quad}                                                        \tag{3}
$$
$T_\ell$ 是实际平方振幅时间之和，$N_\ell$ 是原始接合总数，含重复访问。这里取**完整闭圈**，没有只保留其中一段。对 $T_\ell$ 的结论，失败概率可取 $e^{-c A_n}$。尚未排除一列这样的极短闭圈。

## 行和与行列式

取[交替圈的行列式 (1)–(2)](../amplitude/cycle.md#有限图行列式)，权 $f_i=1$，记其矩阵为 $\mathsf B,\mathsf D$，$\sigma^2=\operatorname{Tr}\mathsf B$，$S^2=\operatorname{Tr}\mathsf B^2$，$b=\|\mathsf B\|$。周期图同样是有限铁磁图。零场复点积的行和为 $2\chi$，故 $\|\mathsf D\|=2\chi$。另有
$$
      \mathsf B_{ij}=\sum_x\langle z_x^2\bar z_i\bar z_j\rangle_0
                      =8\sum_x B_x(i,j).
$$
最后一式由[单链一访](../../large-charge/orderhit.md#单链的次序恒等式)，同点情形按标签也成立，正负两腿各自异号相接给 $2\cdot2$，另有两种指定配偶。故由[全周期二荷 (1)–(2)](total.md)及平移不变性，
$$
 \begin{aligned}
      b &=8 B_0(\mathbf1,\mathbf1)\lesssim n^{-\delta}\chi^2,\\
      \sigma^2&=2\sum_{x,y}\langle\sin2\theta_x\sin2\theta_y\rangle_0
                         \lesssim n^{-\delta}(1+A_n)\chi^2,\\
      S^2&\le 2\sigma^2\|\mathsf D\|^2
                         \lesssim n^{-\delta}(1+A_n)\chi^4 .
 \end{aligned}
$$
取两个幂次中的较小者为 $\delta$。第一行用实对称非负元矩阵的恒行和，未假设矩阵半正定。给定 $0<\epsilon<\delta/6$，令 $t=n^\epsilon/\chi$。原指数展开的每个非零复荷积分都非负，取系数绝对值后可逐项放大到常场 $t\cos2\theta$。行列式的对数界给
$$
        \tfrac14 t^2 \sigma^2+
                \frac{t^4 S^2}{16(1-t^2 b/2)}
                    \lesssim n^{-\epsilon}(1+A_n).
$$
下界用 Jensen 和零场均值为零。这证明 (1)。

## 易轴成本与奇圈

按[反射缝公式](field.md)，至少一只盒在 $g=0$ 满足 $r(0)\ge A_n/28$。以 $F(g)$ 记 (1) 中的平行易轴读数。对没有奇闭路的投影 FK 事件用 Hölder，取 $p=n^{\epsilon/2}$，得
$$
    R(g)\le e^{F(pg)/p-F(g)} R(0)^{1-1/p}.
$$
这是因为开边只用给定的 $Y$ 读数，外加易轴场不改条件律。由 (1) 和[单调性](axial.md#时间和反射比)得 (2)。

再在未着色的零场配对及 Dirichlet 时间律中取常场 $t$。有
$$
   \Pr_0\left\{\sum_{\ell}\log\cosh(t T_\ell)\ge u\right\}
                \le\exp\{F(t)-u\} ,
$$
因为[时间分裂 (2)](axial.md#时间和反射比)的每个余份额因子至少为一。因此对任意固定 $c_1>0$，有至少 $c_1 A_n$ 条闭圈满足 $T_\ell>1/t$ 的概率至多为 $e^{-c_2 A_n}$，$c_2>0$。另一方面按[奇绕圈下尾](fast.md#奇圈下尾)，所有奇绕闭圈不足 $2c_1 A_n$ 的概率也至多为 $e^{-c_3 A_n}$，只须先取 $c_1$ 充分小。易轴倾斜的未着色密度为 $e^{-F(g)}\mathcal D_g$，有 $\mathcal D_g^2\le\mathcal D_{2g}$，故对任意事件
$$
               \Pr_g(E)\le e^{F(2g)/2-F(g)}\Pr_0(E)^{1/2}.
$$
由 (1) 两个指数下尾均保留。到这里已得到 $T_\ell\le \chi n^{-\epsilon}$ 的部分。

## 恢复原始步数

先在零场的配对和时间样本上说明一个包含失败概率的估计。实际各点半度为 $d_x$，条件于未着色配对的 Dirichlet 向量可用独立 Gamma 变量除以所在点总和实现。每个真实接合对应一个速率一的指数变量。对给定的足够大 $L$，除概率 $O(e^{-c L})$ 外，所有 $d_x\le L$、所有点的 Gamma 总和至多 $4L$，这里要求 $L\ge C\log n$。事实上给定颜色绝对值和各边每色次数的奇偶，次数独立且为参数有界的奇偶截断 Poisson，故每点半度有统一指数矩；当 $d_x\le L$，Gamma 总和形状为 $d_x+1$。两次取指数尾后并界即可。

对任一条 $N_\ell\ge L$ 的闭圈，条件于几何，它所占的指数变量互异，故其总和低于 $N_\ell/2$ 的概率至多 $e^{-c N_\ell}$。圈数期望至多 $C V$。仍除概率 $O(e^{-c'L})$ 外，对全部 $N_\ell\ge L$ 的圈同时有
$$
                    T_\ell\ge N_\ell/(8L).
$$
取 $L=n^{\epsilon/4}$，则零场下除 $o(1)$ 概率外，全部 $T_\ell\le\chi n^{-\epsilon}$ 的奇绕圈都有 $N_\ell\le\chi n^{-\epsilon/2}$，因奇绕必有 $N_\ell\ge n$。对倾斜律，单纯使用上一节的事件换测度可能损失过大。下面直接给出它的步数检验。

在任意 $g_i\ge0$ 下给实际颜色绝对值和符号次数奇偶，边次数仍是上述奇偶截断 Poisson，故 $d_x\le L$ 的结论不变。在 $\mathbb P_g$ 中先补回闭圈的颜色及两枚余份额。此时给定配对和颜色，时间在各点独立，原 Dirichlet 密度只乘该点的
$$
      \exp\{g_x(\text{正色份额}-\text{负色份额})\}
$$
再归一。正负份额计入相应余份额。可仍补上逐点独立的总 Gamma 变量，形状不变。由[共同半径的普通行和下界 (4)](total.md#让普通平方和与立方压强兼容)，可取 $\epsilon$ 足够小使 $n^{\epsilon/2}/\chi=o(1)$。对给定的一条圈，涉及点数至多为 $N_\ell$，上述局部密度比合计至多 $e^{2\|g\|_\infty N_\ell}$。因此该圈上指数变量之和低于 $N_\ell/2$ 的尾界仍为 $e^{-c N_\ell}$，缩小 $c>0$ 即可。对各圈并界完成步数部分和 (3)。
