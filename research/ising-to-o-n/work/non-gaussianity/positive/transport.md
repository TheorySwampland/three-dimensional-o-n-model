# 同时报告中只除去前三阶的矩递进

**研究推导，待复核。** 在[累积量的动态估计](flow.md)中，改用只除去当前对数矩母函数前三阶的系数。这样各级之间只须用二、三、四阶的核，给定最高阶平方积分以后，门槛里允许出现阶乘的平方根。最后一节将同一递进用于有标记的读数。以下只处理同时报告，尚须估计相应的最高阶输入。

## 只除去前三阶

用[有限维报告](flow.md#有限维递进)中的有界信号 $Q$，$0\le s\le1$，$0\le\lambda_i(s)\le1$，给定初始资料后观察。用 $K_j$ 记当前条件累积量，$F$ 为任一原图有界实读数。写
$$
  V(z)=\log E_s e^{z\cdot Q},\quad
  T(z)=\sum_{j=1}^3 K_j:z^{\otimes j}/j!,\quad
  G_F(z)=e^{-T(z)}E_s[F e^{z\cdot Q}],\quad
  B_j(F)=\left.\nabla^{\otimes j}G_F(z)\right|_{z=0}.
$$
用 $B_j=B_j(1)$。特别 $B_0=1$，$B_1=B_2=B_3=0$，$B_4=K_4$。以下只在形式级数上计算。定义
$$
     U_{j,i}(z)=\frac1{j!}K_{j+1}(i,\cdot):z^{\otimes j},
       \qquad U=U_1+U_2+U_3,\qquad
       A\cdot_\lambda B=\sum_i\lambda_i A_i B_i .
$$
若 $W_i$ 是报告创新，则
$$
 \boxed{\begin{aligned}
       dG_F={}&\sum_i\sqrt{\lambda_i}
                   (\partial_iG_F-U_{3,i}G_F)\,dW_i\\
          &+\left[-U\cdot_\lambda\nabla G_F
                +\tfrac12 (U_3\cdot_\lambda U_3
                          -U_2\cdot_\lambda U_2)G_F\right]ds .
 \end{aligned}}                                                     \tag{1}
$$

确实 $u(z)=\nabla V(z)-E_s Q$ 给出 $dV$ 的噪声系数 $\sqrt{\lambda_i}u_i$ 及漂移 $-u\cdot_\lambda u/2$。截到三阶，所得噪声用 $U$，负两倍漂移为 $U_1\cdot_\lambda U_1+2U_1\cdot_\lambda U_2$。另一方面，$E_s[F e^{z\cdot Q}]$ 的噪声除以 $e^T$ 并去掉 $\sqrt\lambda$ 后，等于 $\nabla G_F+(U_1+U_2)G_F$。相乘并计入二次协变差即得 (1)。特别漂移中所有含一份 $U_1$ 而没有 $\nabla G_F$ 的项消去。

## 统一估计

取固定参数
$$
       0<d_2<d_3<d_4<2d_3,\qquad
       h=\min(d_2,d_3-d_2,d_4-d_3,2d_3-d_4).
$$
令 $n$ 充分大，
$$
    0<\kappa<\min(1,h/100),\qquad 0<\gamma<\kappa/100,\qquad
                u=n^{-\gamma},\qquad 6\le L\le n^\kappa .
$$
用 $S_4$ 表单槽对其余槽的四阶 Schatten 范数。设初始资料合格的条件为
$$
 \begin{aligned}
    &\|K_2(0)\|_{S_4}\le n^{-d_2}/4,\qquad
                  \|K_3(0)\|_{S_4}\le n^{-d_3}/4,\\
    &\sum_{j=4}^L\frac{\|B_j(0)\|_{\rm HS}^2}{j!\,u^{2j}}
                       \le n^{-2d_4-h/4}.
 \end{aligned}                                                      \tag{2}
$$
再给一个外部停时 $\sigma\le1$。对最高阶只要求
$$
             \int_0^\sigma
               \frac{\sum_i\lambda_i
                    \|B_{L+1}(s;i,\cdot)\|_{\rm HS}^2}
                      {L!\,u^{2L}}\,ds
                         \le n^{-2d_4-h/4}.
                                                                    \tag{3}
$$

则对每一份合格初始资料，除给定资料后的概率 $O_P(n^{-P})$ 以外，若 (3) 成立，就同时有
$$
 \boxed{\quad
   \begin{aligned}
       &\|K_j(s)\|_{S_4}\le n^{-d_j}\qquad (j=2,3),\\
       &\|B_j(s)\|_{\rm HS}
                \le n^{-d_4}\sqrt{j!}\,(2u)^j\qquad(4\le j\le L),
              \qquad 0\le s\le\sigma .
   \end{aligned}
    \quad}                                                         \tag{4}
$$
$P$ 可任意预先给定。允许 (3) 只在 (4) 触及门槛以前检验，下面将给出稍强的一份联合门槛。这里不在随机事件 (3) 上另作条件化。

### 一个向量鞅估计

令 $Z\ge0$ 连续且
$$
        dZ\le(-D+f)\,ds+dM,\qquad
        d[M]\le C Z(\varepsilon D+f)\,ds,\qquad D,f\ge0 .
$$
当 $\varepsilon$ 充分小，可依赖 $p\ge2$，有
$$
      \|\sup_s Z\|_p+\left\|\int D\,ds\right\|_p
           \le C_p\left(\|Z(0)\|_p+\left\|\int f\,ds\right\|_p\right).
                                                                    \tag{5}
$$
确实左侧两项分别受 $Z(0)+\int f+\sup|M|$ 的 $p$ 阶范数控制。对 $M$ 用鞅平方函数估计及 Cauchy，所得界是 $C_p\|\sup Z\|_p^{1/2}\|\int(\varepsilon D+f)\|_p^{1/2}$，分开后吸收即可。可以先停在所有量有界的情形。

### 各级的权重

以下设
$$
    \eta=n^{-\gamma/2},\qquad
       u\le r_0\le\eta,\qquad r(s)=r_0 e^{\eta s},\qquad
           X_j=\frac{B_j(F)}{\sqrt{j!}\,r(s)^j}.
$$
同时考虑两种范围。第一种为 $F=1$、$4\le j\le L$，第二种为一般 $F$、$0\le j\le l$，$1\le l\le L$。都用 $l$ 记末级，用 $j_0$ 记首级。置
$$
      Z=\sum_{j=j_0}^l\|X_j\|_{\rm HS}^2,\quad
      D=\eta \sum_{j=j_0}^l j\|X_j\|_{\rm HS}^2,\quad
      H=\frac{\sum_i\lambda_i\|B_{l+1}(F;i,\cdot)\|_{\rm HS}^2}
                       {l!\,r(s)^{2l}} .
$$
在 (4) 的二、三阶条件及 $\|K_4\|_{\rm HS}\le n^{-d_4}$ 以前，(1) 给出
$$
 \begin{aligned}
           dZ&\le(-D+f)\,ds+dM,\\
           d[M]&\le C Z(\eta D+f)\,ds,\qquad
           f=C\left[H+
                    n^{-2d_4-h}\mathbf1_{\{j_0=4\}}
                       +n^{-h/2}Z\right].
 \end{aligned}                                                     \tag{6}
$$
常数不依赖维数。下面逐项验证。

权重的时间微分在 $dZ$ 中恰给 $-2D$。第 $j<l$ 级向上一次的噪声，平方和至多
$$
                        (j+1)r(s)^2 \|X_{j+1}\|_{\rm HS}^2.
$$
故这批噪声系数的总平方和至多 $4\eta D$，最上一级另付 $H$。

来自 $U_3G_F$ 的噪声，归一后第 $j$ 级的 Hilbert–Schmidt 范数连同噪声指标至多
$$
                 C j^{3/2}u^{-3}
                        \|K_4\|_{\rm HS}\|X_{j-3}\|_{\rm HS}.
$$
负指标作零。$j_0=4$ 时不出现来自 $X_0$ 的这类噪声，因 $j=3$ 不计入。故此部分总平方和至多 $C l^3u^{-6}n^{-2d_4}Z$。用 Cauchy 得 $d[M]$ 的上界。

对 $U_b\cdot_\lambda\nabla G_F$，$b=1,2,3$，每项归一后的范数至多
$$
            C j^{(b+1)/2}u^{1-b}n^{-d_{b+1}}
                            \|X_{j+1-b}\|_{\rm HS}.
$$
这是用 $\binom jb$、两级阶乘平方根之比和单槽对其余槽的算子界。对 $U_b\cdot_\lambda U_b$，$b=2,3$，用两个四阶 Schatten 范数的收缩，所得项至多
$$
              C j^{b} u^{-2b}n^{-2d_{b+1}}
                              \|X_{j-2b}\|_{\rm HS}.
$$
取与 $X_j$ 的内积并求和。只要使用的下标不小于 $j_0$，这些项都由 $C n^{-h/2}Z$ 支付。$j_0=4$ 时还须计入 $j=2b$ 上的常数项，因 $X_0=1$。后两项的范数至多 $C u^{-6}n^{-2d_3}\le n^{-d_4-3h/4}$，与 $\|X_j\|_{\rm HS}$ 相乘用 Young 即得 (6)。在 (5) 中吸收 $C n^{-h/2}Z$ 的积分，遂有
$$
       \|\sup_s Z\|_p
          \lesssim_p \|Z(0)\|_p+
           \left\|\int H\,ds\right\|_p+
                         n^{-2d_4-h}\mathbf1_{\{j_0=4\}}.
                                                                    \tag{7}
$$
这里及下文所有量都可在给定门槛以前停止。

### 初始条件和最高阶以外

对 $F=1$ 用 $r_0=u$。在 $Z$ 首次达到 $n^{-2d_4}$、$K_2,K_3$ 首次碰到 (4) 的门槛或 (3) 的积分首次达到右侧两倍时停止，并且不超过 $\sigma$。令 $\tau$ 表此停时。在此以前
$$
                  \|K_4\|_{\rm HS}\le \sqrt{4!}(2u)^4 n^{-d_4}
                                            \le n^{-d_4}.
$$
于是 (2)、(7) 给出 $\|\sup_{s\le\tau}Z\|_p\lesssim_p n^{-2d_4-h/4}$，$Z$ 碰到门槛的概率可小于任意预定负幂。

对 $K_3$ 用[累积量微分 (3)](flow.md#累积量的微分)。创新总平方和至多 $n^{-2d_4}$，漂移的 Hilbert–Schmidt 范数至多 $C n^{-d_2-d_3}$。故变化量的极大值在任意固定阶的矩范数至多为 $C_p(n^{-d_4}+n^{-d_2-d_3})$。对 $K_2$，同页的[四阶迹估计 (5)](flow.md#二阶的随机积分)给创新极大值在 $S_4$ 意义的 $p$ 阶范数至多 $C_p n^{-d_3}$，漂移只付 $n^{-2d_2}$。两者都可取足够高的固定矩作 Markov。从而在 (3) 成立的轨迹中，除概率 $O_P(n^{-P})$ 外，达到 $\sigma$ 时仍未越过任何门槛。这证明了 (4)。

作为量级的例子，若 $L\asymp n^\kappa$，则 $\|B_{L+1}\|_{\rm HS}\le L^{(L+1)/3}$ 的一致界在停止以前足以推出 (3)。确实 $L!\ge(L/{\rm e})^L$，$u^{-2L}=n^{2\gamma L}$，且 $2\gamma<\kappa/3$。这里没有将同样大小的估计要求于各个低阶。

## 对有标记的读数

在一份当前后验中，定义
$$
         W_j(Q)=\left.\nabla^{\otimes j}
                             \exp(z\cdot Q-T(z))\right|_{z=0}.
$$
在上述公共停时以前，对于 $0\le 2j\le L$，有
$$
       \boxed{\quad
        \|E_s[W_j(Q)W_j(Q)^{\mathsf T}]\|_{\rm op}
                       \le C^j j!\,u^{2j},
          \qquad
        \|B_j(F)\|_{\rm HS}^2
                       \le E_s[F^2]\, C^j j!\,u^{2j}.
          \quad}                                                   \tag{8}
$$
第一项的生成函数为
$$
       G_1(z+w)\exp[T(z+w)-T(z)-T(w)] .
$$
校正指数中只余跨两侧的二、三阶块。对 $z,w$ 各求 $j$ 次导。落在 $G_1$ 上的 $r$ 枚标签由 $\sqrt{r!}(2u)^r$ 支付，哪怕只取一侧的标签也可以。落在校正上、共 $b=2j-r$ 枚标签的部分，按拆分后的矩阵张量积，算子范数至多为 $n^{-h b/3}$。选择及分拆至多 $(2j)^{2b}$，因此按 $b$ 相加后至多 $2\sqrt{(2j)!}(2u)^{2j}$ 于 $j>0$。这给第一项。对任意单位表用 Cauchy 即得第二项。

### 初始正交性足够的范围

令 $m\asymp n^\beta$ 为偶数，$0<\beta<\gamma/100$，$L\asymp n^\kappa$。给定初始资料以后，考虑至多 $(C n^2)^m$ 个读数 $F$，共用一份非负上界 $F_*$，满足
$$
     |F|\le F_*,
     \qquad E_0 F_*^2\le n^{\gamma m/20},\qquad
     \|B_j(0;F)\|_{\rm HS}\le n^{-m}\qquad(0\le j<m/2).
                                                                    \tag{9}
$$
对以上初始资料及满足 (2) 的情形，除给定资料后的概率 $O_P(n^{-P})$ 外，在 (3) 成立时同时有
$$
         \boxed{\qquad
               \sup_{s\le\sigma}|E_s F|\le n^{-\gamma m/12}
                       \qquad \text{对全部读数}.
               \qquad}                                              \tag{10}
$$

再在 $E_s F_*^2$ 首次达到 $n^{\gamma m/10}$ 时停。由 Doob，此项概率至多 $n^{-\gamma m/20}$。取 $l=\lfloor L/2\rfloor-1$，用 $j_0=0$ 及 $r_0=\eta$ 的 (7)。在初始时 $j<m/2$ 的部分用 (9)，其余用 (8)，得
$$
       Z(0)\le 2 n^{-2m+\gamma m/2}
           +n^{\gamma m/20}\sum_{j\ge m/2}(C n^{-\gamma})^j
                        \le n^{-\gamma m/3}.
$$
对 $H$ 用 (8) 的 $j=l+1$，得
$$
            H\le n^{\gamma m/10} C^{l+1}(l+1)
                             u^2 n^{-\gamma l}\le n^{-\gamma m}.
$$
于是 (7) 给出 $E_0(\sup_s |E_s F|^{2p})\le C_p n^{-p\gamma m/3}$ 于停止以前。取充分大的固定 $p$，在 $n^{-\gamma m/12}$ 处作 Markov，再对所有读数求和便得 (10)。

例如对[稀疏的互异线性表](sample.md#线性读数)，取 $F_*=\max_i |T_i|^m$。固定格距时它有界，且以单窗矩和全体至多 $C n^2$ 个窗的最大值估计，$\mathbb E F_*^2\le (C m)^{2m}$。因而 (9) 的第二项只须去掉指数小的初始概率。对第三项，设处在[初始正交性](orthogonal.md#设定及初始界)的几何下，计数 $m$ 改为此处较小的幂。该证明只需总标签数至多 $n$，稀疏位置数足以选择 $m$ 项，及 $m$ 为某一固定正幂。按其[最后的换中心](orthogonal.md#随初始资料改变中心)，可使
$$
      \left\|\left.\nabla^j
                \frac{E_0(F e^{z\cdot Q})}{E_0 e^{z\cdot Q}}
                                    \right|_{z=0}\right\|_{\rm HS}
                        \le n^{-2m}\qquad(j<m/2)
$$
同时成立。再乘 $G_1(z)$ 在初始的级数。其各个 $j<m/2$ 的导数由 (2) 及 $B_0=1,B_1=B_2=B_3=0$ 上控，故连同二项系数的和，仍得到 (9)。这里的最高阶输入只涉及报告位置的 $B_{L+1}$，未使用任何带 $F$ 的最高阶假设。
