# 稀疏累加的后验方差在所有固定阶上都小

**研究推导，待复核。** 沿用[一列正权套数](row.md)的开关先验、二荷纪录和速率。对每列先给定报告再看真实振幅，条件方差在几乎每一份报告上都处于稀疏尺度，所有预定阶上可同时估计。因此若[正权的矩条件 (1)](row.md#只按振幅协方差选取正权)失败，其来源必须包括后验内部的稀有大值，仅靠少量报告的后验方差很大不能造成该现象。

## 确定子段

取对齐块 $D_0$ 内任意确定子段 $B$，可预测非负系数 $x_k\le1$，满足逐路径
$$
              \int_B\sum_k x_k(s)\omega_k(s)^{-1/8}\,ds
                                      \le n v^{2-\delta}.
$$
[正权列](row.md#只按振幅协方差选取正权)及[两种符号](finite.md#小立方体代表和连续权)的绝对权均满足，因 $\omega^{7/8}\omega^{-1/8}=\omega^{3/4}$。在 $B$ 上逐时累加
$$
      W_s=\int_{B\cap[0,s]}\sum_k x_k(t)q_k\,dt,\qquad
                  F_s=\operatorname{Var}_s W_s .
$$
$M=n b v^{1-\eta}$，$u=C_0\tau v^\gamma$，$\gamma=1-3\eta$。则每个固定 $p\ge2$ 有
$$
           \boxed{\qquad
              \|\sup_{s\in B} F_s\|_p
                     \lesssim_{\eta,p} M^2 v^{1-\delta-4\eta}.
             \qquad}                                                \tag{1}
$$
若系数带号而绝对值满足预算，逐时用后验协方差非负即可。

## 方差的三个部分

将系数延到整个 $D_0$，其余时间取零。写 $c_{W_s k}=\operatorname{Cov}_s(W_s,q_k)$，$K_{PQk}=\operatorname{cum}_s(P,Q,q_k)$。用[后验协方差公式](../symmetric/adaptive.md#振幅和旋转)，$F_s$ 有三部分增量，
$$
       2\sum_k x_k c_{W_s k}\,ds,\qquad
       -\sum_k \lambda_k c_{W_s k}^2\,ds,\qquad
       \sum_k\sqrt{\lambda_k} K_{W_s W_s k}\,dB_k^{\rm in}.
$$
前一项整个积分至多 $C Y v^\gamma n v^{2-\delta}\le C M^2 v^{1-\delta-\eta}$。确实 $W_s$ 的权逐点至多一，支在对齐块中，按[时钟分母 (2)](switch.md#一份时钟)与 $\omega_k\le d_k^{-8}$，$c_{W_s k}\le C Y v^\gamma\omega_k^{-1/8}$。第二项可去掉。

令 $A=\|\sup_{D_0}F_s\|_p$。为估最后一项，将 $D_0$ 逐级二分。对每一对左右兄弟段 $L,D$，各占整块比例 $r$，在右段中以 $W_L$ 为只用左段累加的量，$W_{<L}$ 为左段以前的全部累加。则 $K_{W_s W_s k}$ 可在所有这些右段上累加
$$
                  K_{W_L W_L k}+2 K_{W_L W_{<L} k}.
$$
这是按每个 $s$ 前已完成的左段依次添加的平方展开。可先作有限级，同一固定格距下各信号有界、未完成余段的长度趋零，故可在平方积分中取极限。

## 每级一次二次变差

取上述任一项，$P=W_L$，$Q=W_L$ 或 $W_{<L}$。右段开始时两份系数均已知。对 $P,Q$ 可先各自减去此时后验均值。按[整层和 (3)](response.md#一段内的平方积分)，在每个预定阶上有
$$
                 \|P\|_{p'}\lesssim_{p'} M r^{1-\eta},
                       \qquad\|Q\|_{p'}\lesssim_{p'}M .
$$
两份读数的协方差在右段每时刻都非负且至多 $F_s$，因为原始权非负，所有已完成的权逐点不超过当前累加的权。其段末无序对密度 $Z$ 非负，任意固定阶的范数为 $O_{p'}(M^2 r^{1-\eta})$。

在[整段高矩 (2)](../discovery/tilt/adjoint.md#整段高矩)取阈值
$K=M^2 r^{1-\eta}v^{-\eta}$，可得
$$
 \begin{aligned}
   \left\|\left(\int_D\sum_k\lambda_k K_{PQk}^2\,ds\right)^{1/2}
          \right\|_p^2
     &\lesssim_{\eta,p}
       u r^\gamma\left[
         M^2 r^{1-\eta} v^{-\eta} A + M^4 r^{2-2\eta}v^{20}\right]\\
     &\quad +u^2 r^{2\gamma} M^4 r^{2-2\eta}.
 \end{aligned}                                                      \tag{2}
$$
其中右段时钟用[子段估计](weight.md#一段中的浅点与有符号累加)。段首已有的随机系数不改变条件证明，尾部在外层用任意高阶矩截断。$p=2$ 可从任意更高阶情形得到，故先证明 $p>2$。

在一级内先对 $O(1/r)$ 个右段的平方积分使用 $L^{p/2}$ 三角不等式，再开根并沿级相加。最小的剩余幂是 $r^{(\gamma-\eta)/2}$，可和。由连续鞅平方函数不等式以及第一部分的确定上界，
$$
        A\lesssim_{\eta,p} M^2 v^{1-\delta-\eta}
                      + M\sqrt{u v^{-\eta} A}
                      + M^2(\sqrt u\,v^{10}+u).
$$
吸收平方根并用 $u\le C v^{1-3\eta}$ 即为 (1)。每块套数只为 $v$ 的多项式时，还可再高取固定阶并付任意小的 $v$ 负幂，对所有套同时使用 (1)。

## 亏损趋零时的条件尾部

取 $0<\xi<1/20$，$0<\delta<\xi/4$，$\eta$ 按[正权矩条件](row.md#只按振幅协方差选取正权)的 $p=4$ 足够小。若 $D/\tau,\tau\to0$，存在趋零的 $v$、对齐块 $D_0$ 及其中确定子段 $B$，令
$$
      X_j=M^{-1}
         \left(\int_B\sum_k a_{c(j)k} q_k\,ds\right)^\circ,
        \qquad
       \mathcal E=\left\{\max_j\widehat{X_j^2}
                                        \le v^{1-\delta-5\eta}\right\}.
$$
帽与中心化号均用段末后验 $\pi$。则对于任意固定 $A_0$，
$$
 \begin{aligned}
        \Pr_\nu(\mathcal E^c)&\lesssim_{A_0} v^{A_0},\\
        \frac1{N_0}\sum_j\mathbb E_\nu
           [\mathbf1_{\mathcal E}\pi(v^\xi<|X_j|\le v^{-\eta})]
                                      &\gtrsim v^{1+\xi+4\eta}.
 \end{aligned}                                                      \tag{3}
$$
确实按[正权归约的子段版本](row.md#只按振幅协方差选取正权)，可取目标平均四次矩至少为 $v^{1+\xi}$；若不存在这样的子列，则得到与归约矛盾的统一上界。档必趋零，因在固定正距以上整层高矩已有统一界。第一式由 (1) 和套数得到。$\mathcal E^c$ 上及 $|X_j|>v^{-\eta}$ 时四次矩均用整层任意高阶界去掉。在 $\mathcal E$ 上，$|X_j|\le v^\xi$ 部分的条件四次矩至多 $v^{1-\delta-5\eta+2\xi}=o(v^{1+\xi})$。余下部分单点第四次幂至多 $v^{-4\eta}$，这就得到 (3)。

另一方面，在 $\mathcal E$ 内，每个目标的上述条件概率都至多 $v^{1-\delta-5\eta-2\xi}$。故按报告及目标平均，有至少 $c v^{3\xi+\delta+9\eta}$ 的比例同时满足 $\mathcal E$，且条件概率至少是 $c v^{1+\xi+4\eta}$。特别要排除这些条件尾部时，不能将条件方差的固定高阶界直接当作真实累加量的固定高阶界。
