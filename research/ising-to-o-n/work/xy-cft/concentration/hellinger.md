# 给定真外部后的开方密度与信息展开

**条件推导，待复核。** 取[完整联合密度展开](expansion.md)的场、标准柱曲率前提和记号。以下信息均取自然对数，$0\log0=0$。内端边缘 $\mu$，外端边缘 $\nu$，尺度 $s=b^{-n}$。主要结论是开方密度与条件相对熵有从磁谱直接构造的任意固定阶展开。无须联合密度本身在两个真实边缘的乘积下平方可积。

## 首项

记 $D_n$ 为真实联合密度，$Z=\sum_{j=1}^2\Gamma_j\Lambda_j$ 为其最低非平凡系数。定义
$$
        H_n(y)=\int D_n(x,y)\log D_n(x,y)\,d\mu(x).
$$
对任一固定 $1\le p<\infty$，有某个 $\eta>0$ 使
$$
 \boxed{\begin{aligned}
       \left\|\sqrt{D_n}-1-\tfrac12 s^\Delta Z\right\|_{L^p_\nu L^2_\mu}
                                      &\le C_p s^{\Delta+\eta},\\
       \left\|H_n-\tfrac12 s^{2\Delta}\int Z^2\,d\mu
                                   \right\|_{L^p_\nu}
                                      &\le C_p s^{2\Delta+\eta}.
 \end{aligned}}                                                    \tag{1}
$$
特别地
$$
        I(X_s:Y)=\tfrac12 s^{2\Delta}\|Z\|_{L^2(\mu\otimes\nu)}^2
                                    +O(s^{2\Delta+\eta}).            \tag{2}
$$
系数严格为正。$\Gamma_j$ 在单位质量的内窗上读出相应分量，$\Lambda_j$ 与分离外窗的配对是相应二点核的正积分。由内部对称性，两套二阶矩阵各为单位矩阵的正倍数。若单分量平方均值各记为 $A,B$，(2) 的首系数即 $AB$。球半径比例任意趋零时，(1)–(2) 也成立，用[余倍率的子记录](expansion.md#最低项)即可。

## 任意阶的规则

取任一固定 $M>0$。在 $D_n-1$ 的有限谱中保留足够多的项，记和为 $V_n$。以 $z=0$ 为中心，将
$$
           \sqrt{1+z},\qquad (1+z)\log(1+z)-z
$$
分别作足够高阶 Taylor 多项式，代入 $V_n$。第二份再对 $\mu$ 积分。这两张多项式表分别给出 $\sqrt{D_n},H_n$，在 (1) 的范数中误差均为 $O(s^M)$。因此所有系数只用有限次原根乘法、多项式相乘及真磁场单端积分。模小于 $b^{-M}$ 的根乘积均可删去。对 $0<\alpha<2$，同一规则也给
$$
                \int D_n^\alpha\,d\mu d\nu ,
$$
用 $(1+z)^\alpha$ 的 Taylor 多项式即可，固定 $\alpha\ne1$ 时相应 Rényi 信息首项为 $\alpha s^{2\Delta}\|Z\|_2^2/2$。

**证明。** 暂选截止使谱余项小于 $O(s^L)$，$L$ 可以任意大。对每个固定 $a<\infty$ 有
$$
 \|V_n\|_{L^a(\mu\otimes\nu)}\le C_{L,a}s^\Delta ,
           \qquad
 \|V_n-s^\Delta Z\|_{L^a(\mu\otimes\nu)}
                              \le C_{L,a}s^{\Delta+\eta}
$$
只要 $L>\Delta+\eta$，$\eta>0$ 取小于首项后谱隙。第一式只用有限和及系数的所有固定阶矩。置 $W_n=(1+V_n)_+$，合并共轭根保证实值。由于 $D_n\ge0$，在所有余项范数中 $D_n-W_n$ 至多有原误差。开方时用
$$
             |\sqrt{x}-\sqrt{y}|^2\le |x-y| .
$$
所以给定 $p$ 时，只需 $L^{\max(1,p/2)}_\nu L^1_\mu$ 的误差，就可把开方改为 $\sqrt{W_n}$，付 $O(s^{L/2})$。

记 $h(x)=x\log x-x+1$。对 $0<\epsilon<1/2$ 和非负 $x,y$，
$$
      |h(x)-h(y)|\le C_\epsilon |x-y|^{1-\epsilon}
                                      (1+x^{2\epsilon}+y^{2\epsilon}).
$$
这由积分 $|\log t|\le C_\epsilon(t^{-\epsilon}+t^\epsilon)$ 后使用 $|x-y|\le x+y$ 得到。取 $\epsilon$ 充分小使
$$
               \frac1{1+\epsilon}+\frac1{p(1+\epsilon)}>1 .
$$
由混合 Hölder 及[密度的混合范数](expansion.md#展开)，
$$
     \|h(D_n)-h(W_n)\|_{L^p_\nu L^1_\mu}
                              \le C s^{(1-\epsilon)L}.
$$
其中两个输入均在 $L^{p(1+\epsilon)}_\nu L^{1+\epsilon}_\mu$ 取界。用 $\int h(D_n)\,d\mu=H_n$ 即可。对于正幂 $\alpha<2$ 的积分，$\alpha\le1$ 时用对应 Hölder 连续性，$\alpha>1$ 时用密度的 $L^\alpha$ 范数和一次幂差估计。

选 $L$ 充分大后，余下只需在 $V_n$ 上作 Taylor。对 $|V_n|\le1/2$，$k$ 次多项式的余项至多 $C_k|V_n|^{k+1}$。补集上只须 $k\ge2$，同一个估计增大常数仍成立，包括 $1+V_n<0$ 的情形。故在所要的任意固定真矩内，误差至多 $C s^{(k+1)\Delta}$。取 $k$ 充分大即得任意阶规则。保留开方的一次项、熵的二次项，必要时减小 $\eta$，得 (1)。Rényi 首项中的一次项按总积分消失，可先减去 $\alpha(D_n-1)$。

## 外端已知时再选内表

上述规则允许先给外端作任意独立降级 $Y\mapsto T$，再按 $T$ 选择任意内端私有通道 $X_s\mapsto U$。基准联合律是对独立的 $(\mu,\nu)$ 使用同一套通道。所有有限谱系数均改成基准律下给定 $(U,T)$ 的条件平均。先按 $Y$ 降级时，条件 Jensen 及 Minkowski 保持每个混合范数界。再对每个 $T$ 在内端使用条件 Jensen 即可。因此 (1) 的常数和有限阶截断误差均与通道和表长无关，即使选择随 $s$ 变化也成立。此时 $H_n$ 对每个 $T$ 比较的参考是把同一条内端通道作用于 $\mu$ 的结果。仅当内端通道不依赖外端时，其平均恰为通常两份输出的互信息。
