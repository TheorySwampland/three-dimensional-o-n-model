# 同一条普通球面链的两种染色

**研究推导，待复核。** 沿用[普通链的绝对时间 (4)](active.md#普通链的绝对时间)的记号。固定任意整数 $N=d+e$，$d,e\ge1$，把坐标分成 $A,B$ 两块。在当前平方半径 $q>0$，以 $r_i$ 表 $A$ 块的平方半径，$q_i-r_i$ 为 $B$ 块的。采用单实坐标的规范
$$
    V_D(a,b;r)=\langle X_a X_b\rangle_{D,r},\qquad
    H_D(r)=Z_D(r)\prod_i r_i^{D/2-1},
$$
其中 $X$ 已乘半径，$D$ 为分量数，$V_N=F/2$。在 $D=1$ 允许 Ising。每条普通链的测度仍以 $2V_D$ 为质量，对应于两端都用 $\sqrt2 X$ 并指定配对。$d=e$ 时也把两块分开标记。

## 一份公共的底层测度

写 $\rho_q$ 为 $r$ 的边缘概率，则
$$
  d\rho_q(r)=\frac{H_d(r)H_e(q-r)}{\mathcal C H_N(q)}
                  \,\mathbf1_{\{0<r<q\}}\prod_i dr_i,\qquad
    \mathcal C=\mathrm B(d/2,e/2)^{|\mathcal V|}.                   \tag{1}
$$
由球面投影的 Beta 先验及给定半径后的条件独立即得。特别对 $k$ 条编号的指定链，任意选子集 $S$ 归入 $A$，其余归入 $B$。两种方式得到相同的**未按链质量归一**的联合测度。

* 先按 $\rho_q$ 取原振幅 $r_0$，再在 $d$ 维图 $r_0$ 读 $S$ 中的链，在 $e$ 维图 $q-r_0$ 读其余链，两块条件独立。保留全部绝对时间。
* 先按 $N$ 维图读同一组链，写 $T_a$ 为第 $a$ 条链的实际时间向量，$T=\sum_a T_a$，再独立于更多路径资料按 $\rho_{q-T}$ 取 $r$。令
  $$
                       r_0^S=r+\sum_{a\in S}T_a .                 \tag{2}
  $$

确实把 (1) 与两份 (4) 相乘，原来的两个方向配分抵消，剩下 $\mathcal C^{-1}H_d(r)H_e(q-T-r)/H_N(q)$ 及全部共同的步权、时间微元。按 (2) 平移振幅恰无 Jacobian 因子。这个运算也适用于 $d=1$ 时接近零处的可积奇性。特别是所有 $S$ 可在第二种方式中共用**同一组**步列、绝对时间和 $r$。这里保留指定配对，若先把所有未指定的同色配对混在一起就需另计重数。

例如所有端点取同一权 $f$，定义
$$
        D_j^D(r)=\frac{\langle(\sqrt2 X_f)^{2j}\rangle_{D,r}}{(2j-1)!!},
             \qquad D_0^D=1 .
$$
由同窗配对等权，任意可积 $\Phi$ 满足
$$
       \int\Phi(r_0^S)\,d\Pi_k^q\,d\rho_{q-T}
           =\int\Phi(r_0)D^d_{|S|}(r_0)
                     D^e_{k-|S|}(q-r_0)\,d\rho_q(r_0).              \tag{3}
$$
标记位置可重合，给链另乘任意实际时间测试则在首种方式保留各块相应的带权链测度。

## 有终点后验的前缀

取一条从 $w$ 到非负窗 $f$ 的桥，按 $F_{wf}>0$ 把它归一为概率 $\mathbb P$。在任一不预读终点的到达步停止，活动点 $u$，此前已用时间 $L$，$q'=q-L$。分别把此链归入 $A$ 或 $B$，按 (2) 记 $r_0^A=r+T,\ r_0^B=r$。它们是两个不同的原振幅。未停止时先只在实际停止的事件上作下式。在已知前缀 $\mathcal H$ 下，有
$$
  \begin{aligned}
    \mathbb P(r_0^A-L\in da\mid\mathcal H)
        &=\frac{V_d(u,f;a)}{V_N(u,f;q')}\,d\rho_{q'}(a),\\
    \mathbb P(r_0^B\in da\mid\mathcal H)
        &=\frac{V_e(u,f;q'-a)}{V_N(u,f;q')}\,d\rho_{q'}(a).
  \end{aligned}                                                     \tag{4}
$$
证明只须把 (1)、(2) 用到未插终点的前缀后，再在两块各自积分一条后链。公共前缀权乘当前 $F_{uf}$ 是真实桥的前缀质量，给出 (4) 的分母。因 $u$ 可以只在某些未读终点下到达，在停时不能把 (4) 的两个倾斜因子都省去。整条桥已读完时，$L=T$，不再保留 $u$，两种剩余振幅均按 $\rho_{q-T}$ 读。也可用独立辅助随机数、筛选和一组初始端权，均按已知资料条件化。

## 上下界与最大误差

从此取 $1\le d,e\le2$，即分块 $1+1,2+1,2+2$ 或其交换。$\rho_{q'}$ 满足 FKG，且 $V_d(u,f;a)$ 递增、$V_e(u,f;q'-a)$ 递减，理由见[两块方向比较](../../os/vector/cluster.md#振幅单调差与正链权)。给任意非负逐坐标递增的 $P(a)$，记 $P_N(q')=\int P(a)d\rho_{q'}(a)$。由 (4) 及 (2)，
$$
  \boxed{\quad
    \mathbb E[P(r_0^B)\mid\mathcal H]\le P_N(q')\le
    \mathbb E[P(r_0^A-L)\mid\mathcal H]
                              \le\mathbb E[P(r_0^A)\mid\mathcal H].
       \quad}                                                       \tag{5}
$$
对 $P(a)=V_d(k,l;a)$ 即得球面普通二点 $V_N(k,l;q')$。若 $d=2$，可取带全部物理半径因子的任意平面荷表的条件期望，反号同点不约去。因圆周 Ginibre 这些函数随 $a$ 递增，其 $P_N$ 正是对应的球面荷表，包括 $U_x(k,l)$ 和 $K_{xy}$。只要先固定位置，(5) 对全部位置可同时使用，故也可求和或在给定前缀后挑选位置。

为给定量形式，记 $\mu=\rho_q$，$P_*=P_N(q)$。写
$$
   R_A=\frac{V_d(w,f;r_0)}{V_N(w,f;q)},\qquad
   R_B=\frac{V_e(w,f;q-r_0)}{V_N(w,f;q)}
$$
为原振幅的两种倾斜。则
$$
 \begin{aligned}
 \sup_\tau\mathbb E_{\mathbb P}
       [\,|P_N(q-L_\tau)-P_*|\,\mathbf1_{\{\tau\ \mathrm{发生}\}}\,]
  &\le \mathbb E_\mu[R_A(P-P_*)_++R_B(P_*-P)_+],\\
 \left\|\sup_\tau |P_N(q-L_\tau)-P_*|\right\|_{p,\mathbb P}
  &\le \frac{p}{p-1}
      \left(\|(P-P_*)_+\|_{p,R_A\mu}
                      +\|(P_*-P)_+\|_{p,R_B\mu}\right)\quad (p>1).
 \end{aligned}                                                       \tag{6}
$$
第二行可把所有到达步及读完时一起纳入。确实两端的偏差正部分别由两份后验的非负鞅上控，再用 Doob；有限图桥步数几乎处处有限，先截断步数再放开即可。第一行也直接由 (5) 及期望的塔式法则得到。

另一个形式保留全部位置，但只量两种后验之差。对任意一族递增探针 $P_j$ 及 $c_j\ge0$，若 $\sum c_jP_j=P$，则
$$
  \sum_j c_j\,\mathbb E_{\mathbb P}\left|
    (P_j)_N(q')-\mathbb E[P_j(r_0^B)\mid\mathcal H]\right|
                     \le\mathbb E_\mu[(R_A-R_B)P].                  \tag{7}
$$
这里只在发生的事件上积分。逐点差非负，求和后由 (5) 用两端之差上控。去掉未发生的限制可在共同底层直接用 $P(r_0^A)-P(r_0^B)\ge0$。同理可改为与上端的距离。在 (7) 里用同一 $P$ 的小误差便能同时控制全部非负分项。它尚未把下端后验替换成无条件常数。特别地，单个点的原投影长度即使在零场也有非平凡涨落。
