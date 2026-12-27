# 在负幂精度和负幂维数下选择磁窗

**研究推导，待复核。** 沿用[观测后的整函数](after.md#结论)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点、先取同温周期热力学极限、W 和宽二荷纪录。仍写 $J=\log(1/\eta)$，$F=f/\sqrt n$，$g=(I+\Lambda A)F$，$\Phi_R$ 为原场按匹配协方差扣二次的磁根母函数，$\Psi$ 为校正后验用参考后验的均值、协方差扣至二次的母函数。

## 结论

存在小固定 $a,c,\epsilon>0$。取任意有限步真实自适应报告，允许总精度 $\Lambda\preceq\eta^{-\epsilon} I$。预先给至多 $\exp(\eta^{-\epsilon})$ 个复色窗空间，每个复维数至多 $\eta^{-\epsilon}$。以下结论在真实概率至少 $1-\exp(-\eta^{-\epsilon})$ 的同一事件上成立。空间和窗都可以在观测后选择。

* 对任一所给空间及其中任意 $\|f\|_\infty\le1$，有
  $$
          |D^k(\Psi-\Phi_R)(0)[f^{[k]}]|\le\eta^a,
                         \quad 1\le k\le cJ/\log J .                \tag{1}
  $$
* 若 $\Lambda$ 在每处只对同一时间色的正交补作半正定测量，位置之间无交叉项，则
  $$
         |\Psi(f)-\Phi_R(f)|\le\eta^a,\qquad
                \|f\|_\infty+\sqrt n\|g\|_\infty\le J^{1/8}.        \tag{2}
  $$
  校正后的锥方向可以按原窗的大小使用此式。

令 $U=(-\mathrm iY^0,Y^\perp)$，$D=\operatorname{diag}(-\mathrm i,1,\ldots,1)$ 逐点作用，$Q=\Lambda|_\perp$。对 $U$ 坐标的实窗 $u=(u_0,u')$，考虑
$$
             u_0\ge |(I+QK)u'| \quad\text{逐点}.                  \tag{3}
$$
$K$ 在横色上分别作用。给定所选空间，若 $D u_j$ 均在其中，$u_j$ 均满足 (3) 且 $\|u_j\|_\infty\le1$，则对任意有限组复系数，
$$
      \boxed{\qquad
          |\Psi(f)-\Phi_R(f)|\le\eta^a,\qquad
            f=\sum_j z_j D u_j,\quad \sum_j |z_j|\le J^{1/8}.
        \qquad}                                                    \tag{4}
$$
(3) 已保证这些生成方向本身的校正列有界，因此 (4) 直接由 (2) 缩小半径取得，固定倍半径不影响结论。尤其在 (2) 中可用 (4) 的系数和直接限制作复导数的半径。

## 观测及选窗的预算

先用总精度上限 $t=\eta^{-\epsilon}$ 的完整报告。按[低阶 Hermite 投影](after.md#低阶投影及余项)的证明，只改 $p$ 和 $t$。在[混合次数 (2)](mixed.md#结论)中取指数 $b_0,c_0$，用 $p=\eta^{-3\epsilon}$，再缩小[幂次精度](power.md#结论)的截断指数 $\beta$ 使 $0<\beta<c_0$，并使 $\epsilon\ll\min(\beta,b_0)$。对所有 $k\le c J/\log J$，
$$
   \begin{aligned}
    \|\Pi_{\lfloor\eta^{-\beta}\rfloor} E_{t,k}\|_{L^p(\gamma_{\rm G})}
       &\le\eta^k(1+k! C^k)\!
                          \sum_{j\ge1}(\sqrt{pt}\,\eta^{b_0})^j\\
       &\le\eta^{k+b_0/2}.
   \end{aligned}
$$
第一步的 $l_F^{(k)}(0) T_j$ 用同一混合估计的 $k=0$ 及[纯体窗](entire.md#整个函数的一致阶)。可先使 $c$ 足够小以吸收 $k! C^k$。高阶余项的一次范数仍至多 $e^{-\eta^{-a_2}}$，$a_2$ 可在所有充分小的 $\epsilon$ 上保持固定。事实上[两倍精度的对偶估计](power.md#对偶测试只在高密度集合花费)只多出 $(Ckt)^{Ck}\le e^{C J^2}$，可由 $\eta^{-\beta}/t^2$ 级的指数直接吸收。

按[参考律投影及除回](after.md#低阶投影及余项)传到观测。单个确定窗和固定 $k$ 读出的 (1) 偏差超过 $\eta^{b_0/4}$ 的概率至多 $e^{-\eta^{-2\epsilon}}$，这里令 $\epsilon$ 充分小于 $a_2$ 以及[似然比尾 (1)](power.md#结论)的统一指数。所有空间上取 $1/(8k)$ 网，含时间方向和实虚投影的扩充仍只花固定倍数维数。总网点数至多 $\exp(C\eta^{-\epsilon}\log(2+J))$。故[齐次多项式网估计](after.md#低阶投影及余项)给 (1)。在逐点横向报告下，[实锥的整个函数上界](after.md#横向报告的整个函数)对每个空间成立，其常数与维数无关，得到 (2) 及 (4)。

## 在全部逐格窗上比较格胞平均

在逐点横向情形，若一族 $U$ 坐标的实窗 $u$ 满足 (3)，则任意 $f=D u$ 都有 $\sqrt n\|g\|_\infty\le\sqrt2\|u\|_\infty$。对形如 $f=D(v+\mathrm i u)$ 的复参数，只有虚方向 $u$ 在该锥内时，(2) 仍要求实方向 $v$ 的校正列有界。下述格胞近似容许初始列来自比给定空间大得多的集合。

取 $\epsilon<\gamma$ 且 $3\gamma$ 小于允许的维数指数，这里可单独缩小精度上限的指数 $\epsilon$。取胞边长 $\asymp R\eta^\gamma$ 的矩形格胞分割及其平均 $P$。对任意逐格复窗 $h$，
$$
        \|K(I-P)h\|_\infty\lesssim \eta^\gamma\|h\|_\infty .
                                                                    \tag{5}
$$
事实上在每胞扣去该行的一个点值，距行中心 $O(R\eta^\gamma)$ 的胞直接用普通行和 $O(\eta^{\gamma(3-\rho)})$。其余胞中，令 $r$ 为除以 $R$ 后到该行中心的距离。由[转移谱锥下的分离差分](../../continuity/prediction.md#跨空带的微分)同一证明取一次差分，单步至多 $C n^{-1}R^{-1}r^{-1-\rho}$。沿最长坐标放两端反射范数并对留出的空带用 $E e^{-c rR E}$ 即可。因 $\rho<2$，按壳求和给 (5)。

因此在同一高概率事件上，任意观测后才选定的逐格 $h$ 只要
$$
                  \|h\|_\infty+\|(I+\Lambda A)h\|_\infty\le C_0 ,
$$
就满足
$$
       \boxed{\qquad
                 |\Psi(P h)-\Phi_R(h)|\lesssim_{C_0}\eta^{a'} .
          \qquad}                                                  \tag{6}
$$
事实上将分片常数空间预先列入 (1)，则
$\|(I+\Lambda A)P h\|_\infty\lesssim C_0$，因为分块的 $\Lambda$ 也有逐点范数上界 $\eta^{-\epsilon}$。在 $P h$ 用 (2)，再按[格胞平均的幂误差](entire.md#结论)替换原表即可。这里 $a'>0$ 可另依赖 $\gamma$。后验仍须用 $P h$，没有把未受维数限制的所有后验窗同时估计。
