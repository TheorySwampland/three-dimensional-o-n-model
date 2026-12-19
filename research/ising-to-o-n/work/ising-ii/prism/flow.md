# 两个横向分量的守恒流

取有限铁磁单位球面图，$N\ge4$，耦合 $J_{ij}\ge0$，外场为沿 $X$ 轴的 $H_i\ge0$。另取两个互相正交且均垂直于 $X$ 的轴 $Y,Z$。写 $K_{ij}=\langle Y_iY_j\rangle=\langle Z_iZ_j\rangle$。在同一个背景下，对任意非负 $L,R$ 置
$$
 u=K L,\quad v=K R,\quad \gamma=L^{\mathsf T}K R,\qquad
 I_{ij}=J_{ij}\langle (Y_iZ_j-Z_iY_j)(L\cdot Y)(R\cdot Z)\rangle .
$$
有
$$
 \boxed{\quad I_{ji}=-I_{ij},\qquad
 \sum_j I_{ij}=L_i v_i-R_i u_i,\qquad
 |I_{ij}|\le J_{ij}(u_i+v_i)(u_j+v_j).\quad}                            \tag{1}
$$
流的守恒不因中间另有正纵场而改变。

## 二阶支配

对任意实向量 $d$，另加场 $\epsilon d\cdot Z$。由于总场占最多两个方向，按[余维二协方差支配](../lorentz.md#任意分量数的协方差支配)，
$$
 \operatorname{Cov}_\epsilon(Z_i,Z_j)\le\langle Y_iY_j\rangle_\epsilon .
$$
零处为等号。比较二次项，在原场中得到
$$
 \tfrac12\langle(Z_iZ_j-Y_iY_j)(d\cdot Z)^2\rangle
      \le (Kd)_i (Kd)_j .
$$
在 $Y,Z$ 平面旋转 $45$ 度并用反射对称性，左端恰为
$\langle Y_i Z_j(d\cdot Y)(d\cdot Z)\rangle$。于是
$$
 \langle Y_i Z_j(d\cdot Y)(d\cdot Z)\rangle
       \le (Kd)_i(Kd)_j .                                               \tag{2}
$$
这一行允许 $d$ 有任意符号。对 $d=L+R$，左边四项均非负。事实上按坐标展开边权与非负纵场，单点偶矩非负。两项之差乘 $J_{ij}$ 就是 $I_{ij}$，故得到 (1) 的最后一项。更一般地取 $d=aL+a^{-1}R$，优化 $a>0$ 得
$$
 |I_{ij}|\le J_{ij}(\sqrt{u_i v_j}+\sqrt{u_j v_i})^2 .                  \tag{3}
$$
散度式则在 $i$ 旋转 $Y_i'=Z_i,Z_i'=-Y_i$，对 $(L\cdot Y)(R\cdot Z)$ 分部积分得到。

## 在柱上沿一段积分

若 $L,R$ 分别支在柱的左右端面，则每两相邻层间的定向流量都是 $\gamma$。令 $B$ 为中间连续的 $r+1$ 层，所有纵边强度均为 $\beta$。由 (1) 及两数均值不小于几何均值，
$$
 r\gamma\le \beta\sum_{i\in B}(u_i+v_i)^2 .                             \tag{4}
$$
若背景仅为 $H=L+R$，则 $u_i+v_i=m_i=\langle X_i\rangle$。用[对数分布的端场](obstacle.md#同一个内场用于全部端场)，在四图上取 $W=0$。按该页 (6) 的证明，此时没有补场代价。若 $r\asymp n$，则
$$
 \log\frac{Z_nZ_{n+2m}}{Z_{n+m}^2}
 \le C_{N,\beta}\frac A n
 \left[1+\frac{\log^2(2n)}A
           \sum_{i\in B}\mathbb E\,m_i^2\right].
$$
因而在 $A=O(n^2)$ 的柱上，若能对所有充分大的 $n$ 及任意大的延伸长度 $m$ 给出
$$
 \frac1{|B|}\sum_{i\in B}\mathbb E m_i^2=o(1/(n\log n)),
                                                                            \tag{5}
$$
就足以应用[半步采样](sampling.md#临界常数)得到精确中心的平移不变性。

## 单图上的内场选择

设 $B$ 还与两端都相隔至少 $c n$，$c>0$ 固定。在固定图和固定 $L,R$ 上可选支在 $B$ 的非负 $w$，使对 $H=L+R+w$ 有
$$
 (K w)_i\ge T(u_i+v_i),\qquad
 w_i[(K w)_i-T(u_i+v_i)]=0\qquad(i\in B).
$$
这是[障碍场](obstacle.md#障碍场的存在和总压强代价)的单图版本。只须把全段 $B$ 作为一个指定集合，角速度在它上面恒定，仍有 $w^{\mathsf T}K(L+R)\le C_{\beta,c} A/n$。故加入此场的对数配分增量不超过 $w^{\mathsf T}m\le C_{\beta,c}(1+T)A/n$，而 (4) 变成
$$
 r\gamma\le \frac{\beta}{(1+T)^2}\sum_{i\in B}m_i^2 .                 \tag{6}
$$
此处内场的选择依赖于 $L,R$，不能直接在四图端场积分中逐次使用 (6)。同一内场的平均障碍只直接控制 $\mathbb E(u_i+v_i)$，不能把它的平方当成 (4) 中的平方平均。


## 同一个内场的二阶矩判据

可改用下述固定点，其选择不依赖正在积分的端场。仍用[端场与图的混合权](obstacle.md#同一个内场用于全部端场)。给定仅在 $B$ 非零的内场 $w$，在各样本中置 $z_i=(K(L+R))_i$，$K$ 对应总场 $H=L+R+w$。由 $m_i=(KH)_i$，有 $0\le z_i\le1$。对每个 $\lambda>0$，存在 $0\le w_i\le\lambda$ 满足
$$
 w_i=\lambda\,\frac{\mathbb E z_i^2}{\mathbb E z_i},\qquad i\in B.        \tag{7}
$$
确实，原柱连通且在正端场样本中 $z_i>0$，右边是闭立方体内的连续自映射。严格正性也可由保留横向两点展开中的一条简单路径看出。

因各图中 $w$ 与两端场分别相隔 $c n$，分部积分的[局部平方界](obstacle.md#同一个内场用于全部端场)给出
$$
 \lambda\sum_{i\in B}\mathbb E z_i^2
  =\mathbb E[w^{\mathsf T}K(L+R)]\le C_{\beta,c}D,\qquad D=A/n .
$$
代回 (4)，即 $\Gamma=\mathbb E\gamma\le C_{\beta,c}D/(\lambda n)$。为估计零端场下的代价，记第 $a$ 张图（四张图顺次编号）在总场 $w$ 下的磁化为 $m_i^{a,0}(w)$，置
$$
 F(w)=\frac1A\sum_{i\in B}
     \frac{\mathbb E z_i^2}{\mathbb E z_i}\sum_{a=1}^4 m_i^{a,0}(w).
$$
加入 $w$ 在四个零端场样本下的总对数配分增量由凸性至多为 $\lambda A F(w)$。于是对 $x=\lambda n$，
$$
 \boxed{\quad
 \log\frac{Z_nZ_{n+2m}}{Z_{n+m}^2}
 \le C_{N,\beta,c}D
       \left[1+x F(w)+\frac{\log^2(2n)}x\right].\quad}                   \tag{8}
$$
这里的 $\Gamma$ 正是[交比积分](obstacle.md#障碍场的存在和总压强代价)中的量。

若有 $b_n\to\infty$，对 $x=b_n\log(2n)$ 的任意大延伸长度均可选 (7) 的解使 $b_nF(w)\to0$ 一致成立，即可在各边同阶时得到精确中心的柱方向平移不变性。这一条件比较的是固定点给出的加权端响应和零端场下的实际磁化，未假定各端场的预测由同一线性函数表示。


例如若对内场 $0\le w_i\le b_n\log(2n)/n$，在 $B$ 上全部端场样本中逐点有统一上界 $m_i\le M_i$，且 $b_n A^{-1}\sum_{i\in B}M_i^2\to0$，则 $b_n F(w)\to0$。这由 $\mathbb E z_i^2/\mathbb E z_i\le M_i$ 即得。此处尚未在 $\beta_{\rm ord}$ 验证这个磁化估计或 (8) 的全条件。

## 零磁化下只需考虑有显著传输的样本

这里假设 $m_*=0$。三维各边同阶时，如果精确中心的平移结论失败，则存在一列上述有限图和非负纵场，$H=L+R+w$，$w$ 支在中间三分之一的厚层 $B$，满足
$$
 \gamma\ge c\,D/\log(2n),\qquad
 \sum_{i\in B}(u_i+v_i)^2=o(n^2\gamma).                                 \tag{9}
$$
特别地，记无向求和只计 $B$ 内的纵边，$0/0=0$，则该列满足
$$
 \frac{1}{\gamma}\sum_{ij}
 \frac{I_{ij}^2}{u_i v_j+u_j v_i}\longrightarrow\infty .                 \tag{10}
$$
确实，分母为零时由 (3) 分子为零。把总流 $r\gamma$ 对这批边使用 Cauchy，分母总和至多 $\sum_B(u_i+v_i)^2$，故 (9) 推出 (10)。

为证 (9)，在整段 $B$ 取[平均障碍](obstacle.md#障碍场的存在和总压强代价)，将目标 $L$ 换成 $L+R$。给定 $1\le T\le\log(2n)$，
$$
 \mathbb E(Kw)_i\ge T\mathbb E z_i,\qquad
 w_i[\mathbb E(Kw)_i-T\mathbb E z_i]=0\quad(i\in B).
$$
存在性和代价与该页相同，内场只算成一个场，$w^{\mathsf T}\mathbb E m\le C(1+T)D$。

在所有延伸长度、上述 $T$ 和全部这样的解上一致有
$$
 \frac1{|B|}\sum_{i\in B}\mathbb E m_i=o(1).
$$
理由是 $m_i\ge w_i K_{ii}\ge c_\beta w_i/(1+w_i)$，最后用给定其余自旋时与单点 $w_i$ 场比较及[单点二阶矩](../cavity.md#强场端点的额外衰减)。所以任意固定 $\epsilon>0$ 下 $B$ 中 $w_i\ge\epsilon$ 的占比趋零。在 $B$ 均匀选根并对 $\omega$ 平均，任一固定邻域内的场均依概率趋零，且根距原柱侧边和 $B$ 边界依概率趋于无穷。因此每个局部聚点都是零场平移不变 Gibbs 态，第一坐标均值为零。取反例列即可知一致性。

以 $\delta_n\downarrow0$ 控制上式左边，取
$T=\max(\sqrt{\delta_n}\log(2n),\sqrt{\log(2n)})$。
由 $0\le z_i\le1$ 及平均障碍，
$$
 \mathbb E\sum_B z_i^2\le\sum_B\mathbb E z_i
 \le |B|\delta_n/(1+T)=o(|B|/\log(2n)).
$$
如果某列居中自由柱的聚点不沿柱方向平移不变，则[采样判据](sampling.md#临界常数)表明沿一条子列 $q_n\ge cD\log(2n)$，其中 $n$ 取原柱半长，横截面不变。由[延伸交比](../center.md#两面加场和自由端的交比)选择足够大有限 $m$，其对数交比仍至少为 $cD\log(2n)/2$。用[同一内场积分](obstacle.md#障碍场的存在和总压强代价)的 (6)，因 $T=o(\log n)$，必有 $\Gamma\ge c' D/\log(2n)$。只保留 $\gamma\ge\Gamma/2$ 的样本仍保留至少一半总传输。在其中按 $\gamma$ 加权，$\sum_B z_i^2/(n^2\gamma)$ 的均值趋零。选出一个样本便得 (9)。

故只需在 $\gamma\gtrsim D/\log(2n)$ 的区域排除 (10)，甚至只须排除 (9) 本身。未证明这一区域的排除。不能无条件对任意小的 $\gamma$ 要求 (10) 左边有界。例如零场一维长度 $n$ 的链，取 $L,R$ 为两端的单位测试向量，单步方向回归系数为 $0<a<1$。由球面对称和链的条件独立性，$u_i=a^i/N,v_i=a^{n-i}/N,\gamma=a^n/N$。逐边流均为 $\gamma$，分母是 $\gamma(a+a^{-1})/N$，所以归一化和随链长线性增长。


同一例子也可把两单位测试同时当成实际端场。给定除 $Y$ 外的投影后，$Y$ 的两点条件期望非负，而新场权 $e^{X_0+X_n}$ 只看这些投影且在 $[e^{-2},e^2]$ 之间。因此每个 $K_{ij}$ 与原值相差至多固定因子，归一化和仍线性增长。

## 有符号测试的一个后果

式 (2) 实际给出一个半正定矩阵。固定 $i,j$，在测试下标 $a,b$ 上定义
$$
 B_{ab}=\tfrac12\big[
 K_{ia}K_{jb}+K_{ib}K_{ja}
 -\langle Y_i Z_j (Y_a Z_b+Y_b Z_a)\rangle\big].
$$
对任意实 $d$，$d^{\mathsf T}B d\ge0$。例如 $d$ 的选取使 $(Kd)_i=0$ 时，$\langle Y_iZ_j(d\cdot Y)(d\cdot Z)\rangle\le0$ 对每个 $j$ 成立。另一方面，取任意非负向量 $p$，将二阶比较乘 $p_i p_j$ 求和并交换 $Y,Z$，得
$$
 \langle (p\cdot Y)^2(d\cdot Y)^2\rangle
 -\langle (p\cdot Y)^2(d\cdot Z)^2\rangle
 \le 2(p^{\mathsf T} K d)^2 .
$$
左端不是取绝对值。$d$ 非负时左端也非负，因它等于
$2\langle (p\cdot Y)(p\cdot Z)(d\cdot Y)(d\cdot Z)\rangle$。
这些不等式对任意同轴实背景的上界仍成立，因为 (2) 的协方差论证不要求 $H$ 同号。最后一步取非负项的推断仍以 $H\ge0$ 为前提。
