# 四个不同磁窗的亏损乘积界

**研究推导，待复核。** 任意有限铁磁 XY 图取零场及单位圆先验。$X,Y$ 为正交的两个实分量，$G$ 为单分量协方差。以下有限窗不等式也适用于这些有限图的自由耗尽态。对实窗 $f$ 写 $X_f=\sum_i f_i X_i$，另设
$$
 \begin{aligned}
 a(fg;hk)&=G(f,g)G(h,k)-\mathbb E[X_f X_g Y_hY_k],\\
 S(f,g;h,k)&=\tfrac12[a(fh;gk)+a(fk;gh)],\\
 d(f)&=S(f,f;f,f)=-\kappa_4(X_f)/3.
 \end{aligned}
$$
采用[两对变量的正性](../../non-gaussianity/summable/average.md#两对变量的正性)的记号。$d$ 不除以方差平方，故为四次齐次。$f,g,h,k$ 非负时，$a$ 非负由[条件符号与振幅 FKG](../../embedding/gram.md#条件符号)。固定 $h,k\ge0$，$S(\cdot,\cdot;h,k)$ 在实向量上半正定，见[四腿比较 (1)](../../continuity/cut.md#两个交叉配对)。

## 不同方向可以各自付费

任意四个非负窗有
$$
 \boxed{\quad
   0\le S(f,g;h,k)
          \le4\, [d(f)d(g)d(h)d(k)]^{1/4}.
 \quad}                                                              \tag{1}
$$
任意四个实窗 $f_1,\ldots,f_4$ 及任选四个实坐标色 $\xi_j\in\{X,Y\}$ 有
$$
      |\kappa(\xi_{1,f_1},\xi_{2,f_2},\xi_{3,f_3},\xi_{4,f_4})|
               \le 12\prod_{j=1}^4 d(|f_j|)^{1/4}.                  \tag{2}
$$

令 $c=S(f,f;g,g)=a(fg;fg)$，$\tilde c=S(f,g;f,g)$。由 $2\tilde c=c+a(ff;gg)$ 有 $c\le2\tilde c$。两次用半正定性给
$$
    \tilde c^2\le S(f,f;f,g) S(g,g;f,g)
                  \le\sqrt{d(f)d(g)}\,c.
$$
即 $c\le4\sqrt{d(f)d(g)}$，包括 $c=0$。对 $S(f,g;h,k)$ 先在第一对用 Cauchy，再在第二对用 Cauchy，所得四项都是这种 $c$，即证 (1)。同色的负四阶累积量是三种 $S$ 的和，异色非零情形的负累积量是其中两项之和减第三项。对有号窗先将各 $S$ 逐项放大至绝对窗，得到 (2)。

更一般地，每个固定 $m\ge2$ 有
$$
        |\kappa(\xi_{1,f_1},\ldots,\xi_{2m,f_{2m}})|
                   \le C_m\prod_{j=1}^{2m}d(|f_j|)^{1/4}.            \tag{3}
$$
事实上由 [Lee–Yang 六阶证明](../../non-gaussianity/summable/average.md#六阶)中同一有限零点乘积与极化，全部 $|f_j|\le F$ 时上界为 $C_m d(F)^{m/2}$。在该证明中把根参数三次和换为 $m$ 次和即可，使用 $\sum\lambda^m\le(\sum\lambda^2)^{m/2}$。给定 $\epsilon>0$，取
$$
       F=\sum_j |f_j|/(d(|f_j|)+\epsilon)^{1/4}.
$$
由 (1) 展开四项，$d(F)\le4(2m)^4$。对分别除去相同单位的各腿用公共窗上界，乘回后送 $\epsilon\downarrow0$ 即得 (3)。

## 两组可能碰撞的腿

现在用三维最近邻零场自由 XY、$\beta_\chi$。记
$$
  f_r=\mathbf1_{Q_r}/|Q_r|,\qquad
  A_r=G(f_r,f_r)\asymp X_r/r^3,\quad D_r=d(f_r)/A_r^2 ,
$$
$X_r$ 是普通点积的盒和。由滑动红外及位置比较，$A_r,D_r$ 各自在固定倍率上可比。对 $d(f_r)$，一面用逐项非负性，另一面将大盒分成有界个小盒并用 (1)。特别 $D_r$ 正，因为单格的四阶亏损严格正。

用 $R$ 作单位，带帽表示单分量场再除以 $\sqrt{A_R}$。令 $\mathcal D(i,j,k,l)=-\kappa(\widehat X_i,\widehat X_j,\widehat X_k,\widehat X_l)$。取四个格点独立等权于 $Q_R$。任取 $1\le r,s\le R$，有
$$
 \boxed{\quad
  \mathbb E_{\rm pos}\!\left[
     \mathbf1_{\{|i-j|\le r,\ |k-l|\le s\}}\mathcal D(i,j,k,l)
                  \right]\lesssim
      \frac{X_r X_s}{X_R^2}\sqrt{D_r D_s}.
 \quad}                                                             \tag{4}
$$
距离均用最大范数。事实上按 $r$ 格胞给 $i$ 分组，$i,j$ 同在其三倍盒，类似地给 $k,l$ 用 $s$ 格胞。用逐项非负及 (1)，每对格胞付至多
$C(r/R)^6(s/R)^6 A_rA_s\sqrt{D_rD_s}/A_R^2$，乘至多 $C(R/r)^3(R/s)^3$ 个格胞对即得。只限一处碰撞时另一处可用 $2R$。

设
$$
        B_r=r^{-3}X_r^2\sqrt{D_r},\qquad
        B_l/B_R\le C_0(l/R)^\epsilon\quad(1\le l\le R).             \tag{5}
$$
则双边加权的四阶亏损有一致的近点控制
$$
 \boxed{\quad
   \mathbb E_{\rm pos}\!\left[
      \mathbf1_{\{|i-j|\le r,\ |k-l|\le s\}}
        \widehat G_{ij}\widehat G_{kl}\,\mathcal D(i,j,k,l)
                 \right]\lesssim D_R (rs/R^2)^\epsilon.
 \quad}                                                             \tag{6}
$$
每对距离各分二进壳，零距离放在最小壳。壳上界 $a,b$ 时，两个 $\widehat G$ 至多付 $C A_a A_b/A_R^2$。乘 (4) 正好是 $C D_R B_a B_b/B_R^2$，再作两次几何求和。这没有要求已经取得普通二点平方和的全部过去控制。若少一条 $\widehat G$，或改用 $1+\widehat G$，因 $A_R\lesssim A_a,A_b$，同样成立。实际色表任取，或在四点亏损外取绝对值，由三种指定配对各自非负，其绝对值仍由同色上界控制。

## 此类纪录有正下密度

有固定 $\epsilon>0$，使满足 (5) 的二进指标有正下密度。事实上，[非高斯且全部过去超一次增长 (1)](record.md)给出正下密度的 $j$，在 $R=2^j$ 同时有 $D_R\gtrsim1$ 和
$X_l/X_R\lesssim(l/R)^{1+\eta}$ 对全部 $1\le l\le R$。这两种单色和圆周亏损只差正常数，由内部旋转计算。再用[普通绝对下界 (4)](../drift/record.md#在所有超一次增长的纪录上)，这些 $j$ 都有
$$
               B_R\gtrsim R^{\delta\eta}
$$
对某个固定 $\delta>0$ 成立。故任一充分大的 $n$，在 $[c n,n]$ 取到上述 $j$，从而 $\max_{i\le n}\log_2 B_{2^i}\ge c\delta\eta n-O(1)$。取 $0<\epsilon<c\delta\eta/2$，对 $\log_2 B_{2^i}-\epsilon i$ 的过去最大值计数。每次增幅有统一常数上界，故严格刷新次数有正下密度。这些末端都满足 (5)，整数用固定倍率比较补齐。

定义 (5) 的用意在于控制按亏损本身定标的四点读数。它不单独给出同一列上 $D_R$ 的正下界，也没有将 $\sqrt{D_r}$ 从历史量中删去。
