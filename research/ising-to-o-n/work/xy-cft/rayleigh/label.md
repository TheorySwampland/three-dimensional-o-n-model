# 固定一次白表上的有限阶正交检验

**原格条件定理，研究推导待复核。** 取[共同标签的壳上预测](../screening/gradient.md)的三维临界自由 XY、两片 $F,G$、余面真角 $Z$、壳 $D=Q_{2R}\setminus Q_R$ 与 $X_R$，沿该文的格距序列和超滤。这里把增长精度的标量弱 Poincaré 问题换成固定一次报告的正交性。只求在给定真场后，关于高斯噪声的**某个有限次数**内发现与共同标签不正交的向量，不需对所有报告函数作方差估计。

## 单一精度与噪声次数

令 $S=(s_i/\sqrt{X_R})_{i\in D}$，$W$ 为独立标准高斯表，$\mathcal V_t=L^2(Z,\sqrt t S+W)$ 是共同真场及噪声空间的闭子空间。以 $\Pi_t$ 为投影，$\mathcal V_0$ 仍含噪声。以 $N$ 表仅对 $W$ 的 Hermite 总次数算子，$P_j$ 为第 $j$ 次正交投影。允许任意真场系数。对 $t\ge1$，
$$
       \mathcal V_t=\overline{t^{-N/2}\mathcal V_1},\qquad
       t^{N/2}\big(\mathcal V_1^\perp
                           \cap\operatorname{Dom}(t^{N/2})\big)
                      \subset \mathcal V_t^\perp.                  \tag{1}
$$
事实上在[高斯桥 (3)](bridge.md#早端到晚端的桥)中，任意有界 $Z$ 函数可放在每个 Hermite 多项式之前。每个次数的报告多项式在桥下只是乘非零标量，故有第一式。第二式由自伴性及 $t^{N/2}t^{-N/2}=I$ 得到。原格有限图中若把 $Z$ 读成整组真角，用第一式的非负张成向量时，只须在[式 (1)](bridge.md#同一个-hilbert-空间)允许 $p$ 按任意支在 $Z$ 的整数向量平移，这就是再乘一个真角特征标。无限图上 (1) 不需荷坐标，直接用高斯次数和 $Z$ 条件下的稠密性即可。

设 $0\le f_n(G,Z),g_n(F,Z)\le1$ 满足
$\lim_{\mathscr U} E|f_n-g_n|^2=0$。记 $v_n=f_n-E[f_n\mid Z]$。则对每个固定 $m\ge0$，
$$
  \boxed{\quad
    \lim_{\mathscr U}
       \sup_{\substack{w\perp\mathcal V_1,\ \|w\|_2\le1\\
                            w=\sum_{j=0}^m P_jw}}
                     |E[\bar w\, v_n]|=0 .
  \quad}                                                            \tag{2}
$$
因此若某一非平凡候选标签在固定 $m$ 的这项上确界有正下界，便排除该候选。等价地，在共同标签存在时，对每个固定 $m$，沿超滤可选仅依赖 $Z,S+W$ 的 $h_n$，使
$$
             \sum_{j=0}^m\|P_j(h_n-v_n)\|_2^2\longrightarrow0.      \tag{3}
$$
此处 (3) 只在有限个噪声层逼近，并未给 $\|h_n\|_2$ 上界。

为证 (2)，由 (1)，任一所列 $w$ 满足
$$
        |E[\bar w\,v_n]|^2
             =|\langle t^{N/2}w,(1-\Pi_t)v_n\rangle|^2
             \le t^m E\operatorname{Var}(f_n\mid Z,\sqrt t S+W).
$$
用 $t=3L$，可按独立高斯降级取得[两道壳上的全部设计](../screening/gradient.md#两道分隔)中每一套单表。它们的精度皆不超过 $3L/X_R$，故按该文 (2) 的第一项，右侧超滤上极限至多 $C_K (3L)^m L^{-K}$。取 $K>m$ 后送 $L\to\infty$ 即得 (2)。这里无需分别选择各道间隔和参数来构造 $w$。在 $\sum_{j=0}^m P_j$ 的像内，$\mathcal V_1$ 的正交投影像的闭包与 (2) 的测试空间互为正交补，故 (3) 等价。

## 只在真壳上取多次散度

给出 $Z$ 后，用 $\mu$ 表 $D\setminus Z$ 中剩余角的真实条件律。固定原格时其密度对乘积 Haar 严格正且光滑。从有限邻域条件核积分可得，未读外角可按给 $Z$ 后的条件律混合。以下令 $I$ 为 $D\setminus Z$ 的无重复点子集，$1\le |I|\le m$。取实函数 $V_I$，可读 $Z$ 及壳角，关于壳角光滑。令 $\partial_I$ 为各点角各微分一次，定义
$$
       A=\sum_I(-1)^{|I|}\mu^{-1}\partial_I(\mu V_I),
               \qquad U_i=(-\sin\theta_i,\cos\theta_i).
$$
用 $\mu$ 同时表密度，假定各项按实际真律二阶可积。有
$$
 \boxed{\quad
      |E[A f_n]|^2\le
        \left(E A^2+\sum_I X_R^{-|I|} E|V_I|^2\right)
        \left(\sup_{w\ {\rm 如}\ (2)}|E[\bar w\,v_n]|\right)^2 .
 \quad}                                                             \tag{4}
$$
事实上取
$$
         w=A-\sum_I X_R^{-|I|/2} V_I
                            \prod_{i\in I} (U_i\cdot W_i) .
$$
给定真场，不同 $I$ 的乘积互相正交，各自平方均值为一，且 $E[A\mid Z]=0$。故 $E[w v_n]=E[A f_n]$，二阶代价恰为 (4) 首括号。给定 $Z$ 后对测试 $H(Z,S+W)$ 作角分部积分，$\partial_I$ 的每个微分只给出 $X_R^{-1/2}U_i\cdot\nabla_{W_i}$。因下标互异，未再对 $U_i$ 求导。对独立高斯逐点分部积分，得到 $E[wH]=0$。先对有界 $Z$ 系数乘多项式验证，再按稠密性得到 $w\perp\mathcal V_1$。式 (2) 即可用。

这里 $A$ 必须按真壳边缘作散度。在整图中只对壳点做未取边缘的散度，与只读 $G,Z$ 的 $f_n$ 配对恒为零。取边缘后，配对测试的是 $E[f_n\mid Z,s_D]$，这个函数一般仍依赖壳角。由 (4) 可将剩余目标限制为找到某个固定阶、平方费用有界且与标签有非零配对的张量。固定 $m$ 时也允许在配对中使用 $g_n$，两者之差由 Cauchy 消去。尚未给出这种张量。
