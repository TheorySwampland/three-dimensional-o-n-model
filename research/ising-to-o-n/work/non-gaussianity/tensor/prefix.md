# 末态普通二点集中时前缀至多多出一个因子

**研究稿，待复核。** 采用[无场换测度](../spur/change.md)的有限图列和普通桥。固定 $N\ge2$，选单实色规范使初态 $V_{q_0}(f,f)=\langle X_f^2\rangle_{q_0}=1$，$f,w\ge0$，$V_{q_0}(w,f)>0$。允许任意弱外端。假设
$$
       d=1-\langle X_f^4\rangle_{q_0}/3\to0,\qquad
                    \mathbb E_0(V_{q_*}(f,f)-1)_+\to0 .
$$
其中 $q_*$ 为无场桥走完的余图。$q_\tau$ 为未预读终点的到达前缀，可以取在某次标记处。令 $V_\tau=V_{q_\tau}(f,f)$。则
$$
 \boxed{\begin{aligned}
     &\sup_\tau\operatorname{dist}(V_\tau,[1,1+2/N])
                                      \longrightarrow0,\\
     &\sup_\tau\sup_{|t|\le C}
       \left|\langle e^{tX_f}\rangle_{q_\tau}
              -e^{t^2/2}\left(1+\tfrac12(V_\tau-1)t^2\right)\right|
                                      \longrightarrow0 .
 \end{aligned}}                                                       \tag{1}
$$
收敛均在无场桥概率下，$C<\infty$ 固定，允许复 $t$。因此前缀上冲只能表现为单个额外零点对。没有把其幅度设成零。

## 整条后验同时控制

记 $P_\tau(t)=\langle e^{tX_f}\rangle_{q_\tau}$，
$$
    Q_\tau(t)=\mathbb E_0[P_*(t)\mid\mathcal H_\tau]
       =\frac{\langle X_u e^{tX_f}\rangle_{q_\tau}}
                        {t V_{q_\tau}(u,f)}
$$
其中 $u$ 为当前活动端，初始时用 $w$，走完时直接用 $Q_*=P_*$。这是[纵源后验恒等式](../amplitude/transverse.md#精确的后验与两条解析界)。由[末态二点和四点](../spur/change.md#只用末态的证明)，$V_*\to1$ 及末态四点亏损趋零，均依概率。所有正阶矩系数由单窗零点乘积在每个紧集趋于标准高斯系数。对每个正实 $C$，$\mathbb E_0 P_*(C)\to e^{C^2/2}$，由[一根外腿](../amplitude/tilt.md#一根外腿的高阶相对估计)逐阶夹逼再求和。因此 $P_*$ 在复半径 $C$ 盘上的一致误差也在 $L^1$ 中趋零。确实逐阶正系数的期望有同样的高斯上界，余尾可按高斯级数控制。由条件 Jensen 与极大不等式，
$$
           \sup_\tau\sup_{|t|\le C}|Q_\tau(t)-e^{t^2/2}|
                                         \longrightarrow0
$$
依概率成立。

## 不用预设前缀二点有界

只需看任一确定的当前图列使 $Q_\tau$ 已局部一致趋于标准高斯指数。[纵向实源](../../continuity/cone-source.md#实铁磁图)的对数导数给 $tQ_\tau(t)/P_\tau(t)$ 在开右半平面实部非负，且在正实轴严格正。故倒数也有正实部。

如果 $V_\tau\to\infty$，把 $P_\tau,Q_\tau$ 的自变量都换为 $t/\sqrt{V_\tau}$。后一函数局部一致趋于一，前者有方差一及纯磁 Wick 上界，故有整函数子列极限 $P$，且 $P''(0)=1$。于是 $P(t)/t$ 是奇的正实部函数，仅在零有一个一阶极点。由[正实部表示](flag.md#线性项和有限个极点)，$P(t)/t=1/t+c t$，故 $P=1+t^2/2$。这在虚轴上不有界，与特征函数界矛盾。

所以 $V_\tau$ 有界，$P_\tau$ 可不重标而直接取整函数极限。此时 $P(t)e^{-t^2/2}/t$ 仍只有零点处的一阶极点，故
$$
               P(t)=e^{t^2/2}(1+c t^2),\qquad c\ge0 .
$$
同一窗的 $N$ 个磁分量具有 $O(N)$ 对称性，故其联合特征函数是 $e^{-|k|^2/2}(1-c|k|^2)$，对应概率密度相对于标准向量高斯为 $1+c(|x|^2-N)$。非负迫使 $c\le1/N$。又 $V_\tau\to1+2c$。若 (1) 失效，可选一列保留 $Q_\tau$ 所有固定盘上收敛又违反 (1) 的样本及前缀，与刚才的确定性结论矛盾。

尤其在这些假设下，任意固定的前缀仍可能保留 $0\le c\le1/N$ 的连续自由度。只凭纵向源的实部性和末态集中，尚不能删去这个自由度。

## 三色和四色消去最后一个因子

在 $N=3,4$ 有
$$
            \boxed{\qquad \sup_\tau |V_\tau-1|\longrightarrow0
                                   \quad\text{依无场桥概率}.\qquad}    \tag{2}
$$
对每张当前图、任一非负外端 $u$，$\langle X_u\rangle_{q_\tau,tX_f}$ 随 $t\ge0$ 不减。确实把含第一色的二维平面和其余一色或二色分成两块。按[两块振幅的格条件](../../os/vector/cluster.md#振幅单调差与正链权)，在第一块平方振幅的偏序下有 FKG。有非负纵向场时该格条件仍成立，因把实场当作余弦源后，条件 XY 的各边及实场项之间均有 Ginibre 非负协方差。第一块两指定实轴均值随该块振幅增加，条件协方差也非负，故 $\operatorname{Cov}_{q_\tau,tX_f}(X_u,X_f)\ge0$。零半径先删去即可。

因此在上节任一可能出现的确定图列上，未读完时的函数
$$
                \frac{\langle X_u\rangle_{q_\tau,tX_f}}
                            {V_{q_\tau}(u,f)}
                =\frac{tQ_\tau(t)}{P_\tau(t)}
                    \longrightarrow\frac{t}{1+c t^2}
$$
在整个正半轴不减。这迫使 $c=0$。末态本身已集中，故 (2) 成立。

于是[无场换测度的全部前缀估计](../spur/change.md#全部前缀)所用的正向上冲量在这两种分量数下可由**末态**正向上冲假设直接控制到依概率趋零。所有前缀的普通窗四点亏损也趋零。该结论不要求外端和所用窗之间有正距或非退化的定标二点；仍需末态正向上冲假设。
