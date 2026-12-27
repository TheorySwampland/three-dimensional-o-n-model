# 隔离的两个事件给出对全轴更新近乎不变的信号

**研究推导，待复核。** 沿用[激活三或四根轴](step.md)。本页只在真实零场有限图上使用。设 $A,B$ 是只读 $S$ 上 $P$ 平面半径的紧事件，$\mu(A),\mu(B)\ge e^{-D}$，$D\ge1$。任意正概率的可测事件可在保持一半以上质量时先从内部取紧集，避开零半径。设
$$
                    c_\delta(a,b)\ge R>0\qquad(a\in A,\ b\in B).
 \tag{1}
$$
以下 $K_W$ 仍在整个图上重采，不限在 $S$。

## 同一份扩张对所有坐标有效

取整数 $m\ge 8D$，$d_0=\delta/(4m)$，$R_0=R/(4m)$。$0<H\le H_0,\ L\ge1$ 任取。存在一份只读 $S$ 的单调事件 $E$，$e^{-D}\le p=\mu(E)\le1/2$，对所有 $W=P\oplus Q$，$\dim Q\in\{1,2\}$，有
$$
 \boxed{\begin{aligned}
 \epsilon_W
   &:=p^{-1}\|(I-K_W)\mathbf1_E\|_{L^2(\mu)}^2\\
   &\le C\left(\frac{D}{m}
        +\frac{m}{R}\left[
           L H^{-2}D+n e^{-cL}
                  + E_{\mu(\cdot\mid E)}\sum_{i\in S}
                          \Phi_{d_0}(M_i(t_W,H))\right]\right).
 \end{aligned}}                                                    \tag{2}
$$
$t_W$ 表该块的总长度平方。这里近不变是指一次重采后判别事件正负的实际错误概率至多 $2p\epsilon_W$。$E$ 可以递增或递减，取决于哪一侧扩张得慢。

定义
$$
 A_j=\{v:\ \inf_{a\in A}c_{jd_0}(a,v)\le jR_0\},\qquad
 B_j=\{v:\ \inf_{b\in B}c_{jd_0}(v,b)\le jR_0\},
                     \qquad 0\le j\le m .
$$
各自递增为一列，作为半径事件则 $A_j$ 递增、$B_j$ 递减。因正部次可加和 (1)，$A_m,B_m$ 不交。取终值质量至多 $1/2$ 的一列，记作 $E_j$。相邻质量比的对数之和至多 $D$，故存在 $j<m$ 使 $\mu(E_{j+1})\le e^{D/m}\mu(E_j)$。取 $E=E_j$。

写 $\nu=\mu(\cdot\mid E)$。若为 $A$ 列，耦合 $\nu,\nu K_W$ 时除 $c_{d_0}>R_0$ 的部分外，第二个样本必在 $E_{j+1}$；为 $B$ 列则反向计费。又 $\nu K_W\le\mu/p$，所以
$$
    \nu K_W(E^c)\le e^{D/m}-1+\Pr\{c_{d_0}>R_0\}.
$$
左边正是 $\epsilon_W$，因为 $K_W$ 是正交投影。用[条件输运 (1)](step.md#结论)，$D_W(\nu)\le D$，得到 (2)。$j$ 不依赖 $W$，因此取遍任意坐标子空间也成立。

举例来说，若 $\log(e+D)=O(\sqrt{\log(en)})$ 且 $R\ge n^\kappa$，$\kappa>0$ 固定，先取 $m=\lceil n^\zeta\rceil$，$\zeta>0$ 充分小，再取 $H=e^{-C_0\sqrt{\log(e/d_0)\log(en)}}$，$L=C_0\log(en)$。对任意固定 $\alpha>0$，在 $M_i\le H^\alpha$ 的点 (2) 末项可按每点 $n^{-2}$ 计，取 $C_0$ 充分大、$\zeta$ 随后缩小即可。因而若
$$
   \max_W E_{\nu}\#\{i\in S:M_i(t_W,H)>H^\alpha\}
                                             \le n^{\kappa/2},
 \tag{3}
$$
则 $\max_W\epsilon_W\le C n^{-\zeta}$。只在有限套坐标 $W$ 上要求这个条件，就在对应套坐标上得到结论。尚不能把未倾斜真表上的一次矩直接当作 (3)。

## 共同转动和保留块

固定适应 $P$ 的一套坐标。只需单轴 $Q$ 的 $N-2$ 种取法，令 $\epsilon$ 为相应 $\epsilon_W$ 的最大值。取 $U$ 为任意一份共同正交变换，则
$$
       \|\nu-U_*\nu\|_{\rm TV}\le C_N\epsilon .
 \tag{4}
$$
确实 $\|\nu-\nu K_W\|_{\rm TV}=\epsilon_W$，因为密度 $\mathbf1_E/p$ 被投影至 $K_W\mathbf1_E/p$，积分正部即可。$\nu K_W$ 在激活的三维块内对共同转动不变，且 $\nu$ 在 $P,P^\perp$ 内部各自严格不变。用有限个坐标平面转动和反射分解 $U$，逐步三角不等式即得。这里总变差按事件差的上确界。

记 $\overline f(s)=\int\mathbf1_E(U s)\,dU$，是整张 Gram 表 $(s_i\cdot s_j)_{i,j\in S}$ 的函数，因两张相同 Gram 表之间有共同正交变换。由 (4) 及 Fubini，
$$
                \mu(E\triangle\{\overline f>1/2\})
                                      \le C_N p\epsilon .
$$
因此只有几乎可以从旋转不变量读出的异常才未被一次更新检出。特别是每个单点自旋在 $\nu$ 下的律都与均匀球面相差至多 $C_N\epsilon$。此外，每个 $W$ 都有一份只读 $\Pi_{W^\perp}s$ 的事件 $E_W$，取 $K_W\mathbf1_E>1/2$ 即可，使
$$
                   \mu(E\triangle E_W)\le 2p\epsilon_W .
$$
因 $K_W$ 应用于平面半径事件后只读 $t_W$，$E_W$ 也只用这一份长度表。特别当 $N=5$ 并激活四根轴时，任意预选的一根互补轴的绝对值全表都可单独作判别，只需对应 $\epsilon_W$ 小。
