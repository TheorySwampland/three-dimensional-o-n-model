# 常数源态的两张实球面

**研究推导，待复核。** 固定三维最近邻自由 XY 在 $\beta_\chi$ 的一份伸缩不动磁聚点，以及[常数源态](../hitting/hemisphere.md) $\xi_T$，$m=T^{1/(3-\Delta)}$，$T\ge1$。在[实源的 de Sitter 表示](../fixed/desitter.md#结论)中采用[两次反向推进](../pairsector/boost.md#两张斜面)的方法。两次加入之间直接放进第二张面的负半框，无须在有源网中构造光面切口的精确对偶。

## 结论

取时零球面坐标 $(n_0,x,z)$，在 $n_0>0$ 的固定小图内作一切改动。记 $H=\{z<0\}$ 为整只半球，$0<R\le c_0$，$0<h\le c_1 R$，$c_0,c_1$ 为充分小的绝对常数。$A,B$ 在 $|z|<h$ 内，沿 $x$ 方向有间隔至少 $R$，其中 $A$ 的投影在一段长 $d$ 的区间内，$B$ 的投影在该区间的 $R$ 邻域以外。令
$$
                  D=H\setminus(\overline A\cup\overline B).
$$
则完整物理网有
$$
   \boxed{\qquad
      \delta_D^{\xi_T}(A:B)
               \le C_\epsilon m^\epsilon(1+d/R)
                         (h/R)^2 \log(eR/h^2).
          \qquad}                                                   \tag{1}
$$
可将任一端中任意部分移入给定或舍去。以下用有限圆线片，取开内部。需要时先按宽度 $2h$ 的整带盖住两端，添回原来已给定的部分即可。水平边和竖截线在本图中都是球面圆弧。

## 一只球面上的薄口

在群像面 $\Sigma_g$ 用其固有球面坐标。取沿一条大圆的框 $F$，$I$ 为长 $d$ 的经度区间，框的经度距 $I$ 小于 $r$，法向高度绝对值小于 $r$。记 $D_*,K_*$ 是底线两侧的半框，$X_*$ 是 $K_*$ 内经度距 $I$ 小于 $r/100$、法向高度至多 $s\le c r$ 的片。用
$$
      c(M,N;Y)=\sup_{\Phi:M_k\to Y}
                       [I_{\xi_T}(\Phi:N)-I_{\xi_T}(\Phi:M)] .
$$
若 $D_*\subset M$，$M\vee Y\subset K_*'$，$Y$ 与 $M$ 对易，则
$$
           c(M,M\vee X_*;Y)
             \le C_\epsilon m^\epsilon(1+d/r)(s/r)\log(e/s).
                                                                    \tag{2}
$$
这里开片也指其代数，撇号在代数上指对易子。由[两侧交换及包含单调性](../pairsector/boost.md#长平顶的薄口)左侧至多 $c(D_*,K_*';X_*)$。半框的对偶和去缝给 $K_*'=D_*\vee\mathcal R(F^c)$，故[大圆上加长的薄口 (3)](shoulder.md#沿大圆加长)及群作用保持态即给 (2)。将 $I$ 加长 $r/100$，再减小 $r$ 的固定比例，保持同一上盖。

## 两次取因果影

取 de Sitter 双曲面在环境线性空间中的坐标 $(n_0,x,q,v)$，
$$
          q=y_z-u,\quad v=y_z+u,\qquad n_0^2+x^2+qv=1 .
$$
时零面 $\Sigma$ 上 $q=v=z$。两点因果相关当且仅当差向量的平方
$$
                   (\Delta n_0)^2+(\Delta x)^2+\Delta q\,\Delta v
$$
非正。确实在[共形时间坐标](../fixed/desitter.md#结论)中等价于两方向的球面距离不超过两时刻差的绝对值。

取 $C_0$ 固定充分大，$\lambda=C_0h/R,\ H_0=4h$，$c_1$ 充分小使 $\lambda<1/100$。以 $(N,x,w)$ 表 $N^2+x^2+w^2=1$ 的原球坐标。取两张面
$$
 \begin{array}{c|ccc}
         & q & n_0 & v\\ \hline
    \Sigma_1 & \lambda w & N & w/\lambda\\
    \Sigma_2 & w/\lambda & N-H_0q/2
                        &\lambda w+H_0N-H_0^2q/4 .
 \end{array}                                                       \tag{3}
$$
$x$ 不变。第一张是大圆推进，第二张是相反推进后再施保持 $q$ 的零方向转动。后一线性变换用 $N-H_0q/2$ 和 $v+H_0N-H_0^2q/4$ 替换 $N,v$，保留 $N^2+qv$ 且与恒等连通。两张面均为实源群像面。

取 $r_1=R/8$，$r_2=r_1/1000$。各面的大圆经度 $\alpha$ 满足 $(N,x)=\sqrt{1-w^2}(\cos\alpha,\sin\alpha)$。在原面取 $I$ 为覆盖 $A$ 所在经度的一段，长至多 $C d+O(h^2)$。可取其到 $B$ 经度的距离至少 $3R/4$，因为以 $z=0$ 计算经度只付 $O(h^2)$。在各张面上用 (2) 的同一 $I$ 取 $r=r_j$ 的框，$D_j$ 为 $w<0$ 半框，$K_j$ 为 $w>0$ 半框。$X_j$ 均取相应的 $s=8\lambda h$。下述各包含按[实源的因果影 (2)](../fixed/desitter.md#结论)读取。记 $A^+=A\cap H^c$，取开片。则
$$
 \boxed{\begin{aligned}
   &D_1\subset H,\qquad H\subset K_1'\cap K_2',\\
   &D_2\subset H\vee X_1,\qquad A^+\subset D_2\vee X_2 .
 \end{aligned}}                                                     \tag{4}
$$

第一行中 $H$ 在第一张面仍是整个 $w<0$ 的半球，这是保持原半球的模群。$K_2$ 在 $q,v>0$ 内，和原 $H$ 严格类空。下列各处可先把 $C_0$ 取得足够大，随后缩小 $c_1$。

* 对 $\Sigma_2$ 的 $D_2$ 有 $q<0$，$v\le H_0+H_0^2 r_2/(4\lambda)\le5h$。若在第一张面的影子有 $w'\ge0$，则 $w'/\lambda\le v$。并且
    $$
       (x'-x)^2+(N'-n_0)^2
           \le(\lambda w'-q)(v-w'/\lambda)
                              \le 5h(5\lambda^2 h+r_2/\lambda).
    $$
    经度改动至多 $C[\sqrt{5h(5\lambda^2 h+r_2/\lambda)}+H_0r_2/\lambda]$，因 $h/\lambda=R/C_0$，可取到 $r_1/1000$ 以下。故这份影子在 $X_1$ 或 $w'=0$ 中。负半球全在 $H$。
* 对 $A^+$ 的 $z\in(0,h)$，用 (3) 的第二行逆变换。回到原坐标，所得环境分量为
    $$
           q'=\lambda z,\quad n_0'=n_0+H_0 z/2,\quad
           v'=(z-H_0 n_0-H_0^2z/4)/\lambda<0 .
    $$
    所求影子的 $w$ 在 $[v',q']$ 内，横向位移至多 $(q'-v')/2$。故 $|w|\le 6h/\lambda$，在 $w>0$ 时更有 $w\le\lambda h$。经度改动至多 $C h/\lambda<r_2/100$。这一项和上一项在零高的缝均可按各面的开覆盖和去缝性质拼回。
* 取 $B$ 中 $(n_B,x_B,z_B)$。同第一张面比较，法向间隔积至少 $-C(h/\lambda)^2$，由 $(\lambda w-z_B)(w/\lambda-z_B)$ 配方即可。同第二张面比较，法向积为
    $$
    \left(1-\frac{H_0^2}{4\lambda^2}\right)w^2
       +w\left(\frac{H_0 N-z_B}{\lambda}
                   -\lambda z_B+\frac{H_0^2 z_B}{4\lambda}\right)
       -z_B(H_0 N-z_B).
    $$
    其下界同样为 $-C(h/\lambda)^2$。$|x_B-x|\ge R/2$，因为 $x=\sin\alpha+O(r_1^2)$，故 $B$ 与四个半框严格类空。这一项同时允许 $z_B$ 的两个符号。

## 中间代数和两侧

先读 $B^+=B\cap H^c$。取
$$
                           M_0=H,\qquad M_1=H\vee D_2 .
$$
$M_1\subset K_2'$，且 $M_1\subset M_0\vee X_1$。$B^+$ 与两个中间代数都对易。按 (4) 及 (2)，
$$
 \begin{split}
       \delta_H(A^+:B^+)
         &\le c(M_0,M_0\vee X_1;B^+)
                    +c(M_1,M_1\vee X_2;B^+)\\
         &\le C_\epsilon m^\epsilon (1+d/R)(h/R)^2\log(eR/h^2).
 \end{split}                                                       \tag{5}
$$

对于 $A^-=A\cap H$ 的撤去，采用[保留一枚矩阵因子 (6)](../pairsector/boost.md#一侧加入一侧撤去)。具体令 $J$ 为 $B^+$ 内的保幺有限矩阵因子，在相反半球用 (4) 的反向图。两步中每一份 $M_i$ 都含 $J$，因 $J$ 原来就在该半球中。它与各张面的四个半框都对易。故 $N_i=M_i\cap J'$ 满足 $D_{i+1}\subset N_i$，$N_i\vee J\subset K_{i+1}'$，下一份相对交换子包含在 $N_i\vee X_{i+1}$ 中。对最后一步用 $M_2=M_1\vee X_2$。按[因子纯性](../pulserow/complement.md#两行的正交分解)和去掉 $J$ 后的两步 (2)，
$$
          I(J:H)-I(J:H\setminus A^-)
                 \le I(J:N_2)-I(J:N_0)
                 \le C_\epsilon m^\epsilon(1+d/R)
                                   (h/R)^2\log(eR/h^2).
$$
可先把 $A^-$ 扩为整条开口，使 $(H\setminus A^-)'=H'\vee A^-$，再将多出的部分移回条件。这里的相反图可改选法向和切向同时反号，仍是空间正转动。对 $J$ 取上确界给异侧的估计。两端都有正负时按[四项分拆 (7)](../pairsector/boost.md#两边同时跨线)，负负项取补，余下一份异侧用同一对偶，因各项只需有限圆线片和整带开口对偶。由此得到 (1)。
