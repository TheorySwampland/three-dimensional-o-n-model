# 删线后的随机维数球面模型

三维最近邻单位球面模型，固定有限整数 $N\ge2$，$s=\log\beta$。取[无色平衡图](../ordering/equilibrium.md) $G\sim\Pi_s$，每条双向无限路径独立以概率 $r\in[0,1]$ 标红，全部有限环不标。令 $R$ 为只取红线保序压紧后的图，$B$ 为余图。记
$$
              u_x=n_x(R),\quad b_x=n_x(B),\quad d=i(\Pi_s).
$$
$R$ 的律记为 $\lambda_r$。它平移遍历，证明与[保留图的遍历性](../ordering/quenched.md#独立删线后再插入)相同。以下为研究证明，待复核。

现在**给定红图**。在点 $x$ 取 $N+2u_x$ 维单位球面的均匀概率，只保留前 $N$ 维 $\sigma_x$，记此先验为 $\omega_{u_x}$。各点相互作用只涉及 $\sigma$。令
$$
  Z_D(u,t)=
     \int \exp\!\left(e^t\sum_{\{x,y\}\subset D,\ x\sim y}
                   \sigma_x\cdot\sigma_y\right)\prod_{x\in D}d\omega_{u_x}.
$$
和[固定余图的插线压强](../ordering/quenched.md)相比，现在求和的图允许有任意有限环。也区别于[标量条件模型](../../phase-diagram/palette.md)，没有在删去的轨道中加入任何有限环，残余相互作用仍有全部 $N$ 个分量。

## 体压强与能量

写 $P_r(t)=\lim_D |D|^{-1}\mathbb E\log Z_D(u,t)$，取边长趋于无穷的立方体。极限存在，在 $t=s$ 可微。用[点记录的自由能](../ordering/equilibrium.md#平衡律唯一)，对所有实数 $t$ 有
$$
 \boxed{\quad
    P_r(t)+\mathcal F_t(\lambda_r)\le p(t),\qquad
    P_r(s)+\mathcal F_s(\lambda_r)=p(s),\qquad
    P_r'(s)=p'(s)-r d .
      \quad}                                                        \tag{1}
$$
特别地，对任何以 $\lambda_r$ 为环境边缘的平移不变联合律，若给定 $R$ 后 $\sigma$ 服从 $t=s$ 时的全格 Gibbs 规格，则
$$
       \boxed{\quad
       \beta\sum_{j=1}^3\mathbb E(\sigma_0\cdot\sigma_{\mathbf e_j})
                                     =p'(s)-r d .
        \quad}                                                       \tag{2}
$$
联合态及其遍历分量的分类见[固定环境的磁化长度](state.md)。

**上界。** 极限存在只需分块时按每条切边至多 $e^t$ 的对数损失和环境的平移不变性。也有沿立方体的几乎处处收敛，固定分块尺度用全部平移相位平均再用遍历定理即可。

用[正反拼接](../ordering/palette.md#正反拼接)做一个参考环面。取边长 $L$ 的立方体 $D$，令 $J$ 为 $R$ 的向外半边数表，给定 $J$ 取八份独立的 $R_D$，按相邻面镜射到边长 $2L$ 的偶周期盒。在公共面将同编号半边直接相接。红图在每一份 $D$ 内没有完整环，故拼好的每条红环都经过接缝。由 $\mathbb E|J|=O(L^2)$、单点熵有限，红图熵为
$$
                  8H(R_D)-7H(J)=8H(R_D)-O(L^2).
$$
每盒按 $Z_D(u,t)$ 的配对展开抽一份只在盒内的蓝图，各盒条件独立。它的图权为
$$
      \frac{N^{\#\text{蓝环}}\exp(t\sum_{x\in D} b_x)}
           {\prod_{e\subset D}k_e^B!\prod_{x\in D}D_{N+2u_x}(b_x)} .
$$
两图在各边均匀交错编号。忘色后由哪些环通过接缝可以精确恢复颜色，交错熵恰抵消边阶乘的改动，点分母由 $D_N(u+b)=D_N(u)D_{N+2u}(b)$ 合并。红环在原真空权中还可获每环 $\log N$，作下界时可丢弃。因此以此输出律试验原真空压强，除以体积送 $L\to\infty$ 得 (1) 第一个不等式。

**达到等号。** 改从原来真实分拆的 $(R_D,B_D)$ 出发。蓝图删去向外半边，在内边界用[树上接回](../../phase-diagram/variational.md#二把平移不变图的出盒段接为一条返回游走)，不改红表。输出是容许的盒内蓝图。完整内环保留，按点均摊的有限环奖励至多损失跨界副本数乘 $\log N$。对数权的其它损失期望为表面积阶，由 $R,B$ 的单点矩即可。条件熵至少为 $H(B_D\mid R_D)-H(B_{\partial D})$。于是有限盒的熵变分下界给
$$
   P_r(s)\ge h(B\mid R)+s\mathbb E b_0+(\log N)c(B)
       -\mathbb E\log D_{N+2u_0}(b_0)
       -\sum_{j=1}^3\mathbb E\log(k_{\{0,\mathbf e_j\}}^B!).
$$
与 $\mathcal F_s(\lambda_r)$ 相加恰为 $p(s)$，因为[平衡图的独立删线](../ordering/thinning.md#增量差至少含两类路径碰到同一点的代价)满足均匀交错。由图展开，$P_r$ 凸。又 $\mathcal F_t(\lambda_r)$ 对 $t$ 仿射，斜率为 $r d$。在可微的 $p$ 下接触即得 (1) 末式。

最后设 $Q$ 为 (2) 的联合律。给定 $R_D$，其内区自旋边缘相对自由盒 Gibbs 律的对数密度绝对值至多 $C|\partial D|$。确实给定整个环境及盒外自旋后，只有跨界相互作用的变化，每条绝对值至多 $\beta$，再平均即可。以该边缘试验任意 $t$ 的自由配分，减去 $s$ 的值，得
$$
     P_r(t)-P_r(s)\ge(e^t-e^s)
              \sum_{j=1}^3\mathbb E_Q(\sigma_0\cdot\sigma_{\mathbf e_j}).
$$
取双侧导数得到 (2)。

## 零相对熵率的判据

记 $\gamma_D^u$ 为 $Z_D(u,s)$ 中的自由 Gibbs 概率。上述联合 Gibbs 条件对平移不变联合律等价于
$$
        \liminf_D |D|^{-1}\mathbb E
              D_{\rm KL}\big(Q(\sigma_D\mid R_D)\Vert\gamma_D^u\big)=0 .
                                                                    \tag{3}
$$
正向已证。反向在 $D$ 中按正密度放置互不相邻的小盒，先保留各小盒以外的全部资料，按相对熵链式法则，剩余熵至少是各小盒条件熵差之和，因为参考律此时为乘积。更明确地，给每个小盒只保留固定大的相邻窗内的环境和小盒外自旋，参考条件核不变，由条件平均后熵的凸性，以上和仍下界于逐盒使用所保留资料的条件相对熵之和。取各小盒间距大于相邻窗直径即可。故每份固定窗条件相对熵为零，再令相邻窗增大，得到给定全部环境的 Gibbs 条件。这一论证也允许环境含有额外的平稳资料，要求盒内的 $u$ 可由所保留的环境窗确定即可。
