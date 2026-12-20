# 正磁化球面态中冻结投影后的 Ising 截断二点

取 $\mathbb Z^3$ 最近邻零场单位球面模型，$2\le N<\infty$，$0<\beta<\infty$。设 $\nu$ 为平移遍历 Gibbs 态，磁化 $me$ 的长度 $m>0$ 在所有平移不变 Gibbs 态中最大。固定单位向量 $u$，选取其正反使 $h=m(e\cdot u)>0$。记
$$
 X_i=u\cdot s_i=a_i\sigma_i,\qquad
 Y_i=s_i-X_i u,\qquad a_i=(1-|Y_i|^2)^{1/2},\quad
 \sigma_i\in\{-1,1\}.
$$
以下给定的 $Y$ 包括全格各点。在 $N=2$，这是给定垂直于 $u$ 的一个坐标。各 $a_i$ 几乎必为正。

**定理。** 存在 $c,C>0$，仅依赖 $\beta,N,h$，使
$$
 \begin{aligned}
 0\le \mathbb E_\nu\operatorname{Cov}_\nu(X_i,X_j\mid Y)
 &\le \mathbb E_\nu\operatorname{Cov}_\nu(\sigma_i,\sigma_j\mid Y)\\
 &\le C\exp(-c |i-j|_\infty^{1/4}).                                \tag{1}
 \end{aligned}
$$
若 $\beta$ 限于 $(0,\infty)$ 的一个紧区间，则可取
$$
 \sum_j\mathbb E_\nu\operatorname{Cov}_\nu(\sigma_0,\sigma_j\mid Y)
       \le \exp\left(C_N h^{-4}\right),                            \tag{2}
$$
其中 $C_N$ 也允许依赖该区间。特别地，对有限支撑实权 $b$，
$$
 \mathbb E_\nu\operatorname{Var}_\nu\left(\sum_i b_i X_i\mid Y\right)
             \le C_{\beta,N,h}\sum_i b_i^2 .                        \tag{3}
$$
因此对每个固定实 Schwartz 测试，$R^{-5/2}$ 归一化的 $X$ 场与其给定 $Y$ 的条件均值之差的二阶矩为 $O(R^{-2})$。全场协方差还含条件均值的协方差，(1) 不控制这一项。特别在 $u$ 斜交于 $e$ 时，$X$ 本身可有非零横向长波。证明也没有给出 $h=0$ 时的衰减结论。

## 固定环境的正边界选择

给定投影 $Y$，符号满足最近邻 Ising 规格，强度为 $J_{ij}=\beta a_i a_j$。这是把原 Gibbs 更新再条件于内部投影得到的等式。每个环境取该规格的全正边界态 $\lambda_Y$，是有限正边界盒的极限。外端振幅也取实际环境值。正边界态的存在、可测性、平移协变性及对任意符号 Gibbs 态的随机支配均由[单调更新](signal.md#对正边界态验证平均条件)得到，逐环境不需均匀正下界。

保持 $Y$ 边缘并用 $\lambda_Y$ 替换条件符号律，所得联合态仍为平移不变 Gibbs 态。简述[平稳替换](../resample.md#只替换未观察坐标)的证明。固定 $Y$，新旧两种符号律在有限立方体 $Q$ 中由相同的内边权、不同的边界符号混合给出，故归一化密度比至多 $e^{4\beta|\partial_E Q|}$。积分 $Y$ 后同一上界适用于 $Q$ 内完整自旋律。取有界实柱函数 $F$、固定小区域 $D$，写 $Z=F-\gamma_D F$，$\gamma_D$ 是原球面 Gibbs 更新。将 $Z$ 的 $k\ge c|Q|$ 个平移排入 $Q$，各窗含更新区域和外邻层，互不相邻。在原态给定全部更新区外自旋后，$Z_l$ 条件独立、有界且条件均值为零。对 $|t|\le1$，新态 $\widetilde\nu$ 满足
$$
 \exp(tk\widetilde\nu Z)
 \le \widetilde\nu\exp(t\textstyle\sum_l Z_l)
 \le \exp(4\beta|\partial_E Q|+C_F kt^2).
$$
先放大 $Q$，再从两侧令 $t\to0$，得 $\widetilde\nu Z=0$。

替换只改变磁化的 $u$ 分量，且使其由 $h>0$ 变为不小于 $h$ 的数。最大长度迫使取等。因为 $a_i>0$，条件符号均值逐环境逐点取等。由随机序即得条件律恰为 $\lambda_Y$。例如对任一有限窗符号函数 $F$，取充分大的 $C$ 使 $C\sum_i\sigma_i\pm F$ 均递增，和只取窗内点。两次使用随机序给两律的 $F$ 期望相等。

## 共享环境的两份符号

用[自旋估计](signal.md)的记号 $\mathcal E(b)$。对 $X_i$ 有相同的次高斯估计
$$
 \nu\exp\left(\sum b_i(X_i-h)\right)\le \exp(C\mathcal E(b)/\beta).
                                                                    \tag{4}
$$
在该文的周期位移证明中把边差换为向量差，位移换为 $w_e u$，高斯核按各坐标取内积核之积即可。球面紧致，最大值和积分形式的 Cauchy 不等式仍成立。周期传递和散开单点的流只作用在 $X$ 上。立方体均值的二阶收敛可直接在平移的 Hilbert 空间表示中证明。各坐标平移差 $F-T_i F$ 的线性张成的正交补是公共不变函数空间，遍历性给出常数。对每个平移差，立方体平均只留下边界差，二阶范数趋零。以平均算子的收缩性作闭包即可。

固定非空有限集 $U$，记 $n=|U|$、$S=\sum_{i\in U}X_i$、$M_i=\lambda_Y X_i$、$M=\sum_{i\in U} M_i$。条件于同一个 $Y$，独立取两份 $\lambda_Y$ 样本，用撇号表示第二份。则
$$
 \Pr\left(\sum_{i\in U} X_iX'_i\le0\right)
       \le 2\exp\big(-c\beta h^4n^2/\mathcal E(\mathbf1_U)\big).      \tag{5}
$$

先证固定环境下的估计，记 $F_Y(t)=\lambda_Y e^{t(S-M)}$。给定 $|d_i|\le1$，对所有实 $t$，
$$
 \lambda_Y\exp\left(t\sum_{i\in U} d_i(X_i-M_i)\right)
                \le [F_Y(2t)F_Y(-2t)]^{1/2}.                      \tag{6}
$$
固定环境的正关联可由有限图归纳证明。条件于末点后使用较小图的正关联，条件均值随末点递增则由单调更新得到，最后使用单点的正关联。局部极限保留此性。对 $0\le d_i\le1$，将系数 $d_i$ 与 $1-d_i$ 的两个中心指数相乘，二者同向单调，后一个期望由 Jensen 至少为一，故前一个期望至多 $F_Y(t)$。一般 $d_i$ 分正负部分再用 Cauchy 得 (6)。

固定第二份样本，用 (6) 于 $d_i=X'_i$。再用 (6) 于 $d_i=M_i$，积分第二份，得
$$
 (\lambda_Y\otimes\lambda_Y)\exp\left(
            t\sum_{i\in U}(X_iX'_i-M_i^2)\right)
                   \le F_Y(2t)F_Y(-2t).
$$
右边的两个条件中心因子抵消。把两者的中心都写成 $nh$，用 Cauchy 及条件 Jensen，环境平均至多
$$
           [\nu e^{4t(S-nh)}\,\nu e^{-4t(S-nh)}]^{1/2}
                \le \exp(C' t^2\mathcal E(\mathbf1_U)/\beta).
$$
另一方面，$M$ 是 $S$ 的条件期望，故 (4) 与 Jensen 给
$\Pr(M<nh/2)\le\exp(-c\beta h^2n^2/\mathcal E(\mathbf1_U))$。其余情形有 $\sum M_i^2\ge nh^2/4$。取负 $t$ 优化上述指数界即得 (5)。

## 在有限图上读出鬼簇

仍先按真实的 $\nu$ 抽取 $Y$，再在有限格盒 $\Lambda$ 中对该环境取正边界符号律 $\lambda_{\Lambda,Y}$。使用[二值边图](finite.md#二值边图与开边)的构造，边参数为 $\tanh J_{ij}$，边界处合并鬼边时将相应的 $J$ 相加。固定两点 $x,y$，记 $G_{xy}(Y)=\lambda_{\Lambda,Y}(\sigma_x\sigma_y)$，给定 $Y$ 的两图概率为 $\Pr_Y$。对有限 $U$ 用该文 (5) 的证明，将簇符号和换为带权和 $\sum_U a_i^2\eta_i$。当 $K$ 避开 $U$ 时仍关于零对称，故
$$
 \mathbb E_Y\left[G_{xy}(Y)\Pr_Y(K\cap U=\varnothing)\right]
 \le 2\mathbb E_Y(\lambda_{\Lambda,Y}\otimes\lambda_{\Lambda,Y})
                 \left(\sum_{i\in U}X_iX'_i\le0\right).
$$
对固定 $U$，右边先逐环境取有限组符号的概率极限，再用有界收敛和 (5)。左边取上极限即得
$$
 \limsup_\Lambda \mathbb E_Y[G_{xy}(Y)\Pr_Y(K\cap U=\varnothing)]
        \le 4\exp\big(-c\beta h^4 |U|^2/\mathcal E(\mathbf1_U)\big).  \tag{7}
$$
这里没有对有限盒 $Y$ 的近似边缘作条件分布交换。

## 小振幅盒与逐盒接通

令 $L=|x-y|_\infty\ge2r$，用[分散的盒](path.md#分散的盒)的 $k>(L/(32r))^{1/4}$ 及至多 $C_0^k$ 族盒。每族有 $k$ 个不交半径 $r$ 盒。固定一族，若至少 $k/4$ 个盒不触及鬼簇，就有这些盒的某个并集 $U$ 避开鬼簇，且 $|U|\ge k(2r+1)^3/4$、$\mathcal E(\mathbf1_U)\le C_1 r^2|U|$。如[有限图证明](finite.md#未触及的盒)用 (7) 对所有族和子族求和，取
$$
       r=\lceil C_\beta h^{-4}\rceil
$$
且常数充分大，使这一坏事件乘 $G_{xy}(Y)$ 的平均概率上极限至多 $4e^{-k}$。当 $\beta$ 在指定紧区间内时可用同一个常数。

在每盒内对每对有序顶点预置一条简单最短路，例如依次沿三个坐标走。每条至多 $6r$ 步。称盒为坏盒，若某条预置路 $\gamma$ 满足 $\sum_{i\in\gamma}\log(1/a_i)>Ar$，这里按路径顶点求和。原 Gibbs 单点条件密度相对于球面均匀律至多 $e^{12\beta}$，而球面投影 $u\cdot s$ 在 $[-1/2,1/2]$ 上有界密度。于是 $a_i^{-1/2}$ 的单点条件期望有一致上界 $B_{\beta,N}$。对 $b$ 个不同盒内各指定一条路，所有路均违反上述界的概率至多 $[B_{\beta,N}^{6r+1}e^{-Ar/2}]^b$，因为顶点互异，逐点条件后用指数 Markov 不等式即可。故任一族中至少 $k/4$ 个坏盒的事件，在所有族上取并后概率至多
$$
         (2C_0)^k\big[(2r+1)^6 B_{\beta,N}^{6r+1}e^{-Ar/2}\big]^{\lceil k/4\rceil}.
$$
取 $A=A_{\beta,N}$ 充分大使该界对全部 $r\ge1$ 至多 $e^{-k}$。此估计针对原环境边缘，因 $0<G_{xy}(Y)\le1$，加权后仍适用。

给定 $Y$ 及两张奇边图，按[逐盒揭示](finite.md#从鬼点逐盒揭示)固定路径和一族盒。先把坏盒的内部边全部揭示，只保留其余盒供探索。每次新触及一个保留盒，先从已到达的盒内顶点中取一点，从盒中路径点取一点，再揭示全部内部边。两点间预置路的 Bernoulli 边全成功时就已接通。由 $\tanh(\beta a_i a_j)\ge a_i a_j\tanh\beta$，这次成功的条件概率至少为
$$
              q=(\tanh\beta)^{12r}e^{-4Ar}.
$$
若上述两种坏事件都未发生，至少半数盒既触及鬼簇又保留给探索。路径没有接到鬼点时，至少 $\lceil k/2\rceil$ 次保留盒的检查均未全成功。由有限图证明的归纳界，其概率至多 $(1-q)^{\lceil k/2\rceil}$。这一步也没有先条件于两种坏事件的补集。

使用[有限图恒等式 (4)](finite.md)，逐环境取正边界符号极限，再用有界收敛，得到
$$
  0\le \mathbb E_Y\operatorname{Cov}_{\lambda_Y}(\sigma_x,\sigma_y)
       \le 5e^{-k}+\exp(-q k/2).
$$
乘入 $0\le a_xa_y\le1$ 给 (1) 的第一项。对格点求和至多 $C r^3 q^{-12}$，例如按 $j\le q(L/r)^{1/4}<j+1$ 分组求和。由 $\log(1/q)\le C_{\beta,N}r$ 得 (2)。最后对每个位移用 Cauchy 不等式给 (3) 及其 Schwartz 推论。
