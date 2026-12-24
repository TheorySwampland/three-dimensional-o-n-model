# 单点无色圈时间的精确相关算子

**研究推导，待复核。** 任意有限零场铁磁单位球面图，固定整数 $N\ge2$。令 $\theta=N/2$，$z=s^1+\mathrm i s^2$，写 $(a)_{\uparrow r}=a(a+1)\cdots(a+r-1)$，$(a)_{\downarrow r}=a(a-1)\cdots(a-r+1)$。在[无色真空圈](../insert/sample.md#真空圈的大小)中保留零步圈，$T_i^\gamma$ 是圈 $\gamma$ 在点 $i$ 的实际时间，$\sum_\gamma T_i^\gamma=1$。记

$$
   p_i=(T_i^\gamma)_\gamma^\downarrow,\qquad
   P_i=\sum_\gamma(T_i^\gamma)^2,\qquad
   H_l(i,j)=\frac{(\theta)_{\uparrow l}}{l!}
                         \langle z_i^l\bar z_j^l\rangle .
$$

向下箭头只把正数按降序排列，在每点各自忘掉圈编号。$H_l(i,i)=1$，$H_1(i,j)=\langle s_i\cdot s_j\rangle$。

## 结论

每点 $p_i$ 有同一律 $\nu_\theta$，即形状参数 $\theta$ 的 Poisson–Dirichlet 律 $\mathrm{PD}(0,\theta)$。对这份律上任意二阶可积的实函数 $F,G$，

$$
 \boxed{\quad
    |\operatorname{Cov}(F(p_i),G(p_j))|
       \le H_4(i,j)\sqrt{\operatorname{Var}_{\nu_\theta}F\,
                                  \operatorname{Var}_{\nu_\theta}G},
       \qquad H_4(i,j)\le H_2(i,j)^2\le H_1(i,j)^4 .
       \quad}                                                       \tag{1}
$$

第一项是最优常数。取 $F(p)=G(p)=\sum_b p_b^2$ 有

$$
 \boxed{\quad
      \mathbb E P_i=\frac1{\theta+1},\qquad
      \operatorname{Cov}(P_i,P_j)
      =\frac{2\theta}{(\theta+1)^2(\theta+2)(\theta+3)} H_4(i,j)
      =\frac{\theta^2}{12(\theta+1)}
                              \langle z_i^4\bar z_j^4\rangle .
       \quad}                                                       \tag{2}
$$

更精确地，把 $\nu_\theta$ 上由 $\sum_b p_b^l$、$l\ge2$ 生成的总次数至多 $r$ 的多项式空间记作 $V_r$，每个生成元按 $l$ 次计。$V_0=V_1$ 是常数。在 $V_r\ominus V_{r-1}$ 上从 $i$ 到 $j$ 的条件期望算子恰为 $H_{2r}(i,j)$ 倍恒等。这些正交空间和常数张成整个 $L^2(\nu_\theta)$。

三维最近邻模型取[周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$，对每个固定 $N\ge3$，沿偶周期盒先取热力学极限。对任意有限支撑的一族单点实函数有

$$
       \operatorname{Var}\!\left(\sum_i F_i(p_i)\right)
                        \le C_N\sum_i \operatorname{Var}_{\nu_\theta}F_i .
                                                                    \tag{3}
$$

确实 $H_1(i,j)\le C_N/(1+|i-j|)$，四次幂可和，应用 (1) 和两数乘积的算术平均上界。单点律固定保证可取整族 $p_i$ 的联合聚点，有限支撑的二阶式可先用有界连续函数逼近再传到聚点。(3) 对所有这些聚点成立，无需 W。特别在 $R^3b_R=R^{2+o(1)}$ 的列，支撑在 $O(R)$ 盒内、方差一致有界的单点和，按 $R^3b_R$ 定标后中心部分趋零。下文不把这种单点界用于保留了不同格点之间圈编号对应的读数。

## 一个抽样分拆

取强度 $\theta e^{-t}\,dt/t$ 的 Poisson 点，按总和归一并降序排列，定义 $\nu_\theta$。总和有形状 $\theta$、率一的 Gamma 律，和归一表独立。后者也可按[零步圈的逐片抽取](../insert/sample.md#真空圈的大小)直接看出。

按 $p\sim\nu_\theta$ 的各块质量独立抽 $k$ 个编号，忘掉名称，只保留相同编号划出的集合分拆 $\pi$。有

$$
 \mathbb P_\theta(\pi)=
       \frac{\theta^{|\pi|}\prod_{B\in\pi}(|B|-1)!}
            {(\theta)_{\uparrow k}} .                              \tag{4}
$$

给定 $\pi$，各个已抽到的块和其余总量服从参数 $((|B|)_{B\in\pi},\theta)$ 的 Dirichlet 律，剩余部分内部独立地再用 $\nu_\theta$ 分割。确实对 $\pi$ 每块选一枚不同的 Poisson 点，概率权乘以各自时间的 $|B|$ 次方，再除总时间 $k$ 次方。抽去指定点后，未指定部分给一份独立 Gamma 总量与 $\nu_\theta$ 归一表。各指定时间的密度除去常数是形状 $|B|$ 的 Gamma 密度。改用总量和比例后，总量上的 $k$ 次幂消去，比例就有上述分布，常数给 (4)。$k=0$ 时按空分拆解释。

## 两个拆点共同给出的分拆

先说明使用的圈表示。在[球面拆点](../../large-charge/universalwire.md#拆点的积分规则)中，各边幂次给有编号副本，每点的 $2d$ 个端头作配对，每种配对给 $1/[2^d(\theta)_{\uparrow d}]$，每个闭圈给 $N$。给定这份无色配对图后，在每点独立取参数 $(1,\ldots,1,\theta)$ 的 Dirichlet 比例，分给 $d$ 次访问及零步总量。零步总量内再按独立 $\nu_\theta$ 分割。每枚非零步圈只需相加它在该点各次所得的比例。这正给指定的无色时间表。可把[实际时间分配](../reconnect/pin.md#真实时间在钉点的分配)应用于所有访问，也可直接在裸圈展开上给每条边副本加编号。每枚闭圈定向有两种选择，绕圈的起始位置由无根权消去，故闭圈因子为 $2\theta=N$，每步给半边强。每点各次访问给 Lebesgue 元，零步总量给形状 $\theta$ 的 Gamma 密度，固定总量为一后的单纯形积分给 $1/(\theta)_{\uparrow d}$，共同指数因子是常数。编号去掉时各边重数阶乘仍在分母。

现取 $i\ne j$，先抽边副本数并配好 $i,j$ 以外的点。已有的线除了不经过两点的闭圈外，分成各自返回 $i$ 或 $j$ 的回线，以及 $2k$ 根从 $i$ 到 $j$ 的交线，交线数为偶数由端头奇偶性得。给定这份资料，以下两步恢复 $p_i,p_j$。

* 先只把交线端头在两端各自配好。两端配对的权正比于 $N$ 的合成圈数次幂。固定 $i$ 端的配对，用它的 $k$ 对标号。相同圈上的对构成分拆 $\pi$。对每个含 $l$ 对的块，$j$ 端共有 $2^{l-1}(l-1)!$ 种把它们恰接成一圈的配对。沿圈从第一对的一个固定端头出发，排其余各对的次序并选进入端头即可。这也包括 $l=1$。乘上闭圈权，去掉共同的 $2^k$ 后恰给 (4)。每个合成圈在两端的访问次数都为块大小 $l$。
* 在任一端，依固定次序把回线一根根插回。原来有 $m$ 对时，新回线自成圈有权 $N$，插到任一旧对有两种分向，各权一。总倍率 $N+2m$ 与旧配对无关，恰与新增的点积分分母消去。逆操作把回线摘掉即可，故这给原条件律，且两端的插入在给定交线配对后相互独立。若只读每个圈的访问次数，在总数 $m$ 时新开一块的概率是 $\theta/(\theta+m)$，接入大小 $l$ 的旧块的概率是 $l/(\theta+m)$。这正是 (4) 给出的顺次追加抽样。最后局部时间的 Dirichlet 比例按同圈合并，仍是给定全部抽样分拆后重取 $p$ 的规则。逐次撤去后来添入的回线，按条件期望的塔式等式，剩下的就是给定最初 $\pi$ 的那份规则。

所以给定拆点外的资料时，只需从 $\nu_\theta$ 抽一次大小 $k$ 的分拆 $\pi$，然后**给定同一 $\pi$ 独立重取两份质量表**，就得到 $p_i,p_j$。特别是条件边缘都为 $\nu_\theta$。单点拆开时全为回线，依同一插入证明也有这个边缘。

## 抽样算子的各次特征值

写 $K_k$ 为先从 $p$ 抽 $k$ 次只读分拆、再按条件律抽 $p'$ 的转移算子。它自伴且非负，因为配对二次型为给定分拆的条件均值的平方平均。对正整数列 $\lambda=(l_1,\ldots,l_d)$，令

$$
          m_\lambda(p)=\sum_{b_1,\ldots,b_d}^{\ne}
                                      \prod_{a=1}^d p_{b_a}^{l_a}.
$$

由按相同编号分组或容斥，$\sum l_a\le r$ 时这些量张成 $V_r$，其中一次幂和等于一。给定分拆 $\pi$，以 $n_B=|B|$ 记块大小，由上面的 Dirichlet 分配及 (4) 得

$$
 \mathbb E[m_\lambda(p')\mid\pi]
   =\frac{1}{(\theta+k)_{\uparrow r}}
     \sum_{A\subseteq\{1,\ldots,d\}}\theta^{d-|A|}
       \prod_{a\notin A}(l_a-1)!
        \sum_{\iota:A\hookrightarrow\pi}
                     \prod_{a\in A}(n_{\iota(a)})_{\uparrow l_a},
                    \qquad r=\sum_a l_a .                          \tag{5}
$$

$A$ 记录选到已见块的位置。对旧计数的每个上升阶乘按下降阶乘展开，最高项系数为一，且无常数项。再给定原表 $p$ 对抽样分拆求平均，互异块的下降阶乘乘积求和给 $(k)_{\downarrow s}m_{\lambda'}(p)$，其中 $s$ 是这些下降阶乘的总次数，$\lambda'$ 为对应次数列。这只需从 $k$ 次抽样挑出 $s$ 个有序互异编号。于是

$$
             K_k m_\lambda-\frac{(k)_{\downarrow r}}
                                      {(\theta+k)_{\uparrow r}}
                           m_\lambda\ \in V_{r-1}.
$$

自伴性给 $V_r\ominus V_{r-1}$ 上所述标量作用。又所有二次以上幂和决定 $[0,1]$ 上概率测度 $\sum_b p_b\delta_{p_b}$ 的全体矩，从而决定降序表。对任意有限批幂和可在单位立方体用多项式逼近，便得稠密性。

## 从交线读出球谐

仍给定拆点外的资料，保留两个单位方向 $s_i,s_j$。回线给一，各交线给 $s_i\cdot s_j$，所以两点的条件积分核正比于 $(s_i\cdot s_j)^{2k}$。对任意零向量 $w=e_1+\mathrm i e_2$，把 $(w\cdot s_j)^{2r}$ 加入该核，在 $s_j$ 处用球面配对。全部 $w$ 腿都须接到不同的交线，其余交线两两互接。除以没有加入时的核积分，给

$$
   (w\cdot s_i)^{2r}
       \frac{(2k)_{\downarrow 2r}(2k-2r-1)!!}
            {(2k-1)!!\ 2^r(\theta+k)_{\uparrow r}}
    =(w\cdot s_i)^{2r}\frac{(k)_{\downarrow r}}{(\theta+k)_{\uparrow r}},
$$

$k<r$ 时为零。再乘 $\bar z_i^{2r}$ 积分，得到

$$
                    H_{2r}(i,j)=
                  \mathbb E\frac{(k)_{\downarrow r}}{(\theta+k)_{\uparrow r}} .
                                                                    \tag{6}
$$

这里平均所用的拆点外资料恰与前节相同，因未加腿时正是两端恢复配对后的总权。由 (6) 和 $K_k$ 的各次特征值即得条件期望算子公式。$i=j$ 时直接用恒等算子。随 $r$ 增大，(6) 的比值逐个 $k$ 不增。非常数首阶是 $r=2$，取 $P=\sum p_b^2$ 即能达到。由 (4)，$\mathbb E P=1/(\theta+1)$，$\mathbb E P^2=(6+\theta)/[(\theta+1)(\theta+2)(\theta+3)]$，得 (2)。最后[钉点同号源 (2)](../reconnect/pin.md#钉点后的同号源)的外窗全取 $\delta_j$，给 $H_{l+m}\le H_lH_m$，完成 (1)。

