# 一端接场的射线与双向无限路径的同一侧

三维最近邻单位球面铁磁，固定整数 $N\ge2$ 和有序点 $\beta$。取[严格零场图](finite.md)及沿 $X$ 的纯态 $\nu$，$m=\nu X_0>0$，$d$ 为单位体积无限路径的访问数期望。记 $\Pi$ 为按原点有向无限访问取根的概率，归一化除以 $2d$。只读路径时，记录相对于根的步子，允许自交、重用同一格边。

## 结论

在正场周期图的原点放一条额外的 $X$ 腿，从它走到与之配对相连的场腿。用原配分作分母，使总质量为磁化。先取体极限再撤场，路径的有限前缀趋向总质量为 $m$ 的无穷射线测度 $Q$。写 $\Pi_+$ 为 $\Pi$ 只读向前一侧的概率。则

$$
       \boxed{\quad Q\ll\Pi_+,\qquad
               2d\,\Pi_+\le 6\beta Q .\quad}                        \tag{1}
$$

特别地，若 $Q_n,I_n$ 分别为 $Q,2d\Pi_+$ 的 $n$ 步投影，$\gamma^\leftarrow$ 表示从终点出发反向并重设原点，$w(\gamma)$ 为[横向标记路权](../../phase-diagram/return.md)，则

$$
 \begin{aligned}
     r_n(\gamma)&=\frac{Q_n(\gamma)}{I_n(\gamma)}
        \longrightarrow r_\infty
             &&\text{于 }\Pi_+\text{ 几乎处处及 }L^1,\qquad
                       \Pi_+ r_\infty=\frac m{2d}=:\alpha,\\
     w(\gamma)&\ge I_n(\gamma)\,r_n(\gamma) r_n(\gamma^\leftarrow)
             &&(n\ge1).                                              \tag{2}
 \end{aligned}
$$

零分母的商置零。这里 $L^1$ 收敛是把两端同时换回普通横向标签的关键，见[端点替换](transfer.md)。只凭前缀权的逐段有界性不能把极限均值确定为 $\alpha$。以下为研究证明，待复核。

## 有限段两端的来源

令 $\zeta=X+\mathrm iY$，$Y$ 为一根横轴。在有场图可以把额外 $X$ 腿换成 $\zeta$，因为它只能接到场腿。多个 $\zeta$ 标签也各自通向不同场腿，两标签互连为零。这个计数用双线性收缩，不作复共轭。

记 $v$ 为路 $\gamma:x=0\to y$ 包括首尾的访问表，$[v]$ 表示每点升到 $N+2v_i$ 维而只让前 $N$ 个坐标相互作用。记 $H_i=h+\beta\sum_{j\sim i}\zeta_j$。在正场周期盒上有
$$
 \begin{aligned}
        Q_n(\gamma)&=w(\gamma)\langle H_y\rangle^{[v]},\\
        I_n(\gamma)&=w(\gamma)\langle H_x H_y\rangle^{[v]} .          \tag{3}
 \end{aligned}
$$
这里暂用有限图记号，$Q_n$ 只计额外标签所走的链至少走满 $n$ 步，$I_n$ 只计有向开链访问之后至少还有 $n$ 步。第一式删掉这 $n$ 步并在 $y$ 再删一条场腿或一步，留下 $h$ 或邻点标签的和，权中删去的配对数恰为 $v$。第二式两端都作同样操作，即[前缀式 (1)–(2)](../../phase-diagram/prefix.md#精确密度)的额外一步写法。同点时两枚标签不可相接，正好排除有限环。

缺少 $n$ 步的额外标签权至多 $h\sum_{|\gamma|<n} w(\gamma)$，对固定 $n$ 撤场后消失。故第一式相容且总质量趋于 $m$。第二式逐段收敛由[开闭标记识别](finite.md)给出。两式的右端都可先做有限改动再撤场，$h$ 变零，升维期望改在 $\nu$ 的局部修改下取。以上对 $N=2$ 也相同，$w$ 的求和给 $\nu(Y_xY_y)$ 用[步数截断](../arm/visit.md#结论)。

需要两条同号不等式，给任意位置 $i,j,k$，包括重合，
$$
 \begin{aligned}
  0\le\langle\zeta_i\zeta_j\rangle^{[v]}
      &\le \langle\zeta_i\rangle^{[v]}\langle\zeta_j\rangle^{[v]},\\
  0\le\langle\zeta_i\zeta_j\zeta_k\rangle^{[v]}
      &\le \langle\zeta_i\zeta_j\rangle^{[v]}\langle\zeta_k\rangle^{[v]} .
 \end{aligned}                                                       \tag{4}
$$
第一条是[荷源的二阶符号](../../center-plane/charge.md#全图的二阶符号)。按[平衡稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)先作一次正荷源导数仍有同样二阶符号，故
$\langle\zeta_i\zeta_j\zeta_k\rangle\langle\zeta_i\rangle\le\langle\zeta_i\zeta_j\rangle\langle\zeta_i\zeta_k\rangle$，再用第一条。可先取严格正场。不同点维数不同时，有限图先补至最大维数，额外的坐标不参加作用、加趋于无穷的正二次代价，按球面对称性得到所需先验。由 (3)–(4)，$I_n\le 6\beta Q_n$ 于撤场后成立，且 $I_n w\le Q_n(\gamma) Q_n(\gamma^\leftarrow)$。反向的 $I_n$ 保持不变。这给出 (1) 第二式和 (2) 第二行。

## 射线周围的其它开链

以下先在正场周期图按额外标签权除以磁化取概率。$B$ 为原点附近边长 $L$ 的格盒。每点登记三个正向出发的格边，记 $J_B$ 为登记的副本中属于**额外标签所在链以外**的开链的个数，除以 $|B|$。有

$$
                 \lim_{L\to\infty}\limsup
                            \mathbb E(J_B-d)^2=0 ,                    \tag{5}
$$
内部上极限按先取体积再撤场。这里只需有限图计数。

设 $M$ 是原图磁化。由[不同路径计数源 (1)–(2)](../../phase-diagram/count.md)在额外 $\zeta_0$ 下的版本，一阶矩和二阶矩中不同链的部分分别是
$$
 \frac{\beta}{M |B|}\sum_{ab}\langle \zeta_0\zeta_a\zeta_b\rangle ,
 \qquad
 \frac{\beta^2}{M |B|^2}\sum_{ab,ij}
          \langle\zeta_0\zeta_a\zeta_b\zeta_i\zeta_j\rangle .
$$
确实所加秩一矩阵不能出现在含 $\zeta_0$ 的链上。固定 $L$ 传到 $\nu$ 后由平移遍历定理，两个表达式随 $L$ 趋向 $d,d^2$，因为三个格向之和的期望乘 $\beta$ 恰为 $d$。

同链同一副本的贡献是 $O(1/|B|)$。对同链不同副本，沿从第一枚副本走到第二枚的方向把两格边记为 $ab,ij$。删去从 $a$ 到 $j$ 的这整段，留下 $\zeta_0,\zeta_a,\zeta_j$ 三个标签，都要通到场腿。给定中间路 $\eta:b\to i$，其权为
$$
         \frac{\beta^2}{M}\, w(\eta)
                       \langle\zeta_0\zeta_a\zeta_j\rangle^{[v(\eta)]}
                  \le\frac{\beta^2}{M} w(\eta).
$$
中间路可以零步。删去的两份副本各付 $\beta$，未删部分的两枚标签替换外侧半边，故球面分母只按中间路的访问表改维。把至多四种方向相加并对中间路求和，体极限后用[横向二点上界](../../continuity/maximal.md)，再撤场，二阶矩的这部分至多 $C L^{-1}$。这就得到 (5)。

## 从另一条开链借一枚标签

给前 $n$ 步的任意事件 $E$，取其中一条路 $\gamma:x\to y$。在 $Q_n(\gamma)$ 中再计某格边 $ab$ 上其它开链的副本数。以未除 $M$ 的权表示，所得为
$$
      \beta w(\gamma)\langle H_y\zeta_a\zeta_b\rangle^{[v]}
             \le \beta w(\gamma)\langle H_y\zeta_a\rangle^{[v]} .     \tag{6}
$$
等号按前缀和该副本一起删除，界用 (4) 及 $\langle\zeta_b\rangle^{[v]}\le1$。记右侧去掉 $\beta$ 的量为 $\lambda_{a,n}(\gamma)$。它正是在原图插入 $\zeta_x,\zeta_a$、令第一枚标签走满给定 $n$ 步的权。此时暂不归一。对任何固定 $a$ 和 $\epsilon>0$，有常数 $C(a,\epsilon)$，使
$$
               \lambda_{a,n}(E)\le\epsilon+C(a,\epsilon) I_n(E)
                        \qquad(n\ge1).                              \tag{7}
$$

说明为何 (7) 不随 $n$ 增长。选 $x$ 的一邻点 $u$ 及 $u$ 到 $a$ 的固定简单路径。先限制该通道上全部点的总度数至多 $K$，包括两枚标签和所有场腿。被删的权在对全部 $\gamma$ 求和后仍可一致小于 $\epsilon$。事实上只需在两标签全图中估计高次数，把接触通道的边和场乘固定大于一的数，配分比有与体积无关的上界，插入均值绝对值至多一，幂展开权非负。

在限制部分把 $a$ 处的标签改到 $u$，沿通道添一份副本，将原来接 $a$ 标签的半边经通道接到 $u$ 标签。首枚标签的整条路保持原样。同点时标签有编号，不影响操作。新增副本使用末标号，变换可逆，代价只依赖 $K$、通道长度、$N,\beta$。这给 $\epsilon+C\lambda_{u,n}(E)$ 的上界。由 (3) 展开 $H_x$，$\beta\lambda_{u,n}(E)\le I_n(E)$，得 (7)。以上先在足够大的周期图做，$0<h\le1$，再按固定 $n$ 传极限。

现在给定任意误差 $\eta>0$，由 (5) 可先取 $L$ 使 $M\mathbb E|J_B-d|$ 的上极限小于 $\eta$。在 (6) 对 $B$ 所登记的格边取平均，再逐边用 (7) 取足够小的 $\epsilon$，得
$$
                d Q_n(E)\le 2\eta+C_\eta I_n(E)
                       \qquad\text{对一切 }n,E .
$$
常数可依赖有序点。由柱集到整个步子序列的单调类延拓，令 $\eta\downarrow0$ 得 (1) 首式。于是 $r_n$ 是 $dQ/d(2d\Pi_+)$ 关于前缀的条件期望。鞅收敛给 (2) 的第一行。

这里的绝对连续性只说同一温度下的前向步子，不把带一个额外标签的整图视为无标签整图的绝对连续扰动，也不在不同温度间比较典型无限路径。
