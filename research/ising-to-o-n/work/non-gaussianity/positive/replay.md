# 用一次可以失败的辅助观测控制全部方向矩

**研究推导，待复核。** 这里给出[长段观测](active.md)向 $1<\rho<3/2$ 推广时的一种条件输入。若在给定实际历史以后，能用最大相关小的一份新观测，以高概率取得所有所需坐标的确定剂量，则删去少量原始样本后，全部阶数的 Appell 方向矩都在自然单位内。不要求失效率随次数指数下降。对同一份历史只作一次筛选，筛选事件不读新观测的噪声。尚需证明相应的观测能够完成。

## 筛选和结论

设 $D$ 是原始资料，$X=X(D)$ 是有限维有界实向量，$Y$ 是辅助实验所得的资料。以下均可在预先给定的历史下使用。假设任意关于 $D$ 的平方可积实函数 $F$ 均满足
$$
       \operatorname{Var}(\mathbb E[F\mid Y])
                         \le \delta\operatorname{Var} F .
$$
在同一空间给出
$$
                      V=\sqrt t\, X+Z,\qquad t>0 ,
$$
其中标准高斯向量 $Z$ 与 $D$ 独立，允许 $Z$ 与 $Y$ 的其余部分有关。要求有 $Y$ 中可见的失败事件 $A$，使 $\mathbf1_{A^c}V$ 也在 $Y$ 中可见。置
$$
         \gamma=1/32,\qquad
         \delta\le\gamma/4,\qquad
                  \varepsilon=\Pr(A)\le \gamma^3/16 .
$$

存在只由 $D$ 决定的事件 $G$，$\Pr(G^c)\le2\varepsilon/\gamma$，使下述各式同时成立。写 $E_G$ 为限制到 $G$ 后归一的期望，定义
$$
   \mathcal A_j(X)=
      \left.\nabla_z^{\otimes j}
             \frac{\exp(z\cdot X)}{E_G\exp(z\cdot X)}\right|_{z=0},
       \qquad \Gamma_{r,s}=E_G[\mathcal A_r(X)\mathcal A_s(X)^*].
$$
张量积取通常欧氏内积，$*$ 为转置，$\mathcal A_0=1$。对任意整数 $j,r,s\ge0$，
$$
 \boxed{\qquad
    \sup_{\|T\|_{\rm HS}=1}\|\langle T,\mathcal A_j(X)\rangle\|_{2,G}
        \le j!\, t^{-j/2},\qquad
    \|\Gamma_{r,s}\|_{\rm op}\le r!s!\,t^{-(r+s)/2}.
       \qquad}                                                       \tag{1}
$$
此外，令 $K_{r+s}$ 为 $X$ 在 $G$ 下的累积量张量，按任意 $r$ 枚标签对其余 $s$ 枚标签展开为矩阵。若 $r,s\ge1$，
$$
           \|K_{r+s}\|_{\rm op}
                    \le 2^{r+s}r!s!\,t^{-(r+s)/2} .                  \tag{2}
$$
这两式与 $X$ 的坐标数及原来的有界常数无关。

## 让限制后的观测仍有小的最大相关

在原律取
$$
   K f= \mathbb E[\mathbb E[f(D)\mid Y]\mid D],
       \qquad
   B_0=\{\Pr(A\mid D)>\gamma\},\qquad
   B_{m+1}=B_0\cup\{K\mathbf1_{B_m}>\gamma\}.
$$
这是递增的事件列。$K$ 在中心化二阶空间的算子范数至多为 $\delta$，因为它是所给条件期望算子与其伴随的乘积。记 $p_m=\Pr(B_m)$，则
$$
      p_0\le\varepsilon/\gamma,\qquad
      p_{m+1}\le p_0+\gamma^{-2}\big(p_m^2+\delta^2 p_m\big).
$$
若 $p_m\le2p_0$，有 $p_m\le\gamma^2/8$，右边不超过 $p_0+3p_m/16$，故归纳得到全部 $p_m\le2p_0$。取 $B=\bigcup_m B_m,\ G=B^c$。在 $G$ 上同时有
$$
            \Pr(A\mid D)\le\gamma,\qquad
                 K\mathbf1_B\le\gamma .                             \tag{3}
$$

对 $E_G F=0$ 的实函数 $F(D)$，记 $p(Y)=\Pr(G\mid Y)$。有
$$
 \Pr(G)\, E_G\big|E_G[F\mid Y]\big|^2
     =\mathbb E\frac{|\mathbb E[\mathbf1_G F\mid Y]|^2}{p(Y)}
     \le (2\delta+2\gamma)\Pr(G)\, E_G F^2 .                        \tag{4}
$$
分母为零时取零。在 $p\ge1/2$ 上，分子中的函数 $\mathbf1_G F$ 在原律中心化，可直接用原来的方差界。在 $p<1/2$ 上，条件 Cauchy 以后至多付
$$
   \mathbb E[\mathbf1_G F^2\mathbf1_{\{p<1/2\}}]
       \le 2\mathbb E[\mathbf1_G F^2 K\mathbf1_B]
       \le 2\gamma\Pr(G)\, E_G F^2 .
$$
这里用的是 (3) 第二条。所选事件出自可数次条件期望，因而在带有初始历史时可以用联合可测的版本。

## 高斯噪声的正交展开

设 $F(D)$ 在 $G$ 下中心化，$U=U(V)$ 平方可积。由 (3) 第一条，
$E_G[F^2\mathbf1_A]\le\gamma E_G F^2$。在成功处 $\mathbf1_{A^c}U$ 可见，故由 (4) 及 Cauchy，
$$
    |E_G[F U]|
       \le \theta\|F\|_{2,G}\|U\|_{2,G},\qquad
             \theta=\sqrt{2\delta+2\gamma}+\sqrt\gamma<1/2 .        \tag{5}
$$
特别，在成功和失败两部分均可付 $U$ 本身的二阶范数。

用 $\mathcal A_j^V$ 记 $V$ 在 $G$ 下的 Appell 张量。由于 $G$ 只用 $D$，在 $G$ 下 $Z$ 仍是独立高斯。以 $\mathcal H_k(Z)$ 表生成函数 $\exp(z\cdot Z-|z|^2/2)$ 在零点的 $k$ 阶导数，故
$$
     t^{-j/2}\mathcal A_j^V(V)
        =\sum_{r=0}^j \binom jr t^{-(j-r)/2}
                \operatorname{Sym}\big(\mathcal A_r(X)
                                      \otimes\mathcal H_{j-r}(Z)\big).
$$
取 $j\ge1$ 和任一对称单位张量 $T$，令
$$
       F=\langle T,\mathcal A_j(X)\rangle,\qquad
       U=t^{-j/2}\langle T,\mathcal A_j^V(V)\rangle .
$$
给定 $D$ 有 $E_G[U\mid D]=F$。记 $L_j=\|\Gamma_{j,j}\|_{\rm op}$，$L_0=1$。各噪声阶数正交，$k$ 阶 Hermite 张量的二阶矩在对称子空间上为 $k!$ 倍恒等，直接由两个生成函数的乘积均值 $e^{z\cdot w}$ 可得。因此
$$
     E_G U^2\le E_G F^2+
            \sum_{r<j}\binom jr^2 t^{-(j-r)}(j-r)! L_r .
$$
将 $E_G[F U]=E_G F^2$ 代入 (5)，平方后消去 $E_G F^2$，取上确界。因只需检验对称张量，置 $a_j=t^jL_j/(j!)^2$，得到
$$
        a_j\le\frac{\theta^2}{1-\theta^2}
                      \sum_{r<j}\frac{a_r}{(j-r)!}.
$$
$a_0=1$ 且 $(\mathrm e-1)/3<1$，故 $a_j\le1$。这就是 (1) 第一式，第二式由 Cauchy 即得。

## 跨两组的累积量

设 $M(z)=E_G\exp(z\cdot X)$，将
$$
                       B(z,w)=\frac{M(z+w)}{M(z)M(w)}
$$
看成形式幂级数。$(r,s)$ 阶导数是 $\Gamma_{r,s}$，$\log B$ 的混合导数给跨两组的 $K_{r+s}$。展开 $\log(1+(B-1))$。第 $l$ 次方中给两组分到各因子的次数依次为 $r_i,s_i\ge1$，和分别为 $r,s$。各因子按张量积相乘，再在两组内分别对称化，算子范数只减。用 (1) 以后，阶乘恰好与 Leibniz 展开的分母相消。因此
$$
   \|K_{r+s}\|_{\rm op}
       \le r!s!\,t^{-(r+s)/2}
          \sum_{l=1}^{\min(r,s)}
               \frac1l\binom{r-1}{l-1}\binom{s-1}{l-1}
       \le 2^{r+s}r!s!\,t^{-(r+s)/2}.
$$

## 薄层上的用法和限制

取 $Y_R=R^3 b_R^2$，$e=3-2\rho>0$，$N_0=R/W$，$D$ 为给定实际历史以后尚待抽样的原图资料。在宽 $W$ 的一层上，取确定正交投影 $P$，用正交标架写
$$
              X=Pq/\sqrt{Y_R N_0^{-e}},\qquad
              Q=Pq/\sqrt{Y_R}=N_0^{-e/2}X .
$$
譬如 $P$ 是[粗格的多项式投影](../slow/fine.md#设置和结论)。设其秩至多 $N_0^a$，$a$ 固定。假设某辅助实验满足上面的条件，$t=N_0^{-\xi}$，$0<\xi<e$。记 $\zeta=(e-\xi)/2$。将 (1)、(2) 用在 $Q$，并按矩阵的秩从算子范数转到 Schatten 范数。对 $m\ge2$ 以及 $r,s\ge1$ 有
$$
 \begin{aligned}
       \|K_m(Q)\|_{\rm HS}
           &\le 2^m(m-1)!\,N_0^{a/2-\zeta m},\\
       \|K_{r+s}(Q)\|_{S_p}+\|\Gamma_{r,s}(Q)\|_{S_p}
           &\le 2^{r+s+1}r!s!\,N_0^{a\min(r,s)/p-\zeta(r+s)} .
 \end{aligned}                                                       \tag{6}
$$
首行只把一枚标签放在左边。故 $m\ge a/\zeta$ 时首行的幂至多 $-\zeta m/2$，$p\ge a/\zeta$ 时第二行的幂至多 $-\zeta(r+s)/2$。

具体地，取整数 $m_0\ge\max(2,a/\zeta)$，在 $G$ 下只校正至 $m_0-1$ 阶，设
$$
        L(z)=\log E_G e^{z\cdot Q},\quad
        W_j(Q)=\left.\nabla_z^{\otimes j}
                   e^{z\cdot Q-L_{<m_0}(z)}\right|_{z=0}.
$$
有
$$
   \sup_{\|T\|_{\rm HS}=1}
         \|\langle T,W_j(Q)\rangle\|_{2,G}
            \le C^j j! N_0^{-\zeta j/2}.                            \tag{7}
$$
确实把完整 Appell 生成函数乘上 $e^{L_{\ge m_0}}$。后一因子的第 $k$ 阶导数在 Hilbert–Schmidt 范数下除以 $k!$，由 (6) 首行至多是单变量幂级数
$\exp\big(\sum_{m\ge m_0}(2 N_0^{-\zeta/2}z)^m\big)$ 的第 $k$ 次系数。代入 $z=N_0^{\zeta/2}/4$ 即得几何界。对给定单位张量先收缩这枚确定性因子，再用 (1) 第一式及 Leibniz 展开，得到 (7)。该二阶矩上界还允许把 $G$ 换为更小的权 $0\le h\le\mathbf1_G$ 后对原律积分，校正仍取 $G$ 的。

一份足够的实验是从当前后验开始，另行以原信号 $q$ 作独立逐点布朗观测，到某个停时为止。若成功时所有所需位置已经取得精度
$N_0^{e-\xi}/Y_R$，则在各自的精度参数中读出截至该固定精度的报告，作正交投影即可得到 $V$。即使发生失败，也可在原来的独立噪声上继续到该精度以定义 $V$。这里可用独立的每点布朗路径，按可预测规则逐段决定各点读取长度。若停前满足[顺序时钟 (1)](../discovery/tilt/clock.md#伴随估计)，且该页的 $u\le\delta$，则满足本页的方差假设。

本页仍要求**同一事件**上读齐全部所需坐标。各固定位置的失败率分别很小，尚不足以代入。此外 (6) 对 $Q$ 的累积量使用了秩界，(7) 的校正阶数随 $a/e$ 增长。把这些静态界用于[当前的矩阵递进](controller.md)还需处理其它频率、校正的变化、多个筛选事件及更高的 Schatten 指数。
