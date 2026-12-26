# 有相位的两偶极协方差与两条差向开迹的访问

**研究推导，待复核。** 取有限连通无自环铁磁零场 XY 图，允许任意确定的实边相位 $A$。对[两条轮廓的相位试验](../solid/contour.md#足够的上界)，把所需的有符号四腿界化成一项正的配分比。相位为零时，正权的总质量恰为两个跨组点积的乘积。用两个辅助顶点将两条差向开迹放进同一个根闭迹，得到经过任意点的概率上界。以下没有控制沿迹的指数改权。

## 正权

在每条边固定参考方向，记 $\nabla_e\theta=\theta_i-\theta_j$。权为 $\exp\sum_e J_e\cos(\nabla_e\theta+A_e)$，$Z_A(J)$ 为配分，$c_A(p)$ 为 $e^{\mathrm i p\cdot\theta}$ 的归一矩，$G(i,j)=c_0(i-j)$。用点名兼记一枚正单位荷。取四个不同的点 $x,y,u,v$，置
$$
 P=x-y,\quad Q=u-v,\quad S=P+Q,\quad T=u+v-x-y,
 \qquad L_A(J)=\log\frac{Z_A(J)}{Z_0(J)} .
$$
以下 $\chi$ 是相位为零时的概率。

* 独立取两份[有向 Taylor 流](euler.md#两套方向)，散度为 $u-y$ 和 $x-v$。合并后把第二份反向，得到散度为 $T$ 的差方向。用有标签的外腿补足入出，在各点独立均匀配对入出。取从 $u,v$ 分别到 $x,y$ 之一的两条开迹，允许交叠。用 $\mathcal R$ 记它们访问的全部顶点。
* 点 $z$ 的配对总数为 $d_z$，两条开迹所用的配对数为 $k_z$，端点上的外腿配对计入。给定这些记录，在各点独立取 $t_z\sim{\rm Beta}(d_z-k_z+1,k_z)$，$k_z=0$ 时取一。置 $\ell_z=1-t_z$，$J^t_{ij}=\sqrt{t_i t_j}J_{ij}$。

则
$$
 \boxed{\quad
 |c_A(P+Q)-c_A(P)c_A(Q)|
 \le G(u,y)G(x,v)\,
    \mathbb E_\chi\exp\{2[L_A(J^t)-L_A(J)]\}.
 \quad}                                                            \tag{1}
$$
这只把两份物理流的**差方向**配对，不能将所得的两条开迹当作两份物理流原本的普通开迹。

另写 $U=\{u,v\}$，$W=\{x,y\}$，令
$$
 a_z=\sum_{i\in U}G(i,z),\qquad b_z=\sum_{i\in W}G(i,z),\qquad
 m=\max_{i\in U,k\in W}G(i,k).
$$
有绝对常数 $C$ 使
$$
 \boxed{\quad
  G(u,y)G(x,v)\,\Pr_\chi(z\in\mathcal R)
      \le C m(a_z+m b_z)(b_z+m a_z) .
 \quad}                                                            \tag{2}
$$

## 同时展开两个角

在两份有相同相位的角中取 $\theta=\alpha+\delta,\ \theta'=\alpha-\delta$，使用 Haar 乘积。取两个目标的 $\alpha$ 荷都为 $S$，$\delta$ 荷分别为 $S,P-Q$，对应 (1) 左边取差的两项。指数为
$$
               2\sum_e J_e\cos(\nabla_e\alpha+A_e)\cos\nabla_e\delta .
$$
展开 $\delta$ 的有向 Taylor 流，按使其散度等于所列目标的符号选择箭头，即 $i\to j$ 的指数因子是 $e^{-\mathrm i(\delta_i-\delta_j)}$。逐点均匀配对入出。给定 $\alpha$ 时方向以外的权可有符号，但绝对收敛。两项中 $x$ 连 $y$ 的部分一一抵消，只须反转另一条开迹。保留其余无向配对，反向不改顶点的半度或配对分母。

在余下两项中分别反转从 $x$ 出发的开迹。第一项的 $x\to v,u\to y$ 变为 $v\to x,u\to y$，第二项的 $x\to u,v\to y$ 变为 $u\to x,v\to y$。两类恰好分割散度 $T$ 的全部配对。因此差式在同一目标 $(S,T)$ 下按哪一条开迹到达 $x$ 取正负号。

具体地，把两条有序开迹固定，每一次走步所遇的 $\cos(\nabla_e\alpha+A_e)$ 选择一项 $e^{\mathrm i\eta_s(\nabla_e\alpha+A_e)}/2$，其中 $\eta_s=\pm1$ 按底边参考方向计。置
$$
  q=\left(S+\sum_s\eta_s\nabla_{e(s)}\right)/2,\qquad
  d\lambda_k(t)=\frac{(1-t)^{k-1}}{(k-1)!}\,dt\quad(k>0),\qquad
  \lambda_0=\delta_1 .
$$
此处 $\nabla_e=i-j$，$s$ 逐步遍及两条开迹，$q$ 由奇偶性必为整数。两条开迹取出后 $\delta$ 净荷为零。删迹用
$$
       \frac{1}{d!}=\frac{1}{(d-k)!}\int t^{d-k}\,d\lambda_k(t)
$$
处理每点配对分母，边上选择指定编号恰好使剩余部分仍取原 Taylor 阶乘。故每项在正负号之外为
$$
   \prod_s\left(\frac{J_{e(s)}}2 e^{\mathrm i\eta_s A_{e(s)}}\right)
        \prod_z d\lambda_{k_z}(t_z)\,
      \frac{Z_A(J^t)^2\,c_{A,J^t}(q)^2}{Z_A(J)^2}.                 \tag{3}
$$
在余图上回到原来的两角，都是荷 $q$，这说明最后是平方。若将 $A$ 置零，(3) 全部非负，和为 $G(u,y)G(x,v)$。此时把 $\alpha$ 方向也展开，和、差方向的物理散度正是 $(S+T)/2=u-y$、$(S-T)/2=x-v$，$t$ 的条件律由删迹积分直接给出，故归一后恰是 $\chi$ 的记录。

最后用 $|c_{A,J^t}(q)|\le c_{0,J^t}(q)$。例如按[共同记录的相位比较 (4)](../erosion/phase.md#两列定向和共同记录)，真空净流在 $A$ 的特征函数至少为 $q$ 流的实部。先在 $A$ 中加梯度使 $q$ 流的特征函数实非负，真空值不变，即得所需比较。对 (3) 逐项取绝对值便证 (1)。

## 把四个端点接成一个根闭迹

在原图外添 $j,w$，$j$ 接 $u,v$，$w$ 接 $x,y$，四条新边都用同一固定强度 $\kappa=1/10$。用上标 $+$ 表这张扩图上的量。取[零场双流根闭迹](../../../ising-to-o-n/work/xy-threshold/closed.md#闭迹测度) $\mu_j^+$，耗时记作 $\ell^+$。对原图耗时的任意非负函数 $B$，
$$
    G(u,y)G(x,v)\,\mathbb E_\chi B(\ell)
            \le C\int\ell_w^+ B(\ell^+|_{\rm 原图})\,d\mu_j^+ .     \tag{4}
$$
事实上只留从 $j$ 先走到 $u$，接着沿第一条开迹到达 $x,y$ 之一，经 $w$ 到另一点，再逆走第二条开迹到 $v$，最后返回 $j$ 的根闭迹。两条开迹指分别从 $u,v$ 出发者。从四条新边各走一次的有序闭迹可恢复两条开迹。根闭迹上的辅助方向独立于行走方向，指定四步选择 $u\to j\to v$ 和 $x\to w\to y$，使新增净荷恰好为 $S$。于是其余每个辅助方向选择都与 (3) 的 $q$ 相符。原顶点配对段数逐点相同。余图配分平方的非负展开只留四条新边都不再出现的项。此时 $j$ 上 $\lambda_2$ 的积分为 $1/2$，$w$ 上 $t_w^+$ 按 $\lambda_1$ 积分并乘 $\ell_w^+$ 也给 $1/2$。新增步权为 $(\kappa/2)^4$，配分归一增加的代价至多 $e^{8\kappa}$。这证明 (4)。

由[最后配对 (1)](../../../ising-to-o-n/work/xy-threshold/erasure/pairing.md#命中与该点耗时)和[零场二访三角界 (5)](../../../ising-to-o-n/work/xy-threshold/erasure/triangle.md#两个横向插入)，
$$
 \int\ell_w^+\mathbf1_{\{\ell_z^+>0\}}\,d\mu_j^+
          \le 2\int\ell_w^+\ell_z^+\,d\mu_j^+
          \le 2 G^+(j,w)G^+(j,z)G^+(w,z).
$$
这里先在 (4) 放宽回完整闭迹律，之后才用最后配对。再由
$$
 G^+(j,w)\le C m,\qquad G^+(j,z)\le C(a_z+m b_z),\qquad
 G^+(w,z)\le C(b_z+m a_z)
$$
即得 (2)。为看这三式，在非增广图上连同两孤点，把四条增广边的指数展开；分母至少为未增广配分。若展开 $n$ 步，普通[多腿配对](../solid/vacancy.md#单条路径的剩余权)给至多 $(n+1)!$ 个点积乘积。由外端点沿配对和所添的 $n$ 条有标签边追踪，必接到另一外端点，内部普通点积若跨 $U,W$，至少付一个 $m$。末步到 $z$ 必付 $a_z$ 或 $b_z$。其余因子用一即可。总系数由 $\sum_{n\ge0}(4\kappa)^n(n+1)$ 控制。

## 在真实盒上的应用

取[整图相位试验 (1)](../solid/contour.md#经过同一键的两个次序)的自由盒，$u,v$ 为与 $x,y$ 均相距至少 $R/2$ 的一条真键。选取尺度时直接要求 $g(\lfloor R/4\rfloor)\le C g(4R)$，由轴值的固定幂下界及相邻对数降幅求和，仍可取正下密度的二进尺度。此时由全格位置比较有 $m\lesssim g(R)$。对任意非负确定权 $d_z$，由 (2) 给出
$$
 G(u,y)G(x,v)\,
      \mathbb E_\chi\sum_{z\in\mathcal R} d_z
      \ \le\ C g(R)^2\sum_z(a_z+b_z)d_z .                          \tag{5}
$$
因为两组相距至少 $R/2$，每个 $z$ 至少有 $a_z,b_z$ 之一为 $O(g(R))$。特别 $d$ 取一条[轮廓线](../solid/contact.md#切面、次序和判据)固定宽邻域的指标时，右端的和一致有界。事实上沿第三坐标有每层有界多个格点，[全格严格幂](../xy/endpoint.md#结论)给出可和的 $(1+|z_3-i_3|)^{-p}$。

在 $e=uv$ 上改相位时，$c_A(P)$ 的相位导数为 $-J_e$ 乘 $e^{\mathrm iP\cdot\theta}$ 与 $\sin(\nabla_e\theta+A_e)$ 的双线性协方差，故可直接用 (1) 及其 $u,v$ 对调版，不必改动 $Q$ 的荷数。现有 (5) 是未改权的一阶估计。若要控制 (1)，还需处理随余图变化的 $L_A$ 及指数矩；一般图上的[手性障碍](../secondaxis/chiral.md)不允许删去这些条件。
