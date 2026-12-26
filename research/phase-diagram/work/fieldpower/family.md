# 去掉次数归一后方向族的大小

研究推导，待复核。取[普通次数大方差方向](quotient.md)中的 $t,n,C^0,\mathcal N,v,E_v$，$V$ 为体积。令
$$
         h_j(n)=\mathbb E_t[(b_j+1/t)^{-1/2}\mid n],
          \qquad D_h=\operatorname{diag}(h_j(n)).
$$
这里 $h_j$ 是系数，不改真实外场。记 $\ell=\log(2+V)$。有常数 $p,C$ 只读固定模型参数，使任意确定实表 $w$ 和 $q\ge1$ 满足
$$
  \boxed{\quad
   \Pr\{w^\mathsf T D_h C^0 D_h w>
       C\ell^p(q|w|^2+t q^2\|w\|_\infty^2)\}\le 2e^{-q}
            \quad(t\ge1).
       \quad}                                                        \tag{1}
$$
概率取普通次数表。特别在 $\mathcal N$ 上，各对角元 $(D_h C^0 D_h)_{jj}$ 有统一上界。

## 先保留真实长度

置 $g(b)=(b+1/t)^{-1/2}$。先证明
$$
   \log\mathbb E\exp\left\{\theta\sum_j w_j g(b_j)
                         (m_j-\mathbb E[m_j\mid a])\right\}
              \le C\ell^p\theta^2 |w|^2
            \qquad(|\theta|\ell^{p/2}\sqrt t\|w\|_\infty\le c).
                                                                    \tag{2}
$$
$m$ 仍是被动普通半度数。所用[确定方向的计数估计](direction.md#大半径部分的真实计数)允许把 $g(b)$ 换成 $aP(a)$，只要多项式 $P$ 及其一阶导的上界是 $\ell$ 的固定幂。下文处理余项。

令 $\rho(da)=b^{d/2-1}da$，$a+b=1$，$r=\lceil C_1\ell\rceil$，选择次数小于 $r$ 的实多项式 $P$，使
$$
   R(a)=g(1-a)-aP(a),\qquad
       \int R(a)b Q(a)\,\rho(da)=0
                  \quad(\deg Q<r).
                                                                    \tag{3}
$$
用权 $ab\,\rho(da)$ 的正交基即可，右侧系数函数 $g(b)b$ 有界。给出一致估计。对次数小于 $r$ 的多项式 $Q$，在其绝对值最大点的一侧有长度至少 $c/r^2$ 的区间，绝对值至少为其最大值的一半，由多项式 Markov 界。该区间的 $ab\rho$ 质量至少为 $r^{-C_d}$ 的常数倍，故
$\|Q\|_\infty\le C r^{C_d}\|Q\|_{L^2(ab\rho)}$。在 (3) 取 $Q=P$ 再用一次 Markov 界，得 $\|P\|_\infty+\|P'\|_\infty\le C r^{C_d}$，其中 $C_d$ 可增大。因此
$$
                  |R(a)|\le C r^{C_d}\min(\sqrt t,1/\sqrt b).
                                                                    \tag{4}
$$
特别在 $d=1$ 也不必对 $b^{-1/2}$ 单独取先验均值。

在[普通次数的小半径部分](direction.md#余下的单点权)中用 $R(a_j)$ 替换端点多项式。先给出角度读数的界，$T_j$ 为该处的被动局部实作用的一半。由 $|T_j|\le C\sqrt{b_j}$ 得 $|R(a_j) T_j|\le C r^{C_d}$。给定 $j$ 以外的自旋后，本点实际局部作用指数乘 $T_j$ 的每个非零方向积分都至少含一份 $b_j$，因为 $T_j$ 在被动块上是一次，尚需一个被动端头。因此按 (3)，小于 $2r-1$ 次的指数项均消失。Taylor 余项至多 $C r^{C_d}e^{-c r\log(r+1)}$。分两类给定另一类自旋，用条件独立及有界变量的次高斯界，得到 $\sum w_j R(a_j)T_j$ 去均值后有次高斯参数 $C r^{C_d}|w|^2$。

还须将普通次数的指数矩换回角度作用。令 $\xi_j=\theta w_j R(a_j)$。在所示参数范围内增大 $p$，可使 $\max|\xi_j|\le1$。给定 $a$ 后求和普通次数，等于在被动角模型中将 $b_j$ 乘 $e^{\xi_j}$。单边系数用
$$
  e^{(\xi_i+\xi_j)/2}-1
        =(e^{\xi_i/2}-1)+(e^{\xi_j/2}-1)
                        +(e^{\xi_i/2}-1)(e^{\xi_j/2}-1).
$$
末项乘实际边作用后，绝对值之和至多
$C\sum_j \xi_j^2 b_j\le C r^{C_d}\theta^2 |w|^2$。前两项连同真实场给
$\sum_j(\xi_j+s_j)T_j$，其中 $0\le s_j=2(e^{\xi_j/2}-1)-\xi_j\le C\xi_j^2$。对 $\sum s_jT_j$ 在角图上的指数矩，沿该方向从零到两倍积分。每个中间角图有 $|\mathbb E T_j|\le C b_j$，因为给定其它角后本点是半径 $\sqrt{b_j}$、外力有界的球面，零外力均值为零。故对数指数矩至多 $C\sum s_j b_j$。对线性项用前段次高斯界及条件 Jensen，按 Cauchy 合并即得 (2)。

给定 $n$ 后，$a$ 和 $m$ 条件独立。于是 $w^\mathsf T D_h C^0 D_h w$ 是 (2) 指数中去掉 $\theta$ 后的变量先条件于 $(m,n)$，再给定 $n$ 取方差。用条件 Jensen 及[方向尾的取矩](direction.md#确定方向的指数尾)即得 (1)。

## 给定表后的归一

在 $\mathcal N$ 上，
$$
       h_j(n)\asymp\sqrt{\frac{t}{1+n_j}},\qquad
                   (D_h C^0 D_h)_{jj}\le C .
                                                                    \tag{5}
$$
后一项由[普通部分 (2)](detour.md#给定总次数后的普通部分)即可。前一项给定其它真实长度和 $n$ 后，本点 $b_j$ 的密度是形状 $k_j=d/2+n_j$、率 $t$ 的 Gamma 律截到 $(0,1)$，再乘上下有界的密度比。均值至多 $C k_j/t$，用 Jensen 得 $h_j$ 下界。上界在 $n_j=0$ 直接成立，在 $n_j>0$ 只须控制 $\mathbb E(1/b_j)$。对截断 Gamma 用一次分部，得到
$$
        (k_j-1)\mathbb E(1/b_j)
           =t+\frac{e^{-t}}{\int_0^1 b^{k_j-1} e^{-t b}\,db}
             \le t+k_j .
$$
最后一步将分母下界为 $e^{-t}/k_j$。这证明 (5)。

## 不可从较小的族中选出

沿[大方向 (1)](quotient.md#结论)的序列，仍取该处的 $\sigma$ 和积分 $[\,\cdot\,]_\sigma$。当 $E_v>0$ 时写
$$
          z=\sqrt{t/E_v}\, D_h^{-1} v ,
$$
其余处取零。在 $\mathcal N$ 上 $|z|\le C$，且
$$
         v^\mathsf T C^0 v=(E_v/t)\,z^\mathsf T D_h C^0 D_h z .
$$
对每个 $t$ 可任取一个确定的有限非空方向族 $\mathcal B_t$，假设选择关于 $t$ 可测，每个方向的二范数至多 $C_1$。固定 $0<\epsilon<1/2$，若
$$
                           |\mathcal B_t|\le e^{t^{1/2-\epsilon}},
$$
则
$$
   \boxed{\quad
      \left[ E_v\,
         \frac{\inf_{w\in\mathcal B_t}\|z-w\|_1^2}{t}\right]_\sigma
                     \gtrsim [E_v]_\sigma .
          \quad}                                                      \tag{6}
$$
此处逼近用一范数。可以先给定 $t$ 再挑选所有候选方向，随后看到整张次数表才在族内取最优。

确实，将每个候选表中绝对值大于 $t^{-1/2+\epsilon/4}$ 的位置清零。这最多改动 $C t^{1-\epsilon/2}$ 处，按 (5)，改动部分的 $D_h C^0 D_h$ 平方型至多 $C t^{1-\epsilon/2}$。对清零后的确定表在 (1) 取 $q=2t^{1/2-\epsilon}$ 并取并。除概率至多 $2e^{-t^{1/2-\epsilon}}$ 的部分，所有候选表的平方型同时至多
$$
     C t^{1-\epsilon/2}
        + C\ell^p\big(t^{1/2-\epsilon}
                              + t^{1-3\epsilon/2}\big)=o(t),
$$
因 $V$ 是 $u^{-1}$ 的多项式且 $t\ge\sigma$。在 $\mathcal N$ 上，$W$、$E_v$ 和所用二次型只需 $V,t,1/f$ 的固定多项式上界，故例外项积分为任意高阶小量。现在在二次型半范数中取三角不等式，并用 (5) 给误差向量平方型上界 $C\|z-w\|_1^2$。结合[未近似的大方向](quotient.md#结论)即得 (6)。
