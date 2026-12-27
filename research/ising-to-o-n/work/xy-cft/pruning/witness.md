# 沿含根分枝只展开一次超过名额的层

**固定字母上的推导，待复核。** 采用[逐个父格限制次数](../sampling/branch.md)的固定 $b$ 进网格 $\mathscr G$，取 $\max(9,D)\le d<b$，$\alpha=\log_b d<1$。对[真实根差](filter.md)给出按第一次展开的位置分配的势。该势产生对应胞内的全部改字差。改胞外时，可将误差精确写成两只互不包含的胞上的项，且每只胞都至少占用 $d+1$ 个孩子。以下不把配对的两只胞当作独立。

## 一条分枝

对每个胞 $C$ 取 $\mathcal F_C$ 为[位集过滤 (1)](../multiplication/sieve.md#允许的位集)只在 $C$ 中求和的版本，限制到 $C$ 为止。$\mathcal F_{\{x\}}=P_x$，沿用 $J_x=1-P_x$，$J_S=\prod_{x\in S}J_x$。对上层胞取
$$
       G_C=\mathcal F_C-\prod_{T\in\mathrm{ch}(C)}\mathcal F_T
          =-\sum_{\substack{L\subset\mathrm{ch}(C)\\|L|>d}}
                          \prod_{T\in L}(\mathcal F_T-1).
                                                                  \tag{1}
$$
$\mathrm{ch}(C)$ 是所有孩子。第一项 $\mathcal F_C$ 把右侧积中至多占用 $d$ 个孩子的部分保留，故得等式。$G_C$ 的每个 $J_S$ 系数都要求 $S$ 在 $C$ 中占用至少 $d+1$ 个孩子，在 $C$ 的所有严格子胞中仍遵守原名额。因而
$$
   \operatorname{diam}_\infty S\ge b^{k-1}
                      \quad(C\text{ 在第 }k\text{ 层}).
$$
直径小于此量只能占用至多八个孩子。

以下只需每个有限集都能被一只胞包含。独立均匀选取逐层平移余类时这几乎必然成立，因为任意固定盒越过第 $k$ 层胞界的概率为 $O_{\rm box}(b^{-k})$。对胞 $C$，从 $C$ 上溯到任意高层，每次把当前胞的全部兄弟胞收进 $\mathcal B(C)$，不再分拆这些兄弟。于是 $\mathcal B(C)$ 不交并覆盖 $C^c$。写
$$
         W_C= G_C\prod_{T\in\mathcal B(C)}\mathcal F_T .
$$
先在有限柱上操作即可。将 $\mathcal F_{\mathscr G}$ 按含 $x$ 的孩子用 (1) 逐层向下展开，最后一项有 $P_x$。所以对有限柱 $V$，
$$
     \nabla_x\mathcal F_{\mathscr G} V
                            =\sum_{C\ni x}\nabla_x W_C V .          \tag{2}
$$
此处及下文 $\nabla_x$ 逐一取任意字母对参考字母的差。式 (2) 的胞求和不包括零层。

## 直接定义胞上的势

沿用[改写组 (1)](filter.md#每一组位置的权)的 $B_S$，即在有限盒上把闭合根差 $h$ 积成作用量 $V$ 后作 $J_S V$，盒含 $S$ 即可，不要求有整格的作用量。记 $W_C=\sum_S w_C(S)J_S$，定义
$$
          H_C=\sum_{S}w_C(S) B_S .
$$
令 $z_C$ 为 $C$ 的中心。有统一的 $L^p$ 层分解，按以 $z_C$ 为心的盒计，
$$
   H_C=\sum_{r\ge c_b b^k} H_{C,r},\qquad
      \operatorname{supp}H_{C,r}\subset z_C+B_r,\qquad
      \|H_{C,r}\|_p\le C e^{-c r}.                                 \tag{3}
$$
常数只用 $b,d$、单点下界及 $h$ 的指数层尾，允许右侧乘共同大小因子。

事实上 $S$ 中在 $C$ 内选一枚 $i$，以 $J_{S\setminus\{i\}}g_i$ 表 $B_S$。$g_i$ 是 $h$ 对第 $i$ 枚字母作中心化的版本。以 $i$ 为心半宽 $l$ 的一层只用 $S\subset i+B_l$，故 $l\ge b^{k-1}/2$，该层以 $z_C$ 为心只需 $r\le C_b l$。为估计可选位数，取与 $1+l$ 同阶的上层胞覆盖该盒，至多固定张。在一张这样的胞中，除从 $C$ 向上到该胞的路径外，全部小胞都守原名额。若边长 $b^m$，可选位数至多
$$
                b^3\sum_{a=0}^{m}d^a \le C_b d^m .
$$
其他覆盖胞同样成立，若覆盖胞严格在 $C$ 内更可直接用原名额。每个系数模至多一，因为兄弟胞不交且在各胞内占用的孩子唯一确定。取所有 $i$、所有 $S$ 的费用和改写的 $p$ 阶代价至多为
$\exp(C_b(1+l)^\alpha\log(2+l))$，
严格小于指数层尾的任意固定一段。得 (3)。

同样计数可给有限盒内每个固定根作差。用[逐组恒等式 (1)](filter.md#每一组位置的权)，(2) 对闭根即为
$$
              (\mathcal H_{\mathscr G}h)_x
                         =\sum_{C\ni x}\nabla_x H_C .              \tag{4}
$$
具体地，$J_S$ 在改根后变成 $J_{S\setminus\{x\}}$。对任一 $S$ 的系数可在包含 $S\cup\{x\}$ 的大胞上完成 (2)，再用上述绝对收敛。这里 $\mathcal H_{\mathscr G}$ 取[原表的根过滤](../multiplication/sieve.md#允许的位集)。

## 两只互不包含的胞

在 $x\notin C$ 时，$\mathcal B(C)$ 中恰有一只胞 $T_*$ 含 $x$。沿 $T_*$ 中含根分枝继续用 (1)。若 $A\subseteq T_*$ 是一只非零层胞，令 $\mathcal B(A;T_*)$ 为从 $A$ 上溯到 $T_*$ 时收到的兄弟，不再越过 $T_*$。所得的两胞算子为
$$
     W_{C,A}=G_C G_A
       \prod_{T\in\mathcal B(C)\setminus\{T_*\}}\!\mathcal F_T
       \prod_{T\in\mathcal B(A;T_*)}\mathcal F_T .
$$
这是对称的。实际上除 $C,A$ 以外，用的正是能在不交于这两只胞的条件下取到的极大胞。与 $H_C$ 同样把 $J_S$ 换成 $B_S$，定义 $H_{C,A}$。于是
$$
        \nabla_x H_C
           = \sum_{\substack{A\ni x\\ A\cap C=\varnothing}}
                                      \nabla_x H_{C,A},\qquad x\notin C .
                                                                    \tag{5}
$$
若 $C,A$ 分别为第 $k,l$ 层，$H_{C,A}$ 的 (3) 还可把起始半径改成
$c_b\max(b^k,b^l,|z_C-z_A|_\infty)$。确实 $S$ 在每一只指定胞中都占用超过 $d$ 个孩子，覆盖计数只把一条路径改成两条路径。对 $A,C$ 求和时，在给定根及半径下可选胞对数只付固定次多项式。

写 $\partial_{\mathscr G}\sum_C H_C$ 表对这些胞势求总改字差。由 (4)–(5) 得
$$
    \boxed{\qquad
     (\mathcal H_{\mathscr G}h)_x
       =\nabla_x\sum_C H_C
          -\sum_{\substack{A\ni x,\ C\cap A=\varnothing}}
                                 \nabla_x H_{C,A}.
        \qquad}                                                     \tag{6}
$$
第一项在网格上平均就是普通局部势的梯度。第 $k$ 层的每胞函数先以胞中心移至原点，在该原点为该层胞中心的条件下平均，再乘 $b^{-3k}$，按层求和。理由是任意固定点作为第 $k$ 层中心的概率为 $b^{-3k}$，而其余位置和与位置权的可和性由 (3) 给出。两胞项中若也将改根范围从 $A\cup C$ 放到整格，仍有一次根落在两胞之外的误差。继续下降可写成三胞项。

这给出了把任意固定次数的胞外误差改成更高次数的递推。每次多指定一只占用超过 $d$ 个孩子的胞，只有固定次数时才有上述共同指数层尾。若在半宽 $r$ 的盒里允许任意多只低层胞，单靠不交可有 $O(r^3)$ 只，前面的次线性上盖不再成立。尚未由 (6) 给出全部根的局部势。
