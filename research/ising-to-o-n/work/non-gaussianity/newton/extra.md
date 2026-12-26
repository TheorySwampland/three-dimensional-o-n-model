# 第二次比较中多保留一份二荷权比

**研究推导，待复核。** 沿用[两边的权比](exchange.md)的三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，在偶周期磁化率端点先取周期热力学极限。写
$$
       x=\limsup_R\log_R X_R,\quad
       p=\limsup_R\log_R(R^3 b_R),\quad
       \lambda=3-x.
$$
设 $\mathcal O$ 是[初图算子界](twelfth.md)，允许任给多项式留盒尺度、负幂例外和任给小正幂的二范数上界。不假设 Wick。

## 参数式

若 $\mathcal O$ 成立，$p\le1+e$，$0.12\le e\le0.14$，令
$$
          \beta=2-e,\qquad s=(\beta-\lambda)/2 .
$$
则有
$$
 \boxed{\begin{aligned}
  &\lambda>1.56\quad\text{或}\quad
             0\le\max\{\Phi_*(s),\Psi_*(s)\},\\
  &\Phi_*(\eta)=3-\frac83\beta+\frac43\lambda+
                        \eta(3-5\beta/3-\lambda/6),\\
  &\Psi_*(\eta)=6+\frac{13}{12}\lambda-\frac{49}{12}\beta
                                                -\eta\lambda/6 .
 \end{aligned}}                                                     \tag{1}
$$
相对于[两标记的外壳比较 (1)–(2)](reach.md)，两式均降低了 $(\beta-\lambda)/12$。只使用[两种插值 (3)](pin.md#角图的两种插值)中的第一种。下表是在各行的 $p\le1+e$ 且有 $\mathcal O$ 时的推论。

| $e$ | $\lambda$ 严格下界 |
| --- | --- |
| $0.120$ | $1.5575$ |
| $0.121$ | $1.5554$ |
| $0.122$ | $1.5533$ |
| $0.123$ | $1.5512$ |
| $0.124$ | $1.5491$ |
| $0.125$ | $1.5470$ |
| $0.130$ | $1.5366$ |
| $0.140$ | $1.5127$ |

事实上由[慢增长比较 (4)](../returnpath/slow.md#在普通磁纪录上比较)在 $\mathcal O$ 下的同一证明，有
$\lambda\ge7/4-2e\ge1.47$。表内两个右端在 $1.47\le\lambda\le1.56$ 随 $\lambda$ 严格递增，代入下界值均严格负。

## 要估计的两点表

反设 (1) 的两种可能都不成立，取 $0<\eta<s$ 充分接近 $s$。在[两次角图比较](twice.md#第一次比较)中用同样的磁历史纪录 $R$、大窗 $F$ 和半径 $h=\lfloor R^\eta\rfloor$ 的小窗 $Y$，其中 $A^2=a_R=R^{-\lambda+o(1)}$，$Y$ 是均匀概率。所有读数先送偶周期热力学极限。仍用
$$
      B_r\lesssim_* r^{-\beta},\qquad
      \theta_r=B_r/a_r,\qquad \Theta_r=r^{-\beta}/a_r .
$$
$\lesssim_*$ 允许乘任给小正幂 $R^\epsilon$。从[两次比较的归约](reach.md#归约到两个相对位置)保留 $4h< D=|j|\le R^{10}$ 与 $|\ell|\le R^{100}$、$L=|j-\ell|\ge1$，写 $T=D\wedge(h\vee|\ell|)$。

在同表的两条 $j\to F$ 以外，$P_n$ 表 $n$ 条 $j\to\ell$ 和 $2n$ 条 $\ell\to Y$（$n=1,2$），$K$ 表另有两条 $j\to\ell$。需证
$$
       \sum_{j,\ell} I(j,\ell)=o(A^2),\qquad
       I(j,\ell)=h^{-\lambda/6}P_1^{2/3}P_2^{1/12}K^{1/4}         \tag{2}
$$
且有固定正幂余量，即与[末图平方和的下界 (4)](twice.md#第一次比较)矛盾。确实第一次比较的初末两项及最内档仍可去掉，因为 $2\eta<\beta-\lambda$ 且 $(11+2e-5\beta)/3<2$。小窗内两个点分开的旧项只用[沿格路的比较](../returnpath/triangle.md#一处允许近点错开)。第二次比较的无内边表 $Z(j)$ 用[两根大窗先保留 (2)](tenth.md#普通磁幂)，有 $3-2\beta<0$，外档还用 $3+\lambda-3\beta<0$。两次读桥的出盒与换元代价同原证明。以下只修改 (2) 的若干物理配对上界。

## 两点都在原盒

取 $D\le8R,\ |\ell|\le32R$。由[指定配对 (1)](exchange.md#带有不同尺度窗的指定配对)取 $S=R$，$F$ 是大窗，$Y$ 是系数 $B_R/(A B_T)$ 的概率窗。$Y$ 半径若小于 $L/100$，两点中至少一点离其支撑大于 $L/10$。所得
$$
  \begin{aligned}
      P_1&\lesssim_* B_R B_L B_T^2,\\
      P_2&\lesssim_* B_R B_L^2 B_T^4\,\theta_L^2/\theta_R
                    =a_R B_L^2 B_T^4\theta_L^2 .
  \end{aligned}
$$
由 $a_L\gtrsim(R/L)a_R$，有
$\theta_L\lesssim_*\Theta_R(R/L)^{\beta-1}$。所以相对于[原盒的费用](reach.md#第一处仍在原盒)，在用 $B_d\lesssim_* d^{-\beta}$ 后，$P_2$ 多付
$\Theta_R(R/L)^{2(\beta-1)}$。沿用该处 $K$ 的上界，即
$$
 \begin{aligned}
  I(j,\ell)\lesssim_*{}&
      h^{-\lambda/6} R^{-\beta} A^{-1/2}
                 (L/R)^{1/4}L^{-19\beta/12} T^{-5\beta/3}\\
      &\qquad\qquad{}\times
                     \Theta_R^{1/12}(R/L)^{(\beta-1)/6}.
 \end{aligned}                                                       \tag{3}
$$
每个二进档至多有 $C L^3 T^3$ 对位置。因
$13/4-19\beta/12-(\beta-1)/6>0$，$3-5\beta/3<0$，合计至 $L\asymp R,T\asymp h$，(3) 之和至多 $C_* A^2 R^{\Phi_*(\eta)}$。

## 第一处在原盒，第二处在远处

取 $D\le8R,\ |\ell|>32R$。这次在 $P_2$ 和 $K$ 的 $j$ 处都保留 $9/4$ 份多荷费。与[远标记的逐边估计](reach.md#第一处仍在原盒)相比，
$$
  (P_1,P_2,K)
       \lesssim_* a_R a_L\Theta_D^2
        \big(B_L^2,\ \Theta_D^{1/4}B_L^5,\ \Theta_D^{1/4}B_L\big).
                                                                    \tag{4}
$$
事实上 $j$ 在后两表都有四根外腿，可以在三份 $\theta$ 中用常数放开 $3/4$ 份。若最近的 $F$ 腿距 $j$ 为 $r<D/2$（距离下截为一），由 $a_r\gtrsim(D/r)a_D$，
$$
          a_r\theta_r^{9/4}
                 \lesssim_* a_D\Theta_D^{9/4}
                            (D/r)^{9\beta/4-5/4}.
$$
因 $9\beta/4-5/4\le2.98<3$，乘上这一档的窗权 $C r^3/(R^3 A)$ 仍能求和。用 $D^3 a_D\lesssim R^3 a_R$，这一根腿连同多荷费至多付 $C_*A\Theta_D^{9/4}$，另一根付 $C_* A$。两窗腿均远时直接取 $j$ 的分离半径 $cD$。$\ell$ 处各腿都伸到可比 $L$ 的距离，逐边取真实磁权，按该处腿数减一另收相应的 $\theta_L$。这就得到 (4)。

代入 (2)，多出的 $\Theta_D^{1/12}$ 可由
$\Theta_R^{1/12}(R/D)^{(\beta-1)/12}$ 支付。用 $a_L\lesssim (R/L)a_R$，$B_L$ 的总幂为二，故 $L$ 的总幂至多 $2-2\beta<0$，$D$ 的总幂为 $3-(2+1/12)(\beta-1)>0$。合计至 $D,L$ 均可比 $R$ 的档，至多付
$$
                C_* h^{-\lambda/6} R^{6-4\beta}
                                 \Theta_R^{1/12}
                         \lesssim_* A^2 R^{\Psi_*(\eta)} .
$$

## 第一处在远处

取 $D>8R$。若 $|\ell|>4D$，直接用[原来两处都远的估计](reach.md#第一处离开原盒)，总和至多
$C_* A^2 R^{\Psi_*(\eta)+(\lambda-\beta)/4}$。这里原文的 $\Psi$ 等于 $\Psi_*(\eta)+(\beta-\lambda)/12$。

余下 $|\ell|\le4D$。在[指定配对 (1)](exchange.md#带有不同尺度窗的指定配对)取 $S=D$，大窗 $F$ 用 $Q_R$ 上均匀概率窗的 $C/A$ 倍。此窗的有效半径至少为 $R$，故可将其系数减为 $B_D/(\sqrt{a_D}B_R)$。另一座窗 $Y$ 的系数取 $B_D/(\sqrt{a_D}B_T)$。两窗距 $j$ 都至少为 $7D/8\ge L/10$。与[外盒两窗 (3)](reach.md#在外盒加入两座小窗)相比，仍有
$$
        P_1\lesssim_*\frac{a_D B_R^2}{a_R B_D}B_L B_T^2,\qquad
        P_2\lesssim_*\frac{a_D B_R^2}{a_R B_D}B_L^2 B_T^4
                                             \frac{\theta_L^2}{\theta_D}.
$$
用 $B_L\lesssim (D/L)^3 B_D$ 和 $a_L\gtrsim (D/L)a_D$，$P_2$ 新增因子至多 $C\theta_D(D/L)^4$。原[两种内边长度](reach.md#两种内边长度)中的 $K$ 不改。

* 若 $L\ge D/2$，代入 (2) 得
$$
     I(j,\ell)\lesssim_* h^{-\lambda/6}
           \frac{a_D}{a_R} B_R^{3/2}\Theta_R^{1/4}
                           B_D^{5/6} B_T^{5/3}\theta_D^{1/12}.
$$
依然可按 $C D^3T^3$ 个位置合计，$T$ 的幂为 $3-5\beta/3<0$。
* 若 $L<D/2$，有 $T\asymp D$，费用为
$$
     I(j,\ell)\lesssim_* h^{-\lambda/6}
           \frac{a_D}{a_R} B_R^{3/2}
               B_D^{7/6} B_L^{4/3}\theta_D^{1/12}(D/L)^{1/3}.
$$
按 $C D^3 L^3$ 个位置合计，$L$ 的幂为 $3-4\beta/3-1/3>0$。

在两式中都用
$$
          \frac{a_D}{a_R}\theta_D^{1/12}
              = \frac{a_D^{11/12} B_D^{1/12}}{a_R}
              \lesssim_* \Theta_R^{1/12}
                            (R/D)^{\lambda+(\beta-\lambda)/12}.
$$
因此 $D$ 的总幂依次为
$$
     3-\lambda-5\beta/6-(\beta-\lambda)/12,\qquad
     6-\lambda-5\beta/2-(\beta-\lambda)/12 .
$$
两者严格为负。合计至 $D\asymp R$，第一种至多付 $C_*A^2R^{\Phi_*(\eta)}$，第二种至多付 $C_*A^2 R^{\Psi_*(\eta)}$。由 $\eta$ 的选择，这就证明 (2) 的固定正幂余量，得到 (1)。
