# 化学势增压很小时的全尺度限制

**研究推导，待复核。** 三维最近邻铁磁单位球面，$N\ge2$ 固定，取任一 $\beta\in\mathcal D_N$。写 $g(\mu)$ 为在第一、二分量平面沿第一格轴加化学势 $\mu$ 的**体增压**，$e=g^*$ 为[单位面积定荷能](../../../ising-to-o-n/work/continuity/density-energy.md#一扇区和横截面的拼接)。$h>0$ 是在第一分量的均匀实场，$M(h)$ 为该分量的体均值。取
$$
 \chi(h)=M(h)/h,\qquad r(h)=(h M(h))^{-1/3},\qquad
             C(r)=\chi(h(r)),
$$
$h(r)$ 是上式的反函数。下文 $r,R$ 均可取充分大的实数。零场点积盒和记为 $X_R=\sum_{x\in Q_{\lfloor R\rfloor}}G(x)$，取严格零场偶周期立方盒极限。

## 增压与定荷能

在全部足够小的 $|\mu|,|v|$ 上，
$$
 \boxed{\qquad g(\mu)\gtrsim |\mu|^{34/9},
               \qquad e(v)\lesssim |v|^{34/25} .\qquad}             \tag{1}
$$
精确地，置 $a=R^3 g(1/R)$。若 $a\le1$，则
$$
 \boxed{\begin{aligned}
       C(R/a)&\lesssim C(R)\lesssim R^2,\\
       a&\gtrsim R C(R)^{-8/9}.
 \end{aligned}}                                                     \tag{2}
$$
对于 $R\le r_1\le r_2\le R/a$，还有
$$
     0\le \log\frac{C(r_2)}{C(r_1)}
       \lesssim (R/r_1)^{6/5}+(a r_2/R)^{3/5}.                      \tag{3}
$$
这里 $a>0$ 也可由证明看出。正紧温区间上常数可一致选取。不需要 $\mathcal D_N$ 连通。

特别是在 $a\to0$ 的假设尺度列上，两个端部以外的**整个**实场区段都须近似线性响应。该推导改善了[三次下界的频率](../../../ising-to-o-n/work/continuity/density-energy.md#四三次量级的下界出现频率)中任意分量的全尺度幂界。两分量已有更强的[逐截面一荷下界](../../../ising-to-o-n/work/lee/series.md#化学势压强与横向质量)。本页的压力是化学势增压，并不等同于变温或加实场的压力差。

## 两个场端的估计

记 $K_h(x)=\langle s_0^2 s_x^2\rangle_h$，上标表示第二分量。写
$$
        \xi^2(h)=\frac1{6\chi(h)}\sum_x |x|_2^2 K_h(x),\qquad
             Q(h)=\xi(h)^3/r(h)^3,\qquad
         \delta(h)=1-h M'(h)/M(h).
$$
[联合凸性 (6)](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)在化学势 $1/(2R)$ 给出
$$
       \frac{\xi(h)^2}{4R^2}\le C\big(1+r(h)^3g(1/R)\big).
$$
在所有 $r\ge R$ 上，
$$
 \frac{\xi(h(r))^2}{r^2}\lesssim (R/r)^2+a r/R,\qquad
     \delta(h(r))\lesssim (R/r)^{6/5}+(a r/R)^{3/5},                 \tag{4}
$$
第二式用[小相关体积 (3)](../rootwave/window.md#结论)，即 $\delta\lesssim Q^{2/5}$。$0\le\delta\le1$，故
$$
         \frac{d\log C(r)}{d\log r}
                    =\frac{3\delta(h(r))}{2-\delta(h(r))}.
$$
两项误差分别从一个端点向内按几何级数求和，得到 (3)。这里不能把 (4) 右端替换为区间上的常数再积分。

由[实场弱幂 (1)](../disorder/average.md#任意分量数下的弱场幂次下界)，$\chi(h)\gtrsim h^{-6/11}$，而 $h(r)^{-2}=r^3 C(r)$，故 $C(r)\gtrsim r^{9/8}$。这与 $a=0$ 时 (3) 在整条半直线上的有界性不合。取 $r_1=R,r_2=R/a$ 得 (2) 的第二行。由 (4)，$\xi(h(R))\lesssim R$。而[最大相关与二阶矩](../../../ising-to-o-n/work/continuity/density-energy.md#四三次量级的下界出现频率)给 $\chi(h)\lesssim \xi(h)^2$，完成 (2)。

因此 $a\gtrsim R^{-7/9}$，$a>1$ 时自然也成立。由偶性、凸性、超线性及非零化学势处的严格增压，小 $|v|$ 时 Legendre 变换可限在小化学势上，直接优化得 (1) 的第二项。

## 回到严格零场的方和

以下取 $m_*=0$，保留 $a\le1$。若 $2\le N\le4$，或 $N\ge5$ 且 $a^2\log R\le c_0$，其中 $c_0>0$ 是足够小的固定常数，则
$$
 \boxed{\qquad X_{R/a}\lesssim X_R,\qquad
              g(1/R)\gtrsim R^{-2}X_R^{-8/9} .\qquad}               \tag{5}
$$
对任意固定分量，即使不加后一限制，也有
$$
 \boxed{\qquad
      g(1/R)\gtrsim
      \min\big\{R^{-3}(\log R)^{-1/2},\ R^{-2}X_R^{-8/9}\big\}.
 \qquad}                                                          \tag{6}
$$

先说明任意大 $r$ 有 $X_r\lesssim C(r)$。记 $b=(r^3 X_r)^{-1/2}$，由[零场反射铺满](../../../ising-to-o-n/work/continuity/response-volume.md#三压强半径与零场方和)有 $\chi(b)\gtrsim X_r$，此方向不用其全尺度相关体积假设，分量归一化只改固定常数。若 $b\ge h(r)$，用 $\chi$ 不增。若 $b<h(r)$，则
$$
    C(r)=M(h(r))/h(r)\ge b\chi(b)/h(r)\gtrsim\sqrt{C(r)X_r}.
$$
所以 (2) 已给 $X_{R/a}\lesssim C(R)$。

还需反向比较 $C(R)\lesssim X_R$。具体地，取 $h=h(R)$。对 $2\le N\le4$，有 $K_h\le G/N$，见[三、四分量的两块比较](../disorder/stiff.md#正场下的两类路径)及[两分量的横向比较](../../../ising-to-o-n/work/lee/response.md#正场与分离源)。因 $\xi(h)\lesssim R$，一个固定倍数 $Q_{D R}$ 已含至少一半质量，再用零场方和的尺度上界即得。

对 $N\ge5$，使用[横向行重叠 (4)–(7)](../disorder/overlap.md#取零场和正场的几何平均)。记 $C_R=C(R)$，$d=\lceil A C_R(\log C_R)^{-1/3}\rceil$。由 $C_R\gtrsim R^{9/8}$，充分大时 $d\ge R$。所引 (6) 给
$$
   \sum_x(1+|x|_\infty^2/R^2)\,2^{|x|_\infty/(2d)}K_h(x)
              \lesssim C_R .
$$
用 (4) 和加权 Cauchy 得
$$
  C_R\lesssim
   \sum_x(1+|x|_\infty^2/R^2)^{-1}\,2^{-|x|_\infty/(2d)}G(x).
                                                                    \tag{7}
$$
现在选固定大数 $D>1$，使 $D R\le R/a$，条件 $a^2\log R\le c_0$ 在大 $R$ 保证这点。对 (7) 右端分成三段。

* 到 $D R$ 用 $X_{D R}\lesssim D^2 X_R$。
* 从 $D R$ 到 $R/a$ 用 $D^{-2} X_{R/a}\lesssim D^{-2} C_R$。
* 其余以 $R/a$ 起分二进壳，按[滑动红外比较](../disorder/overlap.md#取零场和正场的几何平均)用 $X_{tR/a}\lesssim t^2 X_{R/a}$。每壳至多付 $C a^2 C_R$ 再乘指数截断。由于 $d\lesssim R^2$，求和至多 $C a^2(\log R) C_R$。

先取 $D$ 大，再取 $c_0$ 小，后两段吸收即得 $C_R\lesssim X_R$。这证明 (5)，取两种情形的较弱者即得 (6)。对 $N\ge5$ 没有在单个 $Q(h(R))$ 有界的前提下直接使用需要全部小场 $Q$ 有界的反向比较。

由 (5) 和[三、四分量的严格磁幂](../../../ising-to-o-n/work/non-gaussianity/summable/strict.md#结论)，在这两个分量的 $\beta_*$ 有某个 $\eta>0$ 使 $g(\mu)\gtrsim|\mu|^{34/9-\eta}$。所有这些下界仍弱于在每一尺度控制三次项，也没有产生非零的二次系数。由[刚度与磁化](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#结论)，仅有正的三次项也不能推出有序。
