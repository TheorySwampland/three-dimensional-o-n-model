# 普通中心若异常，两条共端点的实键必须负相关

取三维最近邻单位球面自旋，$N\ge4$ 有限，$\beta>0$，最大平移不变态磁化长度 $m_*=0$。记 $\pi$ 为[唯一平移不变态](../continuity/sphere.md)，$\eta$ 为普通零场自由立方盒 $Q_L=[-L,L]^3$ 在精确中心沿一列半径的局部极限。本页沿该列取极限。记 $C_{ij}=s_i\cdot s_j$。

## 结论

假设 $\eta\ne\pi$。任给有限内区 $A$，可选以下固定数据。

* 在 $A$ 的一阶邻域内恒为一、全格除有限点外恒为一的 $p\in(0,1]^{\mathbb Z^3}$。
* 一个根 $j$ 及其一个最近邻 $i$，二者均在 $A$ 以外。
* 常数 $\delta>0$。

以 $J_{xy}=\beta p_x p_y$ 为最近邻键强，在 $Q_L$ 自由盒中，**只加从 $j$ 到远处的等强星边**，其指数为
$$
 t\sum_{x\in D_L} C_{jx},\qquad
 D_L=Q_L\setminus Q_{r_L},\qquad
 r_L\to\infty,\qquad r_L^3\log L/L\to0.
$$
场仍为零。记此律为 $\langle\cdot\rangle_t$，令
$$
 H_{kx}(t)=\operatorname{Cov}_t(C_{jk},C_{jx}),\qquad
 K_{kx}(t)=\frac{\langle C_{kx}-C_{jk}C_{jx}\rangle_t}{N-1},
 \qquad a_L=1000(12\beta+1)\log L/L .
$$
则对所有充分大的 $L$，
$$
 \int_0^{a_L}\sum_{x\in D_L} H_{ix}(t)\,dt\le-\delta.                  \tag{1}
$$
存在 $L^{-4}\le t\le a_L$ 及 $x\in D_L$ 同时满足
$$
 \boxed{\qquad
 H_{ix}(t)\le-\frac{c}{\log L}
               \left(K_{ix}(t)+\frac{1}{t L^3}\right),\qquad
 K_{ix}(t)\ge |H_{ix}(t)| .
 \qquad}                                                               \tag{2}
$$
$c>0$ 与 $L$ 无关。故绝对负量至少 $c'/(L^2\log^2 L)$。若只要求绝对负量，直接由 (1) 可改成 $c''/(L^2\log L)$。这两项乘积读数分别是格上的原有键与新星边，公共端点就是格点 $j$，没有辅助点。

还有一个对整组近邻求和的版本。置 $b_k=J_{jk}$ 于 $k\sim j$，其它点为零。可在相同的 $p,j$ 上把 (1) 和 (2) 的 $H_{ix},K_{ix}$ 同时换成 $\sum_k b_k H_{kx},\sum_k b_k K_{kx}$，改变正常数即可。此时读取的是旧星与新星两个完整的径向响应，近处六条键不必逐条控制。

## 选取有限削弱

对有限削弱 $p$ 记
$$
 W(p)=\exp\left[\beta\sum_{xy}(p_xp_y-1)C_{xy}\right],\qquad
 \lambda_p=\frac{W(p)\lambda}{\lambda(W(p))},\qquad
 L(p)=\frac{\eta(W(p))}{\pi(W(p))}.
$$
由[削弱配分比的精确下确界](../lee/mass.md#精确公式)，可在 $A$ 的一阶邻域以外取有限非负向量 $d$，使 $L(e^{-d})<1$。沿 $p(s)=e^{-sd}$ 求导，
$$
 -\log L(e^{-d})
  =\int_0^1\sum_j d_j
       \sum_{k\sim j}\beta p_j(s)p_k(s)
       \big[\eta_{p(s)}(C_{jk})-\pi_{p(s)}(C_{jk})\big] \,ds .
$$
故可取 $s\in(0,1)$ 与 $d_j>0$ 使内和严格正，取 $p=p(s)$。又可取其中一个邻点 $i$ 使
$$
                \eta_p(C_{ji})-\pi_p(C_{ji})>0 .                       \tag{3}
$$
严格性允许把最终的有限个 $p$ 全改成有理数。也可按点逐个削弱，每步只改一个点的 $p_j$，用望远镜和同样的导数选出该步。

## 星根的条件化

取两条内部正交轴 $X,Y$。给定 $s_j=e_X$，余图在 $Q_L\setminus\{j\}$ 上的律有非负同向场
$$
                       b+t\mathbf1_{D_L}.
$$
因整体正交对称，任何点积读数都可在此条件下计算。特别 $H_{kx}$ 就是纵向分量 $X_k,X_x$ 的协方差，而 $K_{kx}$ 就是横向二点 $\langle Y_kY_x\rangle$，后者的公式来自保持首轴的共同正交对称。由[协方差支配](../ising-ii/lorentz.md#任意分量数的协方差支配)和整体旋转，
$$
 |H_{kx}|\le K_{kx},\qquad
 t\sum_{x\in D_L}K_{kx}\le
 \sum_x(b_x+t\mathbf1_{D_L}(x))K_{kx}=\langle C_{jk}\rangle_t\le1 .  \tag{4}
$$

在 $t=a_L$，对固定 $k\sim j$ 有
$$
                  \langle C_{jk}\rangle_{a_L}\longrightarrow
                                       \pi_p(C_{jk}).                 \tag{5}
$$
为核对这一点，先取原强度全盒上的均匀正场 $a_L$。其局部极限是 $\pi$，见[正场去边估计](../embedding/association/center.md#从纵向试验恢复局部律)。删去 $Q_{r_L}$ 上的场，指数变化一致为 $o(1)$。再按 $W(p)$ 重权，得到局部极限 $\pi_p$。最后固定 $s_j=e_X$ 也只需一次连续局部重权。具体地，令 $B=\sum_{k\sim j}b_k s_k$，$\Phi(B)=\int e^{z\cdot B}\,d\omega(z)$，$\omega$ 为归一球面测度。因点 $j$ 没有外场，先将其积分，再给其余点乘以 $e^{e_X\cdot B}/\Phi(B)$ 并归一，正是所需固定条件。极限 $\pi_p$ 仍有共同旋转不变性，故其条件均值等于未固定时的点积均值，得到 (5)。

在 $t=0$，相应极限是 $\eta_p(C_{jk})$。对 $\langle C_{jk}\rangle_t$ 求导恰得 $\sum_{x\in D_L}H_{kx}(t)$。用 (3) 即得 (1)，用上节的正内和即得整组版本。

## 有量级的负值

由 (4) 每项绝对值至多一，删去 $t\le L^{-4}$ 仅损失 $O(L^{-1})$。在其余区间有
$$
 \int_{L^{-4}}^{a_L}\sum_{x\in D_L}
       \left(K_{ix}(t)+\frac1{t L^3}\right)dt\le C\log L .
$$
与 (1) 比较，取 $c$ 充分小即得 (2)。整组版本用 $\sum b_k\le6\beta$ 同理。

因此，要证明一般分量数的普通自由中心收敛，只需对上述有限削弱、远处同强星边，在整组版本排除 (1) 中固定负量。这一条件比逐项证明所有铁磁图上的二键正关联更窄。本页未排除这种负量。

## 可以留出更大的无星边区

以上全部结论还允许
$$
                  r_L\longrightarrow\infty,\qquad
                  r_L\le c_0 (L^2/\log L)^{1/5} ,                    \tag{6}
$$
其中 $c_0>0$ 充分小，仅依赖 $N,\beta$。这同时给出正场选择的一个无条件估计。以下证 (5) 在 (6) 下仍然成立，省写 $r=r_L,\ a=a_L$。

### 在无限齐次场中挖去内窗

记 $\rho_a$ 为[齐次正场的平移不变态](../continuity/face.md)。它纯且混合，有[整面、半整面及面对角反射正性](../continuity/glue.md)。由[任意块最大相关](../continuity/maximal.md)，
$$
 0\le K_a(k,x)=\rho_a(Y_kY_x)\le\frac{C}{1+|k-x|},\qquad
               \sum_{k,x\in Q_r}K_a(k,x)\le Cr^5 .                    \tag{7}
$$
常数与 $a$ 无关。非负性可用周期近似上的横向符号条件得到。

在 $\rho_a$ 上作前述有限削弱，去掉根 $j$ 的全部邻边，改为在邻点施加 $b$，根本身保留为独立点。记所得律为 $F$，横向核为 $K_F$。则
$$
                   0\le K_F(k,x)\le C_p K_a(k,x).                     \tag{8}
$$
确实，给定除 $Y$ 符号以外的投影，剩下的零场 Ising 耦合只减小，给定投影的两点非负且只减小。投影边缘的密度比则有依赖固定改动的统一上界。先在周期图证明再取局部极限即可。

令 $D$ 为再删去 $Q_r$ 上齐次场 $a$ 的律，密度比记作 $R=dD/dF$。由[半圆压强估计](../ising-ii/semicircle.md#半圆上的最优常数)，
$$
 \|R\|_{L^2(F)}\le C_p \exp(C a^2r^5).                                \tag{9}
$$
为使指数中的常数不依赖有限削弱，先用 $F$ 与 $\rho_a$ 的双侧有界密度比将分子分母换回 $\rho_a$。置 $S=\sum_{Q_r} X_x$，用
$$
 \frac{\rho_a(e^{-2aS})}{\rho_a(e^{-aS})^2}
 \le \rho_a(e^{-2a(S-\rho_a(S))})
 \le \exp\left(2a^2\sum_{k,x\in Q_r}K_a(k,x)\right).
$$
给定前述投影，$R$ 可测，$Y_kY_x$ 的条件均值在 $[0,1]$，故
$$
              K_D(k,x)\le\|R\|_{L^2(F)}\sqrt{K_F(k,x)} .
$$
对任意固定的 $k\ne j$，用[两个不同背景的点态比较](../ising-ii/semicircle.md#两个不同背景的点态比较)，
$$
 \begin{aligned}
 |D(X_k)-F(X_k)|
 &\le a\sum_{x\in Q_r}\sqrt{K_F(k,x)K_D(k,x)}\\
 &\le C_p a\exp(C a^2r^5)\sum_{x\in Q_r}(1+|k-x|)^{-3/4}\\
 &\le C_p a\exp(C a^2r^5)r^{9/4}=o(1).                               \tag{10}
 \end{aligned}
$$
最后一步用 $a r^{9/4}=O(L^{-1/10}(\log L)^{11/20})$、$a^2r^5\le C_\beta c_0^5\log L$。所有有限图不等式对每个固定 $L$ 先经偶周期近似传到 $\rho_a$ 及其有限改动。由 $\rho_a\to\pi$ 和同一删点公式，$F(X_k)\to\pi_p(C_{jk})$。

### 从无限背景切回自由盒

还须比较 $D(X_k)$ 与有限自由星图固定根后的读数。这里不用在自由图上先证明 (7)。对 $D$ 的周期近似以及实际自由图，同时在 $Q_R$ 外第一层作[正场去边](../ising-ii/positive.md#居中局部极限)，$R=\lfloor L/2\rfloor$。两图在 $Q_{R+2}$ 上完全相同。加权旋转中的权取
$$
 f_x=\exp\big(\lambda\min(d_\infty(x,Q_{r+1}), R-r)\big),\qquad
 \lambda=\log(1+a/(2D_0)),\qquad D_0=12\beta+1 .
$$
权差非零的边两端都在齐次正场区，故在[加权旋转式 (1)](../ising-ii/positive.md#加权旋转)中，右侧权差项仍至多为左侧的一半。内区没有负场，舍去其左侧贡献即可。由此壳层上的横向核行和至多 $2a^{-1}e^{-\lambda(R-r-1)}$。后续锁定与补偿完全照原证明，$M=e^{\lambda R/4}$ 时，两图的读数差至多
$$
 C\left[(M+C)R a^{-1/2}e^{-\lambda(R-r-1)/2}+R^2 M^{-1/2}\right]=o(1).
$$
该界对充分大的周期近似一致。先取周期极限，再用 (10)，即证 (5) 的扩大版本。
