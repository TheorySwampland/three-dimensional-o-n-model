# 用偏移镜面的正场上盖任意高斯报告

**研究推导，待复核。** 取[带实指数权的比较](compare.md#带若干正源的单色测量)的场与 $H_0,A_I$，$p_0=0$，$p_j=-t_j e_1$，$d\le t_j\le3d/2$，$t_j$ 的间距至少 $c_n d$。在 $1\le i\le n$ 取平面 $x_1=-t_i/2$ 的反射 $M_i$。此时 $Q_s(p_i)$ 恰为整个报告盒的镜像，**其它正源也全在该面的左边**。

设 $0<\omega<1$ 是[体窗增压 (1)](../coboundary/power.md#结论)的折扣，$g$ 充分大，$1\le b\le g^{\omega/4}$，$g^2(s/d)^q\le1$。对任意含 $i$ 的 $I\subseteq\{1,\ldots,n\}$，置 $H=H_0 A_I$。令 $F=\cos\Phi(u)$，$u$ 是支在 $Q_C$ 内、模至多 $C$ 的任意双分量测试，允许覆盖报告和正源。令 $N_\Theta(U)^2=E[U\Theta U]$，$\Theta$ 是沿第二或第三轴面距原点在 $[1/4,4]$ 的反射，对复数含共轭。则有
$$
 \boxed{\quad
    |E[(H-M_i H)F]|+N_\Theta(H-M_iH)
             \lesssim_{n,C} d\,g^2 s^q+\exp(-c_n g^{2-\omega/2}).
 \quad}                                                             \tag{1}
$$
不要求报告数有上界。这里不取给定折叠绝对值后的配分。

## 一个系数估计

记 $h_*(x)=E_\xi h(x+\xi)$。任意有限维实向量 $\alpha_1,\ldots,\alpha_k$ 满足
$$
       \left|\prod_{a=1}^k(1+\partial_{\alpha_a})h_*(0)\right|
          \le
            \begin{cases}
              2,&\sum_a|\alpha_a|^2\le 1/2,\\
              (1+\sqrt k\,\max_a|\alpha_a|)^k,&\text{一般情形}.
            \end{cases}                                            \tag{2}
$$
后一式直接展开，$m$ 次方向导数的上界是 $\sqrt{m!}$ 乘方向长度之积，由高斯密度微分与 Hermite 正交。

为证前式，置 $v=\sum\alpha_a$。在 $v$ 处取以多重指标 $\beta$ 编号的导数。其 $\partial^\beta h_*(v)/\sqrt{\beta!}$ 正是 $h(v+\xi)$ 的标准 Hermite 系数，平方和至多一。令
$$
       P(z)=e^{-v\cdot z}\prod_a(1+\alpha_a\cdot z)
                      =\sum_\beta p_\beta z^\beta .
$$
左侧算子的值是 $\sum_\beta p_\beta\partial^\beta h_*(v)$，因为指数的导数作用把 $v$ 平移回零。高斯卷积为整函数，可逐项计算。对独立标准圆复高斯坐标 $\zeta$，$E|\zeta_j|^2=1$，
$$
       \sum_\beta |p_\beta|^2\beta!
        = E|P(\zeta)|^2
        \le E\exp\sum_a|\alpha_a\cdot\zeta|^2
        = \det(I-\textstyle\sum_a\alpha_a\alpha_a^\top)^{-1}\le 2 .
$$
等式用各坐标角度的 Parseval 及径向积分。中间用 $|1+z|^2e^{-2\operatorname{Re}z}\le e^{|z|^2}$，末步用迹至多 $1/2$。Cauchy 给 (2)。

## 折叠后逐项比较

暂把 $Q_s(p_0)$ 切为有限多个小格，$f$ 在每格为常向量乘 $w_0$，常向量写成 $a_j$，$|a_j|\le b$。按格号 $j$ 写 $X(w_0)=\sum R_j$，$X(w_i)=\sum L_j$，$L_j=M_i R_j$。在折叠坐标中
$$
        L_j=U_j+V_j,\qquad R_j=U_j-V_j .
$$
这里 $U,V$ 取[折叠](../mirror/fixed.md#折叠与三种符号)的第一和坐标与第二差坐标。所有格子的 $U,V$ 以及其余正源的第一色磁窗共同属于折叠正系数锥。后者只用了每枚第一色窗在左侧。明确地，任一上述变量的乘积期望非负，加入同样折叠的其它正词仍成立。该事实对任一固定窗表由格点逐项正性和矩收敛得到，不预设极限场有单点值。

在 $U_j,V_j$ 上展开
$$
        \cosh\left(g\sum L_j\right)
                            h_*\left(\sum a_j R_j\right).
$$
奇总阶为零。固定一个偶总阶 $k$ 的单项式，将系数除以 $\cosh(g\sum L_j)$ 中同一项的系数，恰得
$$
                  \prod_{a=1}^k(1+\partial_{\alpha_a})h_*(0),
$$
其中每出现一次 $U_j$ 取 $\alpha_a=a_j/g$，每出现一次 $V_j$ 取 $-a_j/g$。确实求偶总阶系数时可把双曲余弦换成正指数，随后逐次使用乘积求导。由 (2)，在
$$
                    k\le k_0:=\tfrac12(g/b)^2
$$
时，绝对系数至多是正指数系数的两倍。乘回其它正源并除以全部配分，结论保持。这一步把**有号读数本身**放在镜像正源的系数下，而不将所有原窗取绝对值后再对整张报告展开。

高阶尾在普通二阶范数下至多为 $\exp(-c_n g^{2-\omega/2})$。事实上给 $H$ 的每个齐次项（只数 $i$ 的正源及报告）作反射前的普通平方。按折叠正性可将系数全部换成绝对值，再用 (2) 后式。配分分母至少一，故该项的二阶范数至多
$$
 \begin{aligned}
 & (1+\sqrt k\,b/g)^k\frac{g^k}{k!}
     \|X(w_i)\|_{4k}^k
     \left\|\prod_{j\in I\setminus\{i\}}\cosh(gX(w_j))\right\|_4\\
 &\hspace{15mm}\le
      \exp(C_n g^{2-\omega})
          \left[C(g+b\sqrt k) k^{\theta-1}\right]^k,\qquad
                 \theta=\frac{1-\omega}{2-\omega}.
 \end{aligned}
$$
这里用体窗增压和 Hölder。对 $k>k_0\ge g^{2-\omega/2}/2$，方括号至多 $C g^{-c_\omega}$，因为
$(2-\omega/2)(1-\theta)>1$ 且 $(2-\omega/2)(1/2-\theta)>\omega/4$。求和即得。整函数的逐点展开和以上绝对二阶收敛保证截断正确。于是真正费用只剩下正源 $A_I$ 的奇投影。

记 $D=A_I-M_i A_I$。对探针的每枚实磁腿，在 $M_i$ 折叠时取系数绝对值，可用左半盒第一色、右半盒第二色中对应的一枚窗上盖。盒以该面上的 $-t_i e_1/2$ 为心，半宽 $2C+4$，各窗取常数 $2C$，记两枚窗的和为 $W$。两者都是折叠正词。低阶项在 $1-M_i$ 后只留奇数个差坐标，故
$$
 \begin{aligned}
    |E[(H-M_i H) F]|&\le 2E[D\cosh W]+O(e^{-c_n g^{2-\omega/2}}),\\
    N_\Theta(H-M_i H)&\le 2N_\Theta(D)+O(e^{-c_n g^{2-\omega/2}}).
 \end{aligned}                                                      \tag{3}
$$
第二式用 $\Theta$ 与 $M_i$ 对易且保留折叠正系数，对低阶反射平方同时比较两端。其余源和探针的指数可先按有限次展开，再由 Wick 和指数矩求和。一般有界报告权 $f$ 用上述分片平均逼近，保持 $b$ 不变，有限维有界高斯卷积在实空间连续，故固定各参数先过均方极限即可。

## 将额外一次幂移到大端

令 $T$ 为沿第一方向平移 $3d$。取第二张镜面离当前镜面 $3d$，足以覆盖所有正源及镜像。由[平行镜面 (6)](positive.md#两张平行镜面)，任一折叠正词 $J$ 满足
$$
  0\le E[D J]\le
       \operatorname{Cov}(A_I,J-T^{-1}J)
           +\operatorname{Cov}(M_i A_I,TJ-J).                       \tag{4}
$$
此处只用该恒等式的有限图证明，不用真二荷正规变化。对 $\Theta$ 取 $J=\Theta D$，将平移移回正源。由[切向位移](../mirror/window.md#位移与代价)，右端至多 $C d N_\Theta(D)$ 乘两份中心化正源在一半间隙下的反射范数。按[指数相乘 (8)](compare.md#带若干正源的单色测量)，这些范数至多 $C_n g^2s^q$。具体可将正源积的偶单项式用合并源的一枚双曲余弦上盖，因同色协方差逐单项式非负，合并后的配分只大固定倍。消去 $N_\Theta(D)$ 即够。

对 $J=\cosh W$，平移差在第 $m$ 阶有 $m$ 项，每项一腿在厚 $O(d)$ 的坐标薄片。对协方差逐项用[同色比较](../../os/cluster.md#正交方向与跨组配对)，改为全第一色。正源端以 $p=g\sum_{j\in I}w_j$ 的双曲余弦上盖，除以原配分积。此时只保留至少两条跨端链，先选出全部跨端链，如[指数相乘 (8)](compare.md#带若干正源的单色测量)。正源端的剩余腿完整求出配分 $Z(p)$。大端余腿直接按 Wick 配对。探针内部配对付 $C_C$，每条跨端链付 $C_{n,C}g s^\Delta$。含薄片时任一项均可再乘 $C d$，因为 $q<2$，固定法向高度时二点核的切向积分一致有界。按 $l$ 条跨端链和 $j$ 对大端配对求和，$m=l+2j$，归一化后至多
$$
         C_{n,C} d\sum_{l\ge2,j\ge0}
                    \frac{(l+2j)(C_{n,C}g s^\Delta)^l C_C^j}{l!j!}
              \lesssim_{n,C} d g^2 s^q .
$$
用 (3) 得 (1)。
