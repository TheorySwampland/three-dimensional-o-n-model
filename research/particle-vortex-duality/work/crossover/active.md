# 真实最近邻能量必有最低标量分量

**条件定理，研究推导待复核。** 三维零场最近邻自由 XY 在 $\beta_c=\beta_\chi$，假定有

* 非零全格距共形磁场，标准柱曲率一致有界，[单盒磁分箱恢复 (P)](../../../ising-to-o-n/work/xy-cft/entropy/grid.md#同一立方体的镜像二次式)。用[单盒到应力](../../../ising-to-o-n/work/xy-cft/README.md)的结论，特别是磁四点应力系数 $B>0$。也可显式加 $B>0$ 并将 (P) 换成[匹配单环](../../../ising-to-o-n/work/xy-cft/stress/closure.md)。
* 磁词径向空间的内部 $O(2)$ 单态去真空后谱底 $d<2$。

仍未证明这些前提。第二项只需某张内部单态磁词的去真空投影在能量二以下非零。对同一磁场，由[中性偶严格隙](../../../ising-to-o-n/work/xy-cft/pole/anisotropy.md)有 $d>D_2>2\Delta>1$。由[双角平方](simple.md)，这一层只有一个单位标量 $Y$，正负号取使一切中性点词实部对它的投影非负。下文先用普通磁词，尚不用热扰动结论。

记 $E_e=\cos\nabla_e\theta$，$\varepsilon_e=E_e-\langle E_e\rangle_c$，$e=(0,e_1)$，
$$
       h(R)=\mathbb E^{\rm free}_{Q_{4R}}
          |\mathbb E[\varepsilon_e\mid \partial Q_R]|,\qquad
       p_R=\operatorname{Cov}_c(E_e,E_{e+Re_2})^{1/2}.
$$
小半径可赋任意正值。则
$$
       \boxed{h(R)\asymp p_R,\qquad
          p_{\lfloor aR\rfloor}/p_R\longrightarrow a^{-d},\qquad
              \varepsilon_e/p_R\longrightarrow Y.}                 \tag{1}
$$
最后一项在格距 $1/R$ 上指与磁点的全部互离核收敛，允许多个不同方向的真实热键与移动的分离点。因而单键预测是否达到包络、热方向是否可见以及临界分离热核是否需再抽列，在这些假设下均有确定的答案。慢变因子尚未证明是常数。

## 单态模板的一维主项

这里写出[固定格步应力模板](../../../ising-to-o-n/work/xy-cft/stress/ratio.md)的标量版本。令 $m_l(F)$ 表支在 $Q_r$ 中的读数给定 $\partial Q_l$ 后在自由 $Q_{4l}$ 中的一阶预测范数，记号不含中心化。取一份固定的中性磁点词的实部 $A$，其各位置互异且避开原点，选得
$$
                  c_A=\langle Y(0) A\rangle>0.
$$
可行性来自径向稠密及球反演。用正的格点磁定标逐腿采样，记为 $A_n$，所以 $A_n$ 恰为一项正数乘整数荷余弦。在本节 $F$ 一律为有界、内部 $O(2)$ 不变且全格中心化的局部读数。记
$$
       \ell_n(F)=n^d\langle F A_n\rangle_c/c_A,\qquad
       N_n(F)=\max_{r\le k\le n}(k/n)^\epsilon k^d m_k(F).
$$
选 $\epsilon>0$ 使 $d+\epsilon<2$，且中性偶部在 $(d,d+\epsilon]$ 无能值。下文 $r$ 可取大于支撑半径的任一固定起点。

当 $n/r$ 充分大时，有与模板无关的 $C$ 和 $\omega(u)\downarrow0$ 使
$$
\begin{aligned}
       |\ell_n(F)|&\le C N_n(F),\\
       \sup_{n\le k\le2n}|\ell_k(F)-\ell_n(F)|
             &\le \omega(n/r)N_n(F),\\
       \sup_{n\le k\le 2n} k^d m_k(F)
             &\le C|\ell_n(F)|+\omega(n/r)N_n(F).                    \tag{2}
\end{aligned}
$$
第一条在各点各取一枚固定倍率小壳，由[分盒预测](../../../ising-to-o-n/work/xy-cft/stress/visitor.md#混合分离核)给出。后两条按[统一空隙的有限格点形式](../../../ising-to-o-n/work/xy-cft/stress/gap.md#有限格点上的统一形式)作反证。在 $n/r\to\infty$ 的列上，以 $n^dF/N_n(F)$ 取共同极限，分母为零时所有外配对本已为零。该读数满足局部预测次数 $d+\epsilon$ 的上界。由[可见有限能带](../../../ising-to-o-n/work/xy-cft/stress/energy.md#谱截断)，其对磁词的作用只能是 $L Y$，其中 $L$ 为 $\ell_n(F)/N_n(F)$ 的子列极限。$k/n\to a\in[1,2]$ 时同一作用给 $\ell_k(F)/N_n(F)\to L$，因为磁腿定标按 $\Delta$ 正规变化，而此点权的倍率恰被 $k^d$ 抵消。再扣去一份 $L Y$ 的缓缩磁实现。该实现的局部预测次数至多 $d$，见[低次向量放回原格](../../../ising-to-o-n/work/xy-cft/stress/singlebox.md#将低次可见向量放回原格)。差对一切分离磁词不可见，按[低次消失 (4)](../../../ising-to-o-n/work/xy-cft/screen/low.md#对完整原格测试恢复)，固定正比例的自由盒预测趋零。匹配单环版本直接用[两次切口](../../../ising-to-o-n/work/xy-cft/stress/closure.md#两次切口消去守恒向量)。这就给第三条，且给任意这些模板同时插入时的替换。

存在一枚宽度固定的基准 $U$ 使 $w(n)=\ell_n(U)>0$ 在充分大 $n$ 成立，$w$ 慢变，且对每个固定 $F$ 有实数 $\lambda_F$ 及公共的 $\eta>0$ 使
$$
         n^d m_n(F-\lambda_F U)
              +|\ell_n(F)-\lambda_F w(n)|\le C_F n^{-\eta}.
                                                                    \tag{3}
$$
说明基准的存在与一致性。取一张球内中性磁点词实部 $B_0$，其去真空部分投到 $d$ 层为 $c_0 Y$，$c_0>0$。原格宽度 $R$ 的实现记 $B_R$，候选基准为
$$
          U_R=R^{-d}(B_R-\langle B_R\rangle_c)/c_0 .
$$
取 $r=C_0R$，$C_0$ 充分大。由 $d$ 是底层，连续中心化模板在镜距 $l/R\gg1$ 上的反射范数至多 $C(l/R)^{-d}$，见[小球至平面](../../../ising-to-o-n/work/xy-cft/stress/radial.md#两个任意径向态的分离配对)。原格在 $r$ 处的预测用每腿的正边界磁化上界，得 $m_r(U_R)\le C r^{-d}$。再由[单镜传递 (11)](../../../ising-to-o-n/work/xy-cft/screen/crossbox.md#任意幂的传递)用大于 $d$ 的幂，与[基准的起点 (3)](../../../ising-to-o-n/work/xy-cft/stress/ratio.md#一枚基准)同理，得到所有充分大固定整数 $K$ 上
$$
            \ell_{K r}(U_R)\ge1/2,\qquad N_{K r}(U_R)\le C_1 .
$$
$C_1$ 不依赖 $K$，$R$ 的门槛可依赖 $K$。第一式先送 $R$ 再送 $K$，球内投影给极限一。这里只取固定数目互离的磁点。

用 (2) 的第二式及
$$
         N_{2n}(F)\le\max\{2^{-\epsilon}N_n(F),
                   C|\ell_n(F)|+\omega(n/r)N_n(F)\}.
$$
先取 $B_1\ge4\max(C,C_1,1)$，后取 $K$ 使 $B_1\omega(K)$ 充分小，再固定上述 $R$，取 $U=U_R$。于是 $N_n(U)\le B_1 w(n)$ 由 $Kr$ 向二倍半径归纳，倍间由 (2) 得同式放大两倍，且 $w(k)/w(n)\to1$ 在 $n\le k\le2n$ 一致。对 $r$ 起点足够大的任一固定 $F$，置 $D_n=F-\ell_n(F)U/w(n)$，$N_n(U)$ 只会因提高起点而减小。由 $\ell_n(D_n)=0$，有
$$
\begin{aligned}
  N_{2n}(D_{2n})&\le (2^{-\epsilon}+2B_1\omega(n/r))N_n(D_n),\\
   \left|\ell_k(F)/w(k)-\ell_n(F)/w(n)\right|
       &\le \omega(n/r)N_n(D_n)/w(k),\qquad n\le k\le 2n .
\end{aligned}
$$
正如[消去基准的倍增 (5)](../../../ising-to-o-n/work/xy-cft/stress/ratio.md#消去一份模板后的幂降)，取充分大的固定倍率起步，第一行严格收缩，收缩常数小于 $w(2n)/w(n)$ 的下界。按二幂求和得 (3) 与 $\lambda_F=\lim\ell_n(F)/w(n)$，倍间用第二行。对于支在一个指定有限盒的全部模板，可用公共起点，起始 $N$ 和误差常数均由固定常数乘 $\|F\|_\infty$ 上盖。对 $U$ 本身，$n^d U/w(n)$ 的局部预测次数为 $d$，因所有固定正比例下 $w$ 比趋一，归一化后 $A$ 测试恒一。由 (2) 的证明，$n^dF/w(n)$ 与所有其它这样的模板同时作互离读数，均可换成 $\lambda_F Y$。

## 一个局部有号测度

任意实局部 $F$ 先平均内部群，再减全格均值，按 (3) 定义 $\lambda(F)$。它亦可直接写成
$$
            \lambda(F)=\lim_n
               \frac{n^d}{c_A w(n)}\operatorname{Cov}_c(F,A_n).
                                                                    \tag{4}
$$
对每个固定有限盒，这给有界泛函，$\lambda(1)=0$，$\lambda(U)=1$。它在每个有限盒都是相对于 Haar 绝对连续的有限有号测度。确实取稍大固定盒 $D$，$A_n$ 最终在外，故 (4) 中可先将 $F$ 换成给定 $\partial D$ 后的内区条件期望。该条件核对内盒 Haar 密度有固定上界。因此 $|\lambda(F)|\le C_D\|F\|_{L^1(\mathrm{Haar})}$。这正是所需的绝对连续性，无需延成整格有限测度。

对任一固定最近邻键 $f$，量 $\lambda(E_f)$ 同为一个非负数 $a$。非负性用 Ginibre。相等性用上节的分离替换，固定格步平移在极限中对连续位置不作移动，格点立方像在 $Y$ 上作用为恒等，故各取向相同。此处未要求外测试 $A$ 有立方对称性。

## 将固定减键保留下来

要点是 $a$ 严格正。反设 $a=0$。取任何有限键集 $D$，$0\le u_f\le\beta_c$，$W=\exp(-\sum_{f\in D}u_f E_f)$。在这批键上减去 $s u_f$ 后的期望记为 $\langle\cdot\rangle_s$，$0\le s\le1$。由[局部降耦合 (8)](../../../ising-to-o-n/work/infrared/sharpness/extension.md#有限降耦合下的相等传递)的平方展开，对同一远端单个整数荷余弦 $A_n$ 有
$$
      0\le\operatorname{Cov}_s(E_f,A_n)
        \le e^{2\sum_{g\in D}u_g}\operatorname{Cov}_c(E_f,A_n).
$$
具体在有限盒中将协方差乘配分平方，每项为两份角变换后相同正弦积分之平方乘非负耦合单项。减键只减小分子，分母之比给出所写常数。正定标不改变比较，再取自由极限。于是
$$
  \frac{\operatorname{Cov}_c(W,A_n)}{\langle W\rangle_c}
    =\langle A_n\rangle_1-\langle A_n\rangle_0
    =-\sum_{f\in D}u_f\int_0^1\operatorname{Cov}_s(E_f,A_n)\,ds .
$$
乘 (4) 的因子，右端趋零。故 $\lambda(W)=0$ 对每一张这样的表成立。由有限维紧支撑 Laplace 变换的唯一性，$\lambda$ 推到 $(E_f)_{f\in D}$ 后为零测度。

取足够大的有限立方体内全部键。由[方格确定角差](../../../ising-to-o-n/work/infrared/sharpness/extension.md#方格确定角差)，几乎处处四条边的余弦确定一张方格的有向角差至同时反号。共边的方格必须取同一号，故全部角只能相差整体 $O(2)$ 作用。例外集对 Haar 为零，也就对 $\lambda$ 的全变差为零。因此任一内部群不变的有界模板都被 $\lambda$ 湮灭，尤其 $\lambda(U)=0$，矛盾。

最后 $a>0$，(3) 的分离核及双点归一给
$$
                 p_R\sim a R^{-d} w(R) .
$$
预测上界已由 (2)–(3) 给出。反向用距离 $20R$ 的两枚平行键，各预测到半径 $R$ 再分盒，得到 $p_{20R}^2\lesssim h(R)^2$。慢变给 (1)。
