# 有方向局部权重下的理想标量

**研究推导，待复核。** 将[恒源下的全高层截断](descent.md)用于没有取反射平均的局部读数。这里仅在一份辅助的实二次比较律上用反射复制，不把实际权重反射。参数同[恒源的记号](packing.md)。取物理边长 $D\in d\mathbb N$ 的立方铺满环面。每盒 $Q$ 取同一有限组固定实光滑窗及其平移，支撑到盒壁的距离有共同正下界，
$$
       u_Q=(T_N(f_{l,Q}))_l,\qquad y_Q=(J_N(v_{m,Q}))_m .
$$
$J$ 为[单位磁通](../current/puncture.md#同一份原格族)。取任意实全局 Lipschitz 函数 $\phi(u,y)$，允许线性增长，例如紧支实热质量和磁通一起加入。取固定 $\delta>0$，令
$$
        e^{\phi_\delta(u,y)}
         =\int e^{\phi(u,z)}
                 \frac{e^{-|y-z|^2/(2\delta^2)}}{(2\pi\delta^2)^{m_0/2}}
                                                           \,dz ,
                                                                    \tag{1}
$$
$m_0$ 是磁通槽数，无磁通时取原式。$\phi_\delta$ 的 Lipschitz 常数不增，$0<\delta\le1$ 时 $\|\phi_\delta-\phi\|_\infty\le C_\phi\delta$。后者用 $z=y+\delta G$ 及标准高斯的 $\mathbb E e^{\pm c\delta|G|}$ 即得。

## 结论

原齐次律乘
$$
            \exp\left\{R H\cdot K+\sum_Q\phi_\delta(u_Q,y_Q)\right\}
$$
再归一，记为 $P_\delta$。每盒可用同一固定有限族中的不同函数。固定 $\delta$、盒和窗以后，对充分大的 $i\le N$ 有
$$
    \boxed{\quad
      P_\delta(|\widetilde Z_i(x)|>\ell_i^2)\le C e^{-c\ell_i^3},
             \qquad E_\delta|\widetilde Z_i(x)|^8\le C\ell_i^{16}.
            \quad}                                                  \tag{2}
$$
高度门槛及常数可依赖 $\delta$、盒与测试，位置、方向和层数不影响。只需共同容许环面，并可要求盒数被预定整数整除。$\widetilde Z$ 为[理想标量](../guard/half.md#实面提升与角字符)。不要求 $H$ 或 $\phi$ 有反射对称性。

## 角律的比较

写 $\mathfrak f$ 为单位动能真面，$y_{m,Q}=(w_{m,Q},\mathfrak f)$。每个 $w_{m,Q}$ 的二阶范数有共同上界。按 (1)，给定各盒的 $z$，归一前的 Maxwell 项变为
$$
       -\tfrac12(\mathfrak f,A\mathfrak f)+(w,\mathfrak f),
       \qquad
       A=I+\delta^{-2}\sum_{m,Q} w_{m,Q}w_{m,Q}^* .
$$
$w$ 包含恒源和各 $z$ 的线性项，允许任意大。径向另乘 $\exp(\sum_Q\phi(u_Q,z_Q))$。令 $A_*$ 在每个盒内把相同二次型的所有八种镜像相加，单位项只取一次。于是 $I\le A\le A_*$，$A_*$ 在任一盒壁的反射下不变。

给定全部模长 $\rho$，记 $\langle\cdot\rangle_{A,w}$ 为其余原格键和闭整数表的归一积分。对任意 $Y=(l,b)+(v,\mathfrak f)$，$l$ 为整数键表、$v$ 为实面表，
$$
    |\langle e^{iY}\rangle_{A,w}|
       \le \langle\cos Y\rangle_{A,0}
       \le \langle\cos Y\rangle_{A_*,0}.                            \tag{3}
$$
第一式是[实倾斜比较 (4)](../guard/charge.md#带振幅的角字符)在固定两份相同模长的版本。写两角为 $B+C,B-C$，两份真面和、差为 $S,D'$。跳跃展开只有同型余弦对，$e^{(w,\mathfrak f_1)}=e^{(w,S)/2}e^{(w,D')/2}$。第一份 $\cos(Y+\alpha)$ 减第二份 $\cos Y$ 的差为负二倍的同型正弦乘积，故积分非正，取最佳 $\alpha$。第二式同样展开，两份二次系数依次为 $A,A_*$，多出
$$
                      \exp\{(S,(A_*-A)D')/4\} .
$$
把 $A_*-A$ 写为正秩一项之和，幂级数每一项皆为同型实乘积乘正系数。绝对值用 $2|ab|\le a^2+b^2$ 吸收，最小二次系数仍至少为单位阵。这正是[一般正定 Maxwell 项的和差比较](../diagonal/quadratic.md#两参数的副本比较)。整跳与同奇偶类的求和不变。

令 $b_*<0$ 为固定充分低的实质量增量。取参照律 $P_*$，质量 $b_*$，Maxwell 矩阵 $A_*$，没有 $w$ 和额外径向权。每份 $\langle\cos Y\rangle_{A_*,0}$ 非负且随各模长不减。非负性也可在 (3) 第一式取 $A=A_*,w=0$。随跳跃系数的单调性由[混合字符证明](../guard/half.md#理想模长的乘积序)的两份正弦差相乘得到，矩阵正定时保持。因此 $P_*$ 的径向边缘有 FKG 格条件。具体地，角对数配分对跳跃系数的一阶导数为余弦均值，二阶混合导数为余弦协方差，均非负。复合 $\rho_x\rho_y$ 后仍有格条件。

在给定 $z$ 的真实律和 $P_*$ 间，角配分比随模长不增。确实用 (3) 取单键余弦，就是各跳跃系数的对数导数不等式。剩余径向因子之比也可取成不增，因为单站平方增量 $\Delta u\ge0$ 引起的附加对数权变化至多 $C_\phi e\epsilon^2\Delta u$，已留的 $\tfrac12(t-b_*)\epsilon^2\Delta u$ 能支付。故径向表受 $P_*$ 的随机序上界控制。按[理想标量的非负系数字符展开](../guard/half.md#理想模长的乘积序)，先在固定模长上用 (3)，再对所得非负递增的模长函数用此序，得
$$
               E_\delta|\widetilde Z_i(x)|^{2p}
                         \le E_*|\widetilde Z_i(x)|^{2p}
                       \qquad (p\text{ 为正整数}).                 \tag{4}
$$
右边不依赖 $z$，故已经恢复了混合。所有实权有限，由固定环面的高斯及四次尾控制。

## 只对参照律用反射

令 $\mathbb P_*$ 为保持 $b_*$ 但将 $A_*$ 改回 $I$ 的原律。$P_*$ 的附加指数非正，归一分母相对 $\mathbb P_*$ 至少 $e^{-C_\delta V}$，由 Jensen 及各 $w_{m,Q}$ 线性读数的二阶矩界。每个二次项在一只 $D$ 盒的严格内部，整个复制表在所有盒壁处反射正。给定所读站选固定大的 $D$ 的整数倍 $D'$ 作新盒边长，盒壁仍在旧盒壁上，使该站在新盒中部，离所有壁至少 $D'/3$。理想标量的原格支撑及其噪声只占直径 $C a_i$。可先将它的幂按噪声积分，作为盒内的非负可测函数。设
$$
        W=\left(\frac{|\widetilde Z_i(x)|^2}
                             {\xi^2\ell_i^4}\right)^p,\qquad
          0<\xi<1,\qquad p=\lfloor c_0\ell_i^3\rfloor .
$$
以 $m'=V/(D')^3$ 记新盒数，对 $P_*$ 用[棋盘复制](../diagonal/guard.md#反射复制)，
$$
   E_* W\le
       \left(E_*\prod_{B'}W_{B'}\right)^{1/m'}
         \le e^{C_\delta(D')^3}
              \left(\mathbb E_*\prod_{B'} W_{B'}\right)^{1/m'}.
$$
最后一项按八种方向分开用 Hölder，同向测点足够分离。选 $D'$ 足够大，$c_0$ 充分小，用[原律的理想混合矩 (10)](../guard/sparse.md#用理想读数返回正半轴)得该根号至多 $1+e^{-c\ell_i^4}$。各复制方向的噪声可独立生成，盒壁及平移取整按共同 $d$ 网格。$D'$ 只固定一次，要求每轴新盒数为偶数。由 (4) 和 Markov 得 (2)，八阶矩用高阶矩幂平均即可。即使 $\delta$ 很小，只增加固定常数及允许的起始高度。

比较所得是**平滑后的**实际倾斜律的逐站界。回到一般 $\phi$ 时只需比较每体积对数配分，(1) 已给出误差 $C_\phi\delta/D^3$。没有用随体积指数增长的密度比传递逐站概率。
