# 三分量的对数无序带无需二荷平方和条件

研究推导，待复核。沿用[对数宽度](logwidth.md)中各向同性参考点、$S=\chi_0=M_0/h,\ L_*=\mathbf E_0 D,\ m=\Theta(u)S$，$h>0$。$X,Y$ 是活动轴，$Z$ 有真实场。选取 $\Theta$ 的可用邻域指数以同时适用[一根强轴 (1)](strong.md)和[两根强轴](../stream/packet.md)。则对 $N=3,4$ 都有
$$
 \boxed{\qquad
   Q_L\ge \frac{c}{m}\log(2+m/L_*)\quad
                  (|\kappa-\beta_*|+2Q_L+h+L^{-1}\le u).
         \qquad}                                                   \tag{1}
$$
$Q_L$ 指两活动轴同强时的首次倍增键差。没有关于 $\chi_2$、$h^2 S^{5/2}$ 或体积与 $S$ 相对大小的附加条件。热力学版为
$$
  \boxed{\qquad
      Q_h(\kappa)\ge c\min\{u,\ m^{-1}\log(2+m/L_*)\},
             \qquad |\kappa-\beta_*|+h\le u/4 .
        \qquad}                                                    \tag{2}
$$
四分量已经由[对数宽度 (1)–(2)](logwidth.md)得到。下面证明三分量。

## 先将两活动轴分开

对 $0\le d\le q$ 令
$$
       J_X=\kappa+q+d,\qquad
       J_Y=\kappa+q-d,\qquad
       J_Z=\kappa .
$$
记 $\chi(d)=E X_0 X_\Sigma$，$M(d)=E Z_0$。则 $\chi(d)$ 不减，$M(d)$ 不增。确实给定 $X,Y$ 平方半径表 $a$，角作用的两个系数为
$$
      \sqrt{a_i a_j}\big[(\kappa+q)\cos(\phi_i-\phi_j)
                                     +d\cos(\phi_i+\phi_j)\big].
$$
$X_0 X_l$ 的条件角均值是两种谐波的非负和，随表和 $d$ 不减。$Z_0$ 的条件均值关于表不增。增大 $d$ 的配分比关于表不减，由圆周 Ginibre 对 $d$ 的积分即可。表律有[两块格条件](direction.md)，所以结论成立。

另令 $\widehat\chi(s),\widehat M(s)$ 表 $J_X=\kappa+s,\ J_Y=J_Z=\kappa$ 的同样读数。沿此图 $\widehat\chi$ 不减、$\widehat M$ 不增。改为按 $X$ 平方及 $Y,Z$ 平方分块，前者为实号，后者为有场圆周，格条件证明与[两块实际响应](../stream/torque.md#带有方向的-ward-式)相同。结合刚才的分离，
$$
 \begin{gathered}
    S\le\chi_q\le \widehat\chi(2q),\qquad
    M_0\ge M_q\ge\widehat M(2q),\\
    \widehat B(s):=E_s[Z_0Z_{e_1}-Y_0Y_{e_1}]
                               \le \widehat B(0)=b .
 \end{gathered}                                                     \tag{3}
$$
最后一行因条件于 $X$ 平方表后，被动圆周的和角谐波乘回两处半径，随该表不增。这一步只在分离完毕的图上作。

## 单强轴的带衰减一次矩

取 $s>0$，$\widehat r=\log(1+s/\kappa)$，按所有端点在 $\Sigma$ 的真实 $X$ 轴路测量，期望为 $\widehat{\mathbf E}_s$。则
$$
 \begin{aligned}
   \widehat\chi(s)\widehat{\mathbf E}_s[e^{-\widehat r D}]
         &=\widehat M(s)/h\le S,\\
   \widehat\chi(s)\widehat{\mathbf E}_s[D e^{-\widehat r D}]
         &=6\kappa\,\widehat B(s)/h^2\le S L_* .
 \end{aligned}                                                     \tag{4}
$$
两式沿路配对改色即得，见[带衰减的两条原式](width.md#一阶衰减的上界)。第一式将带衰减的 $X$ 路改成 $Y$，再对 $Y,Z$ 共同转动。第二式把真实场路割开一步，$Z_0 Z_{e_1}$ 中两标号互接的部分由真实 $Y_0Y_{e_1}$ 完全消去。两式都不需 $Y$ 同 $X$ 一样强。另一方面，按[单强轴的局部估计](strong.md)有
$$
             \widehat{\mathbf E}_s D\lesssim\Theta(u)\widehat\chi(s).
$$

若两强轴在 $Q_L$ 首次倍增，则单强轴在某个 $\widehat Q\le 2Q_L$ 首次倍增。用 $s=\widehat Q$，照[改权的 Jensen 式](logwidth.md#同一张倍增图的一次矩)有
$$
                c e^{-C s m}\le s L_* ,\qquad sm\ge c.
$$
这就得到 (1)。在真实两轴有序点先送偶周期，(3) 使单强轴必在至多两倍的差处先倍增，按[体极限](logwidth.md#转为热力学相界)得 (2)。

同理，若 $m/L_*\to\infty$ 且 $q m=o(\log(m/L_*))$，仍在所示邻域内取 $2q$，则
$$
                  \chi_q/S\to1,\qquad M_q/M_0\to1
$$
对两种分量及相应的体积极限均成立。三分量只在单强轴图做一次 Jensen 检验，再以 (3) 夹逼即可。这没有假定分离以后整张图更强，也未从单强轴的有序性反推两强轴有序。这里得出的增益仍为对数。
