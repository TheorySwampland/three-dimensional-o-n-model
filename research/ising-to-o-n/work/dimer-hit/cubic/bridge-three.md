# 三分量单环的端部差分

## 边强的顺次极限

在[单环展开](cycle.md)中取 $N=3$。依次排列四个点 $p,L,R,q$，在 $q,p$ 之间放一条强度 $J$ 的真键，在 $p,L$ 与 $R,q$ 之间各放一条强度 $1/h$ 的真键，$h>0$。从 $L$ 到 $R$ 允许任意固定的连通铁磁两端图 $A$。记 $\ell$ 为球谐次数，$c_\ell=\ell(\ell+1)$。对 $\ell$ 取概率
$$
 \pi_h(\ell)\ \propto\
               (2\ell+1)h_\ell(A) h_\ell(1/h)^2 ,
 \qquad
 k_\ell=b_\ell(1/h),\qquad \mu=\mathbb E_{\pi_h} k_\ell .
$$
这里 $h_\ell(J)$ 是单边卷积除以零次特征值后的第 $\ell$ 次特征值，$b_\ell$ 是[乘入点积的比值](cycle.md#次数的分布)。$J\to\infty$ 时 $p,q$ 锁在一起，整环次数律趋于 $\pi_h$。设
$$
       V=\frac{s_L+s_R-\mu(s_p+s_q)}h .
$$
则对每个 $h$，$\lim_{J\to\infty}\langle s_p\cdot V\rangle
=\lim_{J\to\infty}\langle s_q\cdot V\rangle=0$。下面计算在强边上插入点积时的响应。


在右侧公式省去 $\pi_h$ 下标，有
$$
 \begin{aligned}
   \lim_{J\to\infty}J^2\operatorname{Cov}(|V|^2,C_{pq})
    &= \frac1{h^2}\left[
       \operatorname{Cov}(c,(k-\mu)^2)
         +h^2\operatorname{Var}(c)+2\operatorname{Var}(k)
                      -(4h+2\mu)\operatorname{Cov}(c,k)\right]\\
    &= -2h\operatorname{Var}_{\pi_h}(c)+O_A(h^2)
                      \qquad(h\downarrow0).
 \end{aligned}                                                        \tag{1}
$$
$\operatorname{Var}_{\pi_h}(c)$ 趋于严格正的数。故在此顺次极限中，首个不为零的离散修正具有负号，对有符号上界有利。没有对任意端部读数给出符号。

## 单边展开

取 $l=\ell$，$c=c_l$。三分量时，若 $u_l(J)=h_{l+1}(J)/h_l(J)$，则
$$
         b_l(J)=u_l(J)+l/J,\qquad
         1/u_{l-1}(J)=u_l(J)+(2l+1)/J\quad(l\ge1).
$$
后式由单边 Legendre 积分的递推，或修正 Bessel 函数的三项式得到，前式代入 $b_l=\gamma_l u_l+\mu_l/u_{l-1}$ 即得。另有对 $J\ge1$ 一致的展开
$$
       b_l(J)=1-\frac1J+\frac{c}{2J^2}+\frac{c}{2J^3}
                           +O\left((1+l)^8/J^4\right).               \tag{2}
$$

为证 (2)，令 $P_l$ 为 Legendre 多项式，置
$$
     B_j=\int_0^{2J} e^{-v} v^j P_l(1-v/J)\,dv,\qquad j=0,1.
$$
单边特征值是 $e^J B_0/(2J)$ 除以相应的零次值，而 $b_l(J)=1-B_1/(J B_0)$。由
$P_l'(1)=c/2,\ P_l''(1)=c(c-2)/8$，及 $\sup_{[-1,1]}|P_l'''|\le C(1+l)^6$，
$$
 \begin{aligned}
 B_0&=1-c/(2J)+c(c-2)/(8J^2)+O((1+l)^6/J^3),\\
 B_1&=1-c/J+3c(c-2)/(8J^2)+O((1+l)^6/J^3).
 \end{aligned}
$$
这些导数界也可直接对 Legendre 方程微分，归一后是升维的带状球谐，绝对值不超过一。$(1+l)^2/J$ 充分小时按两式相除。其余范围用 $0\le b_l\le1+l/J$ 直接给出所列余项。所有次数求和都有固定光滑核 $A$ 的快速衰减，故可使用带任意固定次数多项式权的此类展开。

对从 $p$ 沿 $L,R$ 走到 $q$ 的路径内部任意一段 $D$，两端记为 $i,j$。由[不相交弧的乘积公式](cycle.md#次数的分布)及 (2)，
$$
       \lim_{J\to\infty} J^2\operatorname{Cov}(C_{ij},C_{pq})
                     =\tfrac12\operatorname{Cov}_{\pi_h}(c,b(D)).
                                                                    \tag{3}
$$

即使 $D$ 包含整段 $A$，上式也可逐项取极限，因为 $h_\ell(D)b_\ell(D)$ 只用相邻两次的特征值。$D$ 取整条路径时，(3) 的左侧就是对测量键本身的方差读数。

## 跨越整段的次数移动

$J\to\infty$ 后，若 $D$ 是所余环上一段，其余弧为 $D^*$，则
$$
 \begin{aligned}
 \mathbb E[c_\ell b_\ell(D)]
   =\mathbb E\left[
     \gamma_\ell c_{\ell+1} u_\ell(D^*)+
     \mu_\ell c_{\ell-1}/u_{\ell-1}(D^*)\right],
 \qquad
       \mathbb E b_\ell(D)=\mathbb E b_\ell(D^*).
 \end{aligned}
$$
这是直接移动求和次数，次数零时第二项省略。对 $D^*$ 为空、一条端边、两条端边，分别用
$$
      u_\ell(1/h)=k_\ell-\ell h,\qquad
      1/u_{\ell-1}(1/h)=k_\ell+(\ell+1)h .
$$
令 $Q(D)=\operatorname{Cov}_{\pi_h}(c,b(D))$。用 $Q(ij)$ 表示沿原路径两点之间的段，得到
$$
 \begin{aligned}
 Q(pq)&=2,\quad Q(pL)=Q(Rq)=\operatorname{Cov}(c,k),\\
 Q(pR)&=Q(Lq)=\operatorname{Cov}(c,k)+2\mathbb E[k-c h],\\
 Q(LR)&=\operatorname{Cov}(c,k^2+c h^2)+2\mathbb E[k^2-2c h k].
 \end{aligned}
$$
在 (3) 展开 $|V|^2$，代入这四个读数给 (1) 第一式。最后用 (2) 给出的
$k_\ell=1-h+c_\ell(h^2+h^3)/2+O((1+\ell)^8h^4)$，得到 (1) 第二式。
