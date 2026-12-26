# 普通桥整份步列和时钟对多处边强的混合响应

**研究推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设全格二荷和 $Y_l=l^{o(1)}$。取任意有限子图，允许任意 $0\le J_e\le\beta_\chi$。用[普通桥](../../large-charge/finitebridge.md)的复单位，$\mu^J_{yz}$ 是从 $y$ 到 $z$ 的未归一测度，保留整条有序步列和每一次停留的[实际时间](../../non-gaussianity/competition/stop.md#连续时间与改换终点)。其总质量为 $G^J(y,z)=\langle z_y\bar z_z\rangle_J$。以 $T_v$ 记在 $v$ 的总用时，以 $L_v$ 记到达次数，计首尾和重复。

## 结论

任意固定的 $k,l\ge0$ 及 $M\ge1$。取 $k$ 条互异最近邻边 $e_i=a_i b_i$，另取 $l$ 个格点 $a_{k+1},\ldots,a_{k+l}$。允许点重合，端点 $y,z$ 也可重合。设这些位置直径至多 $R^M$，不限制整张图的大小。记
$$
 d_i=1\vee\min\left\{|a_i-y|_\infty,|a_i-z|_\infty,
                                       \min_{j\ne i}|a_i-a_j|_\infty\right\}.
$$
则有全变差估计
$$
 \boxed{\qquad
   \int \prod_{i>k} L_{a_i}\,
       \left|\partial_{J_{e_1}}\cdots\partial_{J_{e_k}}\mu^J_{yz}\right|
                   \le R^{o(1)}\prod_{i=1}^{k+l} d_i^{-3/2}.
 \qquad}                                                          \tag{1}
$$
次幂记号表示任给 $\epsilon>0$ 可付 $C_{k,l,M,\epsilon}R^\epsilon$。特别可以在左侧改取任意只依赖路径记录的有界测试的响应绝对值，测试本身不随耦合改变。只取一次时间切口 $T_x\le L_x$ 时，
$$
 \left|\partial_{J_{e_1}}\cdots \partial_{J_{e_k}}
           \langle z_x^2\bar z_y\bar z_z\rangle_J\right|
             \le R^{o(1)}\prod_{i=1}^{k+1}d_i^{-3/2},\qquad a_{k+1}=x.
                                                                    \tag{2}
$$
这里用了[单点切口](../../non-gaussianity/interior/damping.md#二点和一访)
$\langle z_x^2\bar z_y\bar z_z\rangle_J=2\int T_x\,d\mu^J_{yz}$。

## 两种占据估计

对零阶 (1) 直接用[有限桥的逐点矩 (5)](../../large-charge/finitebridge.md#在最长边断开欧拉路)。距离有界的重复点只改变常数，普通端因子至多一，单个位置的二荷权至多 $C d_i^{-3/2}\sqrt{Y_{4d_i}}$。同一文的[集合矩 (3)](../../large-charge/finitebridge.md#任意集合)给出任意固定 $p\ge4$ 及 $s\ge1$ 时
$$
     \left\|\sum_{u\in v+Q_s} L_u\right\|_{L^p(\mu^J_{yz})}
                         \le C_{p,\epsilon} s^{3/2+\epsilon}.
                                                                    \tag{3}
$$
下文还会在零阶标记的乘积外乘固定多个随机变量，每个在每个充分大固定阶有 $R^{o(1)}$ 的范数。此时同一零阶结论仍成立。事实上先用 Hölder，使原乘积的指数为 $1+\delta$。用 $L_v^{1+\delta}\le L_v^2$，相同逐点矩允许重数二，最后取 $1/(1+\delta)$ 次幂只多损失 $R^{C\delta}$，$\delta$ 可任意小。

## 余配分比的对数导数

固定路径及全部时间，写 $p_v=\sqrt{1-T_v}$、$p_e=p_a p_b$ 于 $e=ab$，$(pJ)_e=p_e J_e$。实际密度为
$$
     \prod_e(J_e/2)^{n_e}\,\frac{Z(pJ)}{Z(J)},
$$
$n_e$ 为使用该边的步数。有限图可逐路径微分。逐点时间单纯形给分母 $\prod_v L_v!$，故任意紧耦合范围的步数多项式及固定阶微分均可绝对求和。

对 $k\ge1$ 归纳，假设 (1) 已知到 $k-1$ 阶，任意固定个数的额外标记均可用。对非空 $I\subset\{1,\ldots,k\}$，记
$$
       \kappa_I(J)=\partial_{J_I}\log Z(J),\qquad
       B_I=\partial_{J_I}\log\frac{Z(pJ)}{Z(J)}
              =\left(\prod_{i\in I}p_{e_i}\right)\kappa_I(pJ)-\kappa_I(J).
$$
$\kappa_I$ 就是能量的联合累积量。置
$$
        U_i=\{u: |u-a_i|_\infty\le d_i/10+2\},\qquad
        V_i=\sum_{u\in U_i}\frac{L_u}{(1+|u-a_i|_\infty)^3}.
$$
断言有非负的 $W_I$，在每个充分大固定阶的 $L^p(\mu^J_{yz})$ 范数均为 $R^{o(1)}$，且
$$
  |B_I|\le R^{o(1)}\prod_{i\in I}d_i^{-3/2}
                        \left(1+W_I+\sum_{i\in I} d_i^{3/2} V_i\right).
                                                                    \tag{4}
$$

若 $|I|$ 偶，直接用[偶次累积量 (4)](even.md#三维格的最近位置界)于两图。若 $|I|$ 奇，对 $i\in I$ 保留 $\kappa_I(J)$ 的这一条边，写成
$$
           \partial_{J_{I\setminus\{i\}}} G^J(a_i,b_i).
$$
归纳假设给 $R^{o(1)}\prod_{j\in I\setminus\{i\}}d_j^{-3/2}$，因为额外终点 $b_i$ 只比 $a_i$ 多挪一格。这就控制了
$(1-\prod_{i\in I}p_{e_i})\kappa_I(J)$，使用
$1-p_{e_i}\le T_{a_i}+T_{b_i}$。

剩余的差 $\kappa_I(pJ)-\kappa_I(J)$ 在两图间直线积分。每一条新增微分边 $e=uv$ 给一枚**偶数次**累积量，系数至多 $C(T_u+T_v)$。允许 $e$ 和先前边重复。先只取距 $a_{i_0}$ 至多 $R^N$ 的边，$i_0\in I$ 固定，$N$ 是依 $M,k$ 选定的大常数。以 $u$ 为代表点，记 $d(u)=1\vee\min_{i\in I}|u-a_i|_\infty$。若 $u\notin\bigcup_{i\in I}U_i$，新增点使所有旧的最近距离至多缩短固定倍数。故按偶次估计，除去 $R^{o(1)}\prod_{i\in I}d_i^{-3/2}$ 后，所费至多为
$$
               C \sum_{u:\ |u-a_{i_0}|_\infty\le 2R^N}
                                    L_u d(u)^{-3/2}.
$$
这个量放入 $W_I$，按二进环带及 (3) 有要求的范数。若 $u\in U_i$，新增点和第 $i$ 个点各按 $1\vee|u-a_i|_\infty$ 计最近距离，其余旧点仍可用 $c d_j$。事实上 $|a_i-a_j|_\infty\ge\max(d_i,d_j)$ 在两位置不重合时成立，有界距离用常数。故这部分给 (4) 中的 $d_i^{3/2}V_i$ 项。$T_v$ 按 $v$ 作代表点同理。

更远的边在[偶次有限图界 (1)](even.md#有限图的偶次不等式)中给出两枚同号腿，距所有其它腿至少 $|u-a_{i_0}|_\infty/2$。用普通复 Wick 上界及 $G_\infty(x)\lesssim (1+|x|_\infty)^{-1}$，该偶次累积量至多 $C_k |u-a_{i_0}|_\infty^{-2}$。因此这部分放入 $W_I$ 的费用至多为
$$
             C_k R^{3Mk/2}\sum_{u:\ |u-a_{i_0}|_\infty> R^N/2}
                                    L_u |u-a_{i_0}|_\infty^{-2}.
$$
在 (3) 取 $\epsilon=1/4$，选 $N>6Mk+4$ 即有一致范数界。这完成 (4) 的证明。整图直径不需要取固定次幂上界。

## 各导数块合并

将 $k$ 个微分按落在步数因子上的集合 $I_0$ 及其余指标的集合划分 $\pi$ 展开。在正耦合上，每项的绝对值测度至多为
$$
     d\mu^J_{yz}\;
        \prod_{i\in I_0}\frac{n_{e_i}}{J_{e_i}}
                    \prod_{I\in\pi}|B_I|.
$$
前一组分母可直接消去。令 $J'$ 仅在 $I_0$ 的边改为 $\beta_\chi$，则
$$
       d\mu^J_{yz}\prod_{i\in I_0}\frac{n_{e_i}}{J_{e_i}}
             \le C_k\, d\mu^{J'}_{yz}\prod_{i\in I_0}L_{a_i}.
$$
确实每条被微分的边至少走过一次时，将其余幂放大，分子余配分不减，分母配分的比至多 $e^{k\beta_\chi}$。路径使用该边的次数至多为 $2L_{a_i}$。式 (4) 中的 $W_I$ 是到达次数的固定非负加权和，故同样的范数界对 $\mu^{J'}_{yz}$ 仍成立。

代入 (4) 后，任一项在每个块至多选择一个 $V_i$。对该处展开和式，原先 $d_i^{-3/2}$ 被消去，换成 $u_i\in U_i$ 的一次到达，权 $(1+|u_i-a_i|_\infty)^{-3}$。连同 $I_0$ 和原有 $l$ 个标记应用零阶估计，$W_I$ 按 (3) 后的 Hölder 说明吸收。所有保留的标记都在自己的 $U_i$ 内，因此原来距离 $d_i$ 无界时，移后与各其它保留标记及外端的距离仍至少为 $c d_i$。每枚标记便重新给出 $R^{o(1)}d_i^{-3/2}$。对 $u_i$ 求和只损失 $O(\log(2R))$。块数和阶数固定，归纳即闭合。最后对零耦合用有限图连续性或逐步列 Fatou。

(1) 不要求基础图在任何一处完整。奇数个能量的普通累积量若直接取其中一边作终点，再用 (1)，仍少这一边的距离因子。比值的对数导数在 (4) 中保留了余图差，这使每个缺少因子的块另带一个受局部位置控制的实际访问。
