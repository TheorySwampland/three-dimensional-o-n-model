# 活动响应的集中要求同根体窗过大

**研究推导，待复核。** 用[活动点平方权](../rise/reverse.md)的三维零场最近邻、$N=3,4$、偶周期磁化率端点原温度极限与 $p=9/8$，$w,f$ 为相距 $R$ 的非负体窗，$\|f\|_\infty\lesssim_* R^{-33/16}$，$G(w,f)\asymp1$。不要求 W。实际时间、余表、位置、对数时间及响应记为 $t,q_t,I_t,d\ell_t,h_t$。以下在真时刻 $t$ 选 $x=I_t$，定义
$$
    P_t(d)=\frac{G_{q_t}(x,\mathbf1_{Q_d(x)})}{q_t(x)},\qquad
    E_t(d)=\int_{t<s<T,\ I_s\in Q_d(x)} h_s^2\,d\ell_s .
$$
左边的体窗不除体积，右边只用**未来**的平方权。此处给[局部平方范数](../forecast/scatter.md#结论)在真迹端的一个充分条件。关键是 $P_t(d)$ 仍在扣过时间的图上。

## 用倒数把高点搬到续路

给定 $t$ 处历史，任意整数 $d\ge2$ 和 $0<\sigma<3/2$，有
$$
 \boxed{\qquad
   \Pr_t\{ E_t(d)<d^{2\sigma} h_t^2\}
       \le C e^{-c d}+C d^{-3/2+\sigma} P_t(d)
                           +\|f\|_\infty P_t(d)/h_t .
      \qquad}                                                       \tag{1}
$$
此式不需特殊指数，任意正初始半径表上也成立。事实上按[实际时间切口](../traceaxis/active.md#普通链的绝对时间)，在 $s$ 切开，续路质量正好消掉 $h_s^{-1}d\ell_s$ 中的两个分母，故
$$
    \mathbb E_t\int_{s>t,\ I_s\in Q_d(x)} h_s^{-1}\,d\ell_s
                                =P_t(d)/h_t .                       \tag{2}
$$
只在连通且 $f$ 非零时使用。终点在 $Q_d(x)$ 的条件概率至多 (1) 末项。

对终点在外的任一步列，固定给出该步列以后，球内至少有 $d$ 处不同的位置得到访问。给定某处以外的实际时间，该处总时间除以 $q_t(i)$ 后的分布与 $\operatorname{Beta}(n_i,N/2)$ 在固定倍内等价，$n_i\ge1$ 为该步列中访问它的次数，见[单纯形余量](../slow/variation.md#逆余量)。因此超过 $1/2$ 的概率有统一正底。它在全续路中的对数时间至少为这个比例。只选步列给定的 $d$ 处，在指数负权下逐次条件化，可见总对数时间不到 $c d$ 的条件概率至多 $C e^{-c' d}$，无须各处独立。给出整个步列时这里用的是从 $t$ 开始的余量，包括 $t$ 所在的未完停留。

在余下的情形，若 $E_t(d)<d^{2\sigma}h_t^2$，由 Hölder，
$$
    \int_{s>t,\ I_s\in Q_d(x)} h_s^{-1}\,d\ell_s
                  \ge (c d)^{3/2} E_t(d)^{-1/2}
                  \ge c' d^{3/2-\sigma}/h_t .
$$
用 (2) 得 (1)。

## 一侧具有局部平方折扣

以下 $0<\sigma<3/8$，$9/8\le a<3/2-\sigma$，$d$ 取 $R^\eta\le d\le R^{1/2}$，$\eta>0$ 固定。在 $h_t\ge R^{-11/16}$、$P_t(d)\le d^a$ 的时刻中，记 (1) 左侧所述的例外时刻为 $J$。则
$$
          \mathbb E\int_J h_t^2\,d\ell_t
           \le C(d^{-3/2+\sigma+a}+R^{-1/2})
                        \mathbb E\int_0^T h_t^2\,d\ell_t .           \tag{3}
$$
确实前两项筛选都在 $t$ 可读，按 $t$ 积分即得。若把右侧的全程平方权归一化，允许同时选对数多个上述半径。另有 $h_t<R^{-11/16}$ 的总平方权期望 $\lesssim_* R^{-1/4}$，只用[总对数时间](dry.md#选中的时刻)。

把仍入选且不在 $J$ 中的时刻记为 $I$，取真迹上的权
$$
      u_x=\int_{t\in I,\ I_t=x} h_t\,d\ell_t,\qquad
      \mathcal E(F)=\int_{I_t\in F}h_t^2\,d\ell_t .
$$
令 $F$ 是边长 $d$ 的任一格胞，$F^+$ 在这里表向外增厚 $d$。用[局部平方范数](../forecast/scatter.md#结论) $\mathcal N_b$，任取 $0<b<1/16$。则除概率任给负幂外，在任一固定多项式盒内同时有
$$
       \boxed{\quad \mathcal N_b(u;F)
           \lesssim_* d^{-2\sigma b/(9/8)}
                             \mathcal E(F^+)^{1/2}. \quad}           \tag{4}
$$
事实上任一入选时刻 $t$ 在 $F$ 时满足 $h_t^2\le d^{-2\sigma}\mathcal E(F^+)$。在[真实迹的稀疏事件](../rise/vector.md#三维临界的两种列界)上，每个 $Q_l(z)$ 内所见位置至多 $R^\epsilon l^{9/8}$，每点的总对数时间至多 $C\log R$，故
$$
     \sum_{x\in F\cap Q_l(z)}u_x^2
        \lesssim_* \min(1,l^{9/8}d^{-2\sigma})\,\mathcal E(F^+).
$$
首项用按点 Cauchy 即得。在 $l=d^{2\sigma/(9/8)}$ 分开即是 (4)。同式也适用于换成 $u_x^2=\int_{I_t=x,\ t\in I} h_t^2\,d\ell_t$。

例如 $a=11/8$、$\sigma=1/16$ 时，(3) 的第一项是 $d^{-1/16}$，(4) 的额外折扣是 $d^{-b/9}$。若还要处理真迹端的集中贡献，现在需处理 $P_t(d)>d^{11/8}$ 的时刻，不能将普通单位图的盒和指数直接移到这些余图上。
