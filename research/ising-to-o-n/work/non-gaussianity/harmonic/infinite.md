# 普通桥到无穷远的转移律

**研究推导，待复核。** 取[一枚远格点](infinity.md#结论)的三维零场最近邻单位球面、固定有限 $N\ge3$、端点选态和 W。先送周期体积得到 $\pi$，再将真实终点 $x$ 送去无穷远。以下用[普通链的绝对时间](../traceaxis/active.md#普通链的绝对时间)，$z=s^1+\mathrm i s^2$，$G(i,j)=\pi z_i\bar z_j$，$G(x)=G(0,x)$，$\kappa=N/2$。首达均停在到达步，尚未读入点的本次停留。

## 有限改动后的换端

取任一有限 $D$，$q_i\in[0,1]$ 在 $D$ 外等于一，$p_i=\sqrt{q_i}$。写
$$
  W_q=\exp\left\{\beta_*\sum_{\langle i,j\rangle}
                              (p_i p_j-1)s_i\cdot s_j\right\},
  \quad Z(q)=\pi W_q,\quad
  H(q)=Z(q)\prod_i q_i^{\kappa-1},\quad
  F_q(i,x)=p_i p_x\pi[W_q z_i\bar z_x]/Z(q) .
$$
定义 $h_i(q)=p_i\mathcal L_1(s_i^1 W_q)/Z(q)$。则
$$
  \boxed{\qquad
    \frac{F_q(i,x)}{G(x)}\longrightarrow h_i(q)
       \quad(|x|\to\infty),\qquad
        c_D p_i\prod_{\langle k,l\rangle:\ \{k,l\}\cap D\ne\varnothing}p_k p_l
            \le Z(q)h_i(q)\le p_i .
        \qquad}                                                     \tag{1}
$$
收敛对所列所有 $q$ 和任一固定有限集内的 $i$ 一致。首项由[局部有号测度 (1)](infinity.md#结论)直接得到，因修改的所有边只看固定有限集，$Z(q)$ 有统一正底。$h_i(\mathbf1)=1$，$h$ 在平移下协变。

下面记录比较边强时所用的有限图事实。任意有限零场图上，未归一的同轴两点分子随各铁磁边增加不减，由坐标展开即可。在指定一批 $m$ 条边上将边强 $J_e$ 改成 $u_e J_e$，$0\le u_e\le1$，原强度有界。新分子至少为原分子乘 $c^m\prod u_e$。若均改成 $e^v J_e$，$v>0$，新分子至多为原分子乘 $C_v^m$。事实上先给各点坐标绝对值，逐色求符号。只有一色有两端标记，其余各色为空源，直接比较原指数即只付逐边常数。对有标记的一色，去掉端点绝对值后是 $\prod\cosh k_e$ 乘具有相应奇点集的边集权和，开边权为 $\tanh k_e$，$k_e$ 为实际符号耦合。由 $\tanh(u_e k)\ge u_e\tanh k$ 与 $\tanh(e^v k)\le e^v\tanh k$ 得到两向比较。再用 $G(i,x)/G(x)\to1$ 即得 (1) 的余项。

## 逐个真实步的极限

在所有改动位置都有 $q_i>0$ 时，置 $\mathcal H_i(q)=H(q)h_i(q)$。则
$$
    \boxed{\qquad
       \Pr\{i\to j,\ T\in du\mid i,q\}
          =\frac{\beta_*}{2}
             \frac{\mathcal H_j(q-u\mathbf1_i)}{\mathcal H_i(q)}
               \mathbf1_{\{0<u<q_i\}}\,du\qquad(j\sim i).
           \qquad}                                                 \tag{2}
$$
这里 $\mathbf1_i$ 是第 $i$ 个单位点表，读完本步的平方半径换成 $q-u\mathbf1_i$。从任意固定起点 $a$、原图 $\mathbf1$ 开始，(2) 确定唯一无限步列。到 $x$ 的归一普通桥在每个固定步数上，以全变差收敛到这条步列，包括停留时间。允许起图有任意一份固定的正平方半径修改。

确实在真实终点 $x\ne i$ 的有限图上，由[前缀密度 (4)](../traceaxis/active.md#普通链的绝对时间)，(2) 中的 $\mathcal H_j$ 改成 $H F_q(j,x)$ 即为转移。先送体积，因只改有限多个点而配分比有界，$q_i^{\kappa-1}$ 的幂非负。随后分子分母同除以 $G(x)$，(1) 使单步的归一直接传递，所以 (2) 为概率。多步时沿任一步列相乘，中间比值消掉。固定步数下只出现有限大盒，故按 (1) 可对整份时间密度用支配收敛。终点可以任取远处非负有限窗，因归一后为上述逐点桥的混合。

## 非爆炸与局部访问

记 $I_k$ 为第 $k$ 次到达位置，$I_0=a$，$T_k$ 为此次停留。原图起步有
$$
   \Pr\left(\sum_{k<n} T_k\le t\right)\le
                          \frac{(3\beta_* t)^n}{n!}.                \tag{3}
$$
因为 $0\le\mathcal H_i(q)\le1$，逐条路线的联合密度至多 $(\beta_*/2)^n$，路线至多 $6^n$ 条。特别总时间无穷。

对 $N_j=\#\{k:I_k=j\}$，任意 $v>0$ 有
$$
      \boxed{\qquad
          \mathbb E_{a,\infty}(e^{v N_j}-1)
                              \le C_v G(a,j) .
        \qquad}                                                     \tag{4}
$$
故路径离开每个固定有限集。到 $x$ 的有限桥，把右端换成 $C_v G(a,j)G(j,x)/G(a,x)$ 同样成立，$N_j$ 计入末次访问。

先证在任一当前正半径图上，未来 $N_j$ 的指数矩有常数上界。将邻接 $j$ 的所有边强乘 $e^v$。整条有限桥密度乘起图的配分后，按每步显式边权至少增大 $e^{v(N_j-1)}$ 倍；末图配分不减。修改后的未归一两点分子按第一节的升高比较至多为原来的 $C_v$ 倍，常数对所有当前表一致。故有限桥有上述常数上界。固定前缀过极限，再对访问数用单调收敛，也给无限步列上的同一上界。

只须估计命中概率。有限桥初次到达 $j$ 时，$q_j=1$。无论其它半径和终点如何，本次停留至少 $1/2$ 的条件概率有统一正底。事实上对于每个下步邻点 $l$，其未归一时间密度正比于
$$
                    H(q-u\mathbf1_j) F_{q-u\mathbf1_j}(l,x).
$$
它不超过 $u=0$ 的值；$1/2\le u\le3/4$ 时由第一节的降强比较保持该值的固定正比例。若 $j=x$，另有就地终止的密度，正比于 $H(q-u\mathbf1_j)$，比较完全相同。故总命中概率至多为总期望占时的固定倍，而[一访公式和半正定性](../traceaxis/active.md#一访的矩阵)给
$$
     \mathbb E_{a,x}\sum_{k:I_k=j}T_k
          =\frac{\pi[z_a z_x\bar z_j^2]}{2G(a,x)}
                          \le \frac{G(a,j)G(j,x)}{G(a,x)} .
$$
在命中时使用刚证的指数矩即得有限桥版本。先对固定步数取极限，再放开步数，利用 $G(j,x)/G(a,x)\to1$ 即得 (4)。这里用到的是命中的上界，没有将全桥的占时等式直接传到无限步列。

## 任一固定区域的首出

令 $D$ 为有限区域，$a\in D$，$\sigma=\min\{k:I_k\notin D\}$。到 $x$ 的有限桥及 (2) 均满足对任意固定 $v>0$，
$$
           \mathbb E e^{v\sigma}\le C_{v|D|}\qquad(x\notin D).
$$
用 $\sigma\le\sum_{j\in D}N_j$ 和 Hölder 即可，此处用不带 $G$ 的统一指数矩。因此把第 $\sigma$ 步停在到达时，整份前缀仍按全变差收敛。设 $d\mu_D$ 为不带终点权的实际首出密度，$q_\sigma$ 为尚未读入点停留的当前半径平方表。相对于 $d\mu_D$，上述极限的密度正是
$$
                             h_{I_\sigma}(q_\sigma).
$$
这是将 (2) 相乘的结果。在已指定有限 $D$ 时可以保留一切有界筛选。这里尚未给 $D$ 随终点增长时的统一误差。
