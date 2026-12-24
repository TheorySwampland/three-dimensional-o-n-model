# 给定无向次数后，通行点与角流的自对偶分解

研究推导，待复核。有限无向多重图 $M$，无自环，每份边副本有标号，所有顶点度数为偶数。略去孤立点。记 $H$ 为半边集，$H_v$ 是接到 $v$ 的半边集，$d_v=|H_v|$，边数为 $m$。选定一条边 $f$。可把 $f$ 看作从终点回到起点的补边，删去它就是[温度响应中的无向重数表](../../../ising-to-o-n/work/infrared/sharpness/flow.md)。给定该表后均匀取规定散度的定向，再均匀入出配对。

在全图给每条边指定一个参考方向。对均匀平衡定向，记边 $e$ 的相对方向为 $\sigma_e=\pm1$。给定定向再逐点均匀配对入出半边得到有向圈。置
$$
         p_e=\Pr\{e,f\text{ 在同圈}\},\qquad
         j_e=\mathbb E[\sigma_e\sigma_f].
$$
给 $f$ 固定方向后，$e\ne f$ 的 $p_e,j_e$ 正是开迹的通行概率与有向读数，若 $f$ 改向则相应调整约定。

## 结论

在 $H$ 的子集 $S$ 上构造下述正概率律。它满足 FKG 格条件，且与补集 $S^c$ 同律。对每个 $S$ 定义边上的一个等价关系，增加 $S$ 时等价类只会合并。记含 $f$ 的类为 $\mathcal C(S)$。则
$$
 \boxed{\begin{aligned}
                 p_e&=\Pr\{e\in\mathcal C(S)\},\\
                 j_e&=\mathbb E J_e(S),\\
                 |J_e(S)|&=\mathbf1_{\{e\in\mathcal C(S)
                                            \cap\mathcal C(S^c)\}} .
 \end{aligned}}                                                       \tag{1}
$$
$J_e$ 只取 $0,\pm1$，$J_f=1$。特别由正关联可直接恢复[定向平方界](../../../ising-to-o-n/work/os/direction.md#边定向的条件界) $|j_e|\le p_e^2$。还有一个条件守恒式。在任一不接触 $f$ 的顶点 $v$，记 $\varepsilon_{v,e}=1$ 若参考方向从 $v$ 流出，反向为 $-1$。则
$$
             \mathbb E\left[
                    \left.\sum_{e\ni v}\varepsilon_{v,e}J_e(S)
                       \right|S\setminus H_v\right]=0 .              \tag{2}
$$
即使知道所有其它顶点的选择，仍有此式。这里没有声称逐份 $S$ 都满足守恒。

## 二元线性约束

以下正交补均取有限域 $\mathbb F_2$ 的点积。令 $E\subset\mathbb F_2^H$ 要求每条边两端的位相同。对 $S\subset H$ 令 $L_v(S)$ 要求 $H_v$ 上全部位的和为零，且 $S\cap H_v$ 上各位相同。置
$$
       L(S)=\bigoplus_v L_v(S),\qquad D(S)=L(S)\cap E .
$$
于是每一份 $D(S)$ 中的表都直接给出各边的位。若两条边在 $D(S)$ 中的每一份表上都相同，就将它们归于同一类。这是所需的等价关系。因为增加 $S$ 使 $D$ 变小，等价类随之变大。

有 $E^\perp=E$，且
$$
                  L_v(S)^\perp=L_v(S^c).
$$
事实上设 $d=d_v,\ k=|S\cap H_v|$。$L_v(S)^\perp$ 由全一向量及支在 $S\cap H_v$ 上的偶校验向量张成，正是补集各位相同且和为零的全部表。使用了 $d$ 为偶数。另外
$$
      \dim L_v(S)=d-k-\mathbf1_{\{k=0\}}+\mathbf1_{\{k=d\}},
      \qquad
      \dim D(S)-\dim D(S^c)=\dim L(S)-m .                           \tag{3}
$$
后式用 $D(S^c)=(L(S)+E)^\perp$。

## 概率权与正关联

定义
$$
        I_d(k)=\int_0^{\pi/4}
                    (\cos t-\sin t)^k(\sin t)^{d-k}\,dt ,
                 \qquad 0\le k\le d .
$$
给 $S$ 的权为
$$
            2^{\dim D(S)}
                  \prod_v 2^{\mathbf1_{\{k_v=0\}}} I_{d_v}(k_v),
                 \qquad k_v=|S\cap H_v| .                          \tag{4}
$$
换元 $t\mapsto\pi/4-t$ 得 $I_d(k)/I_d(d-k)=2^{k-d/2}$。代入 (3)，权在取补时不变。

为证格条件，在每个顶点各添一个位 $a_v$。固定全部边两端相同和全部顶点偶校验的约束。对选入的每条半边 $h$，再令其位等于所接顶点的 $a_v$。解空间维数恰为 $\dim D(S)+\sum_v\mathbf1_{\{k_v=0\}}$。这是常数减所加约束在原解空间上的秩，因而对 $S$ 超模。另一个因子 $I_d(k)$ 关于 $k$ 对数凸，只须在积分中对相邻两个幂次用 Cauchy。故 (4) 满足 FKG 格条件。

## 圆周积分

在每个顶点用角 $\theta_v$，写 $s_v=(\cos\theta_v,\sin\theta_v)$。定义实张量
$$
                      T_v=\int s_v^{\otimes d_v}\,d\nu(\theta_v)
$$
其中 $\nu$ 为圆周概率 Haar 测度，两个坐标用 $0,1$ 编号。只有位和为偶数的分量非零。取到第一八分圆后，较大坐标可以是两个坐标中的任一个。若较大坐标的编号是 $a_v$，则任一半边 $h$ 的坐标绝对值为
$$
                \sin t+(\cos t-\sin t)\mathbf1_{\{s_h=a_v\}},
$$
这里 $s_h\in\mathbb F_2$ 只是半边的位。展开乘积即得
$$
          T_v=\frac2\pi\sum_{S_v\subset H_v}
               2^{\mathbf1_{\{S_v=\varnothing\}}} I_{d_v}(|S_v|)
                          \mathbf1_{L_v(S_v)} .
$$
按每条边两端的相同坐标收缩，即与 $\mathbf1_E$ 作实内积。全部顶点展开后，所得各项正是 (4) 乘同一个常数。总和为
$$
         \int \prod_{e=ij}\cos(\theta_i-\theta_j)\prod_v d\nu(\theta_v)
                          =2^{-m}N_0(M)>0 ,
$$
$N_0$ 为平衡定向数。虽然原角积分的被积函数可能有符号，(4) 是概率的非负权。

在实坐标展开中，每条边的位记为 $s_e$，令 $\tau_e=(-1)^{s_e}$。给定 $S$ 时 $s$ 在 $D(S)$ 上均匀，故 $\mathbb E(\tau_e\tau_f\mid S)=\mathbf1_{\{e\in\mathcal C(S)\}}$。再看 $T_v$ 的另一种展开。逐点把半边完全配对，各对要求两位相同，每份配对的权为 $[2^{d_v/2}(d_v/2)!]^{-1}$。给定配对，闭圈各有一个独立公平位。于是 $\mathbb E\tau_e\tau_f$ 为同圈概率。每个无向闭圈有两种定向可能，两种展开中的圈权相同，得 (1) 第一式。

## 有向读数

取反对称矩阵
$$
          B=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
把 $e$ 的两端按参考次序用 $B$ 收缩代替单位阵收缩。对应的角因子是 $s_i^{\mathsf T}B s_j=\sin(\theta_j-\theta_i)$。先设 $e\ne f$，在这两条边都作上述替换，并在全式乘负号，再除原收缩。这恰为 $j_e$，因为相对定向号的 Fourier 加权将每个余弦换成 $\mathrm i\sin(\theta_i-\theta_j)$。

给定 $S$，令 $r$ 为 $e,f$ 两条边参考起点所对应的两条半边的指标向量之和。改后收缩要求 $s\in L(S)\cap(r+E)$，每项再乘 $-(-1)^{r\cdot s}$。若交集为空取 $J_e=0$。否则将这些符号之和除以 $2^{\dim D(S)}$ 就是 $J_e(S)$。非空时该交集是 $D(S)$ 的一个平移。因此符号平均非零当且仅当 $r\perp D(S)$，也就是 $e\in\mathcal C(S)$。而非空条件本身是 $r\in L(S)+E$，等价于 $r\perp D(S^c)$，即 $e\in\mathcal C(S^c)$。这给出 (1) 末两式。对 $e=f$ 直接定义 $J_f=1$。

最后，固定其它各点的 $S$，只在 $v$ 对 (4) 求和。这样就把 $v$ 处的张量恢复成真实 $T_v$。按 $\varepsilon_{v,e}$ 给有向插入乘号，总能把 $B$ 移至 $v$ 这一端。对所有入射半边求和，正是对 $s_v^{\otimes d_v}$ 同时作无穷小旋转再积分。其积分为零，其余点的张量和 $f$ 处的插入都不动，便得 (2)。若 $v$ 接触 $f$，在另外的边上作此求和，缺少的项由 $B^2=-I$ 恰好补为 $\varepsilon_{v,f}J_f$，所以计入 $f$ 后仍为零。

(2) 因而允许把每个顶点的守恒式乘上任一不读该点半边集合的随机函数。平方界仅用了两件事，即一个递增类要同时在互补配置上命中以及格条件。要从这里控制温度响应，还需区分有向交集读数的平均与其绝对值，或加强多个顶点同时条件化后的守恒。
