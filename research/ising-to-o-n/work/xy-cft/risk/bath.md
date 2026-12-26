# 任意交错号重权下的热浴能量比较

三维最近邻 XY，取任意有限子图及 $0\le J_{ij}\le13/25$。可另给图外邻点任意固定自旋，仍按每点总共至多六条边计。记其 Gibbs 律为 $\mu_0$。取[固定的交错真号](binary.md)，偶点第一分量，奇点第二分量。在 $\mu_0$ 上乘任意非负函数 $w(R)$ 再归一，所得律记为 $\mu$，其真号边缘为 $\nu$。只要求归一化常数为正，允许固定某些真号或其任意联合函数。以下为研究推导，待复核。

## 两个方向

写
$$
 \begin{aligned}
     \mathcal E_\mu(g)&=\sum_i
                 \mathbb E_\mu\operatorname{Var}(g\mid s_{\ne i}),\\
     \mathcal E_\nu(f)&=\sum_i
                 \mathbb E_\nu\operatorname{Var}(f\mid R_{\ne i}),\\
            Pg(R)&=\mathbb E_\mu[g\mid R],\qquad If(s)=f(R(s)).
 \end{aligned}
$$
$P$ 对每份有正概率的 $R$ 都是原来的半圆 Gibbs 条件期望，与 $w$ 无关。存在绝对常数 $C$，对所有平方可积的实函数有
$$
 \boxed{\begin{aligned}
      \mathcal E_\mu(If)&\le\mathcal E_\nu(f),\\
      \|g-IPg\|_{2,\mu}^2+\mathcal E_\nu(Pg)
                                   &\le C\mathcal E_\mu(g).
 \end{aligned}}                                                     \tag{1}
$$
不需要真号重权后的单点概率离零、一有下界。给定稀有的端状态、给定一张任意长的报告表都允许，只要重权全部通过 $R$ 完成。

第一式因为给定 $s_{\ne i}$ 比只给出 $R_{\ne i}$ 更细。在第二式中，记 $\mu_r=\mu_0(\cdot\mid R=r)$，
$$
           d_i(r)^2=\mathbb E_{\mu_r}
                         \operatorname{Var}_{\mu_r}(g\mid s_{\ne i}).
$$
由[半圆条件模型的协方差估计 (6)](../../embedding/association/bit.md#从单边估计到任意边界)，取 $B_{ij}=0.166\,\mathbf1_{\{i\sim j\}}$、$M=(1-B)^{-1}$，
$$
             \operatorname{Var}_{\mu_r} g
                     \le d(r)^{\mathsf T} M d(r)
                     \le 250\sum_i d_i(r)^2 .
$$
对 $r$ 积分，右侧至多 $250\mathcal E_\mu(g)$，因为多给出 $R_i$ 后单点方差只减小。这给 (1) 的均方项。

## 翻动一枚号

固定 $i$，先给 $R_{\ne i}=r_*$。若下一号已确定，此点对 $\mathcal E_\nu$ 无贡献。否则两种补全 $r_+,r_-$ 在该条件下的概率为 $p_+,p_-$。记 $S=s_{\ne i}$，两种补全中 $S$ 的概率为 $\rho_+,\rho_-$。在 $S$ 给定后，本点的条件角密度正比于
$$
           \mathbf1_{\{R_i=\pm\}} e^{H_i(S)\cdot s_i},\qquad
                          |H_i(S)|\le6\cdot13/25.
$$
因而 $d\rho_-/d\rho_+=b_i(S)$ 在两个固定正常数之间，只依赖 $i$ 的邻点和一个归一化常数。两种补全在给定 $S$ 后的概率 $\pi_\pm(S)$ 分别与 $p_\pm$ 相差至多固定倍数，即使 $p_\pm$ 之一很小也成立。

定义 $a_\pm(S)=\mathbb E_{\mu_{r_\pm}}[g\mid S]$。有
$$
     Pg(r_+)-Pg(r_-)
         =-\operatorname{Cov}_{\mu_{r_+}}(g,b_i)
                      +\int(a_+-a_-)\,d\rho_- .                    \tag{2}
$$
第二项平方乘 $p_+p_-$，由 Jensen 及上述概率比较，至多
$$
       C'\mathbb E_\mu[\pi_+(S)\pi_-(S)
                         |a_+(S)-a_-(S)|^2\mid R_{\ne i}=r_*]
          \le C'\mathbb E_\mu[
                 \operatorname{Var}(g\mid S)\mid R_{\ne i}=r_*].
$$
此处使用 $R_{\ne i}$ 本身是 $S$ 的函数，以及全方差分解。

对第一项用同一半圆条件协方差界，
$$
        |\operatorname{Cov}_{\mu_{r_+}}(g,b_i)|
                    \le C'\sum_j\sum_{k\sim i} M_{kj}d_j(r_+).
$$
将其平方乘 $p_+p_-\le p_+$，再按 $r_*$ 积分，至多为
$$
             C''\mathbb E_{r\sim\nu}
                       \left|\sum_{k\sim i}(Md(r))_k\right|^2 .
$$
原邻接矩阵的二范数至多六，$M$ 的二范数至多 $250$。故后式对 $i$ 求和至多 $C'''\mathcal E_\mu(g)$。将 (2) 两部分合并即证 (1)。

## 低谱

以 $D_\mu,D_\nu$ 记两种单位速率非负热浴生成元，$n_\rho(t)$ 记 $\mathbf1_{[0,t]}(D_\rho)$ 的秩，含常数。存在绝对常数 $C_1,c_1>0$ 使
$$
                    n_\nu(t)\le n_\mu(t)\le n_\nu(C_1t),
                                  \qquad 0\le t\le c_1.             \tag{3}
$$
左侧经等距提升 $I$ 及 (1)。右侧在 $\mu$ 的所列低谱子空间上有 $\|Pg\|^2\ge(1-Ct)\|g\|^2$，故 $P$ 单射，且 $Pg$ 的 Rayleigh 商至多 $Ct/(1-Ct)$，取 $Ct\le1/2$ 即可。这里不要求原格热浴的全部谱离散。特别两种热浴的零空间维数相同，趋零的低能级按固定常数比较。

对 $0\le g\le1$，$0\le Pg\le1$，方差之差正是 (1) 的均方项。因此排除常方差、能量 $O(L^{-2})$ 的函数对这两类热浴等价。若权重含一般角函数，则给定 $R$ 的半圆律会改变，本比较并不自动适用。
