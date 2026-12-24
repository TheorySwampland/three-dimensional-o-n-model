# 两步幂核的降次与四点交错式

研究推导，待复核。[一次边结论](corner.md)以外，以下给出四点交错、四条普通边均为任意重数时的一个精确公式。它只涉及三种无符号积分，每种只有两个角变量。它们之间所需的比较已在[全次数证明](quartic.md)中得到。

## 两步幂核的降次

沿用[串并联](jack.md)的记号，$S=x+y,A=x-y,T=1+xy$，$N\ge3,\ \alpha=N/2,\ c=N-2$。写
$$
      P_{a,r}=S^a*S^r,\qquad
      D=\mathcal L_y-\mathcal L_x,\qquad
      \nu_{a,r}=\frac{2ar(a+c)(r+c)}{(a+r+c)(a+r+2c)}.
$$
这里 $*$ 是两球面卷积，$a,r$ 是非负整数。则
$$
                   D P_{a,r}=\nu_{a,r} A P_{a-1,r-1}.              \tag{1}
$$
若 $a r=0$，右侧直接取零。

记 $W_m(i,j)=\widehat{S^m}(i,j)$，负下标记零。由[显式读数 (2)](jack.md#卷积的有限格点)，置 $L=i+c/2,\ K=j+c/2$，则
$$
 W_{m-1}(i+\epsilon,j)
       =W_m(i,j)\frac{(m+c-\epsilon L)^2-K^2}{2m(m+c)}
                     \qquad(\epsilon=\pm1,\ i+\epsilon\ge0).        \tag{2}
$$
第二坐标移位时交换 $L,K$。左侧非零必有右侧 $W_m(i,j)>0$。写 $\gamma_i=(i+c)/(2i+c)$，$\mu_i=1-\gamma_i$。在读数上乘 $x$ 就是将第一下标上、下各移动一步，概率分别为 $\gamma_i,\mu_i$。取 $\epsilon$ 服从这个分布，记 $U=L^2-K^2,\ t_m=m(m+c)$。则 (2) 分数的分子均值为 $t_m+U$，两次分别取 $m=a,r$ 而使用同一个 $\epsilon$ 时，分子协方差为 $4(a+c)(r+c)(L^2-c^2/4)$。减去乘 $y$ 的对应结果，除以两个分母，所得为
$$
       \frac{U[t_a+t_r+2(a+c)(r+c)]}{2t_a t_r}
                         =\frac U{\nu_{a,r}} .
$$
乘 $W_aW_r$ 就是右边角核 $A P_{a-1,r-1}$ 的读数，而 $D$ 的乘子恰为 $U$，证得 (1)。

## 非负系数的闭式

$a,r$ 同奇偶时，置 $h=(a+r)/2$，
$$
 C_{a,r}=\frac{a!r!\,(c+1)_a(c+1)_r}
                   {2^h(c+1)_h(\alpha)_h}.
$$
令 $d_j$ 为 $N$ 维球面的 $j$ 次球谐维数，即 $d_j=(2j+c)(c)_j/(c\,j!)$。有
$$
 \boxed{\quad
 P_{a,r}= C_{a,r}\sum_{i,j}
 \frac{2^j d_j\, S^i Z_j}
      {i!(c+1)_{i+2j}\,(u-j)!(v-j)!\,2^{u+v}(\alpha)_u(\alpha)_v},
 \qquad u=\frac{a-i}2,\quad v=\frac{r-i}2 .
 \quad}                                                             \tag{3}
$$
和式只取 $i,j\ge0$ 且 $u,v$ 是不小于 $j$ 的整数。不同奇偶时卷积为零。

由[标记核式 (2)](marked.md#反对称的读数)，$D(S^i Z_j)=i(i+2j+c) A S^{i-1}Z_j$。且 $C_{a,r}/C_{a-1,r-1}=\nu_{a,r}$。故只需验证 (3) 中 $i=0$ 项，其余由 (1) 归纳。这里 $S^i Z_j$ 的线性无关性可按 $T$ 的最高次读出。

取 $S=0$，$Z_j(0,T)=2^j((c+1)/2)_j T^j/(c+1)_j$。为求左边，将两次幂以变量 $z,w$ 作指数生成，写 $L=z^2+w^2$。由[二步路的正展开](weyl.md#二步路的正展开)，得到
$$
     \Psi_{\alpha,\alpha}\big(2L,(z^2-w^2)^2+4z^2w^2 T\big).
$$
其 $T^j$ 系数是
$$
    \frac{(zw)^{2j}}{4^j j!(\alpha)_j(\alpha)_{2j}}\,
           \Psi_{\alpha+j,\alpha+2j}(2L,(z^2-w^2)^2).
$$
对末项使用角积分表示。若 $\zeta$ 是 $2\delta$ 维球面第一坐标，则 $2L+2(z^2-w^2)\zeta=2z^2(1+\zeta)+2w^2(1-\zeta)$。因此
$$
 [z^{2l}w^{2m}]\,\Psi_{\delta,\eta}(2L,(z^2-w^2)^2)
        =\frac{(\delta-1/2)_l(\delta-1/2)_m}
           {l!m!(2\delta-1)_{l+m}(\eta)_{l+m}} .
$$
代入 $l=u-j,m=v-j,\delta=\alpha+j,\eta=\alpha+2j$，乘 $a!r!$ 后除以 $Z_j(0,1)$，再用 $(c+1)_{2l}=4^l((c+1)/2)_l(\alpha)_l$ 即得 (3) 的零次项。

## 四点交错的三个积分

四点按 $1,2,3,4$ 循环。令 $a,b\ge0,\ r,s\ge1$，在两条对边上各取一个负号。写
$$
    I=\mathbb E_0[A_{13} A_{24}\, S_{12}^a S_{23}^b
                                          S_{34}^{s-1} S_{41}^{r-1}].
$$
非零要求 $a\equiv r,\ b\equiv s$，两对奇偶相反。置 $P=P_{a,r},\ Q=P_{b,s}$，积分均用 $d\omega_N(x)d\omega_N(y)$，定义
$$
       Z=\int S P Q,\qquad
       X=\int A (D P) Q,\qquad Y=\int A P (D Q) .
$$
三项非负，因为 (1)、(3) 将后两项分别化为 $A^2$ 乘两个同奇偶的两步核的非负倍数，且 $Z_j$ 在物理区域非负。则
$$
 \boxed{\qquad
   2rs I=\left(1+\frac s{r+c}\right)X+
              \left(1+\frac r{s+c}\right)Y-(c+1)Z .
       \qquad}                                                       \tag{4}
$$

证明时用[单环交错的球谐迹](../../../ising-to-o-n/work/dimer-hit/cubic/cycle.md#四点交错时的精确公式)。给每段弧标上两份球谐次数。先固定 $A_{24}$ 在第一份上取坐标，最后用交换两份乘二。令弧 $12$ 上次数为 $i,j$，弧 $23$ 上为 $l=i+\epsilon,j$，其中 $\epsilon=\pm1$。两弧给权
$$
       d_i d_j\,p_i^\epsilon W_a(i,j) W_b(l,j),
      \qquad p_i^+=\gamma_i,\quad p_i^-=\mu_i .
$$
余下两弧的次数由 $A_{13}$ 在哪一份取坐标及其升降决定。

* 若也在第一份，弧 $41$、$34$ 的次数为 $(i+\delta,j),(l+\eta,j)$。给定 $\epsilon=+1$，从上引球谐迹得到 $(\delta,\eta)=(+,+),(-,-),(+,-)$ 三项的相对权分别为 $\gamma_{i+1},\mu_i,\mu_{i+1}-\mu_i$。$\epsilon=-1$ 时交换 $i,l$ 及 $\delta,\eta$ 即可，因为 $d_i\mu_i=d_{i-1}\gamma_{i-1}$。因此两个移位的边缘均为相应点的普通升降分布，且
  $$
      \mathbb E\,\delta\eta=1-\frac{c/2}{(i+c/2)(l+c/2)}.
  $$
* 若取第二份，符号为负。两弧次数为 $(i,j+\delta),(l,j+\delta)$，用同一个移位，权为 $p_j^\delta$。这是两份独立的二步球谐迹。

应用 (2) 且写 $L'=l+c/2,\ V=(L')^2-K^2$。提出 $W_r(i,j)W_s(l,j)$，两种选择的归一化分子之差为
$$
     2(t_r V+t_s U)+4(r+c)(s+c)(LL'-K^2-c/2).
$$
实际分母为 $4t_r t_s$。因为 $(L-L')^2=1$，该商等于
$$
   \frac1{2rs}\left[
        \left(1+\frac{s}{r+c}\right)U+
        \left(1+\frac{r}{s+c}\right)V-(c+1)\right].
$$
将 $i,j,\epsilon$ 求和，$U,V,1$ 三项分别给 $\int x(DP)Q,\int xP(DQ),\int x P Q$，这是乘 $x$ 在读数上的升降公式。前两项反对称部分只留 $A/2$，最后一项只留 $S/2$。恢复前面的两份因子二，得到 (4)。

## 剩余比较

若 $m=\min(a,r)>0,\ k=\min(b,s)>0$，下式足以使 (4) 非负，
$$
         (c+1)Z-X-Y
               \ \le\ 2\sqrt{\frac{mk}{(m+c)(k+c)}XY}.             \tag{5}
$$
这由两个额外正项的算术几何平均立即看出。$m k=0$ 时普通图缺一条弧，已可用[串并联结论](jack.md)。在 $N=2$ 时 (5) 有简单证明，且等号成立。此时令 $x=\cos(u+v),y=\cos(u-v)$，用独立均匀圆周角 $u,v$。有 $S=2\cos u\cos v,\ A=-2\sin u\sin v,\ D=-\partial_u\partial_v$。每个两步核因而分解为 $P=p(u)p(v),\ Q=q(u)q(v)$，常数吸收到相应因子里。于是
$$
     Z=2\left(\int\cos u\,p q\right)^2,\quad
     X=2\left(\int\sin u\,p' q\right)^2,\quad
     Y=2\left(\int\sin u\,p q'\right)^2.
$$
两个导数积分同号，因为各因子分别是 $\cos u$ 的非负系数多项式，奇偶相反。分部积分即得 $\sqrt Z=\sqrt X+\sqrt Y$。在 $N\ge3$ 时，[三矩递推](quartic.md#降两次幂的封闭递推)及其后给出 (5) 的证明。

一个可能有用的变量是 $\lambda+\mu=T,\ 4\lambda\mu=S^2$。取 $S>0$ 侧并以 $\lambda,\mu$ 任意对称排序，$0<\lambda,\mu<1$。在坐标 $t=T/2,\ v=(\lambda-\mu)/2$ 上，$D$ 作用于对称核时有
$$
    \frac{S}{A}D
        =\lambda\mu
            \left(\partial_t^2-\partial_v^2-\frac c v\partial_v\right).
$$
由链式法则或 $S,T$ 的角微分直接算得。积分的权 $A^2\,d\omega_N(x)d\omega_N(y)/S$ 在这些坐标下正比于
$$
         \frac{|\lambda-\mu|^c
                  \sqrt{(1-\lambda)(1-\mu)}}{\lambda\mu}\,d\lambda\,d\mu .
$$
因此角差微分是一个径向波算子乘以显式因子。两个特征方向的相关性还没有像圆周情形那样分开。
