# 由区域的相对熵转移整个外部的信息

## 一个有限维引理

设 $B$ 为有限维量子系统，$\Phi$ 为 $B$ 到 $A$ 的保迹完全正映射。对 $B$ 上任一密度矩阵 $\rho$，取它的规范纯化，令 $Z_\rho$ 为在输入一侧施加 $\Phi$ 后所得的 $AR$ 态。$R$ 是 $B$ 的共轭空间，$Z_\rho$ 的 $R$ 边缘是 $\bar\rho$。对任意输入参考态 $\sigma$、任意输出参考态 $\tau$ 和任意辅助参考态 $\omega$，有

$$
\boxed{\quad
 D(Z_\rho\Vert\tau\otimes\bar\rho)
 \le 3 D(\rho\Vert\sigma)
 +\widetilde D_2(Z_\sigma\Vert\tau\otimes\omega).
 \quad} \tag{1}
$$

其中 $D$ 是普通量子相对熵，$\widetilde D_p$ 是夹心 Rényi 相对熵。若已取 $\omega=\bar\sigma$，则 (1) 的 $3$ 可换成 $1$。若 $B=A\otimes M$ 且 $\Phi$ 是丢弃 $M$，则左侧为

$$
S(\rho_A)+S(\rho_B)-S(\rho_M)+D(\rho_A\Vert\tau).
$$

前三项恰是 $A$ 对任一纯化中整个外部的互信息。在固定的混合扩张中，$A$ 对扩张系统的互信息也至多为这前三项，因任何扩张都可从纯化的辅助系统经一个通道得到。

这一步可与[周期热迹的局部比较](thermal.md)衔接。真实的外部可以无限大，右侧只要求对 $B$ 上的输入作相对熵比较。第二项允许使用**任意**乘积参考态，不需知道 $Z_\sigma$ 的真实边缘。纯化也可以换成更大空间上的另一纯化，因为两种纯化在支撑上等距。若给定较大空间上的 $\omega$，用把等距像的正交补映到固定态的逆向通道及数据处理即可回到规范纯化。

## 同一辅助参考态的插值

在辅助空间的公式中省略输入的共轭记号。令 $J$ 为 $\Phi$ 的未归一化 Choi 矩阵。则 $J\ge0$、$\operatorname{Tr}_A J=1_R$，且

$$
 Z_\rho=(1\otimes\sqrt\rho)J(1\otimes\sqrt\rho).
$$

先证明对 $p>1$ 的不等式，其中 $q=p/(p-1)$，

$$
 D(Z_\rho\Vert\tau\otimes\rho)
 \le (q-1)D(\rho\Vert\sigma)
 +\widetilde D_p(Z_\sigma\Vert\tau\otimes\sigma). \tag{2}
$$

先设各参考态及输入满秩。取矩阵函数
$$
 F(z)=J^{1/2}\big(\tau^{-z/(2q)}\otimes
               \sigma^{z/(2p)}\rho^{(1-z)/2}\big),
 \qquad \frac1{m(t)}=\frac12-\frac{t}{2q}.
$$

当 $\Re z=0$，由 $\operatorname{Tr}_A J=1_R$ 得 $\|F(z)\|_2=1$。当 $\Re z=1$，由酉不变性得

$$
 \log\|F(z)\|_{2p}=\frac{1}{2q}\widetilde D_p(Z_\sigma\Vert\tau\otimes\sigma).
$$

于是 $\log\|F(t)\|_{m(t)}$ 至多为上式右侧乘 $t$。在零点求右导。$m(0)=2$、$m'(0)=2/q$、$F(0)^*F(0)=Z_\rho$，整理得到

$$
2q\left.\frac d{dt}\log\|F(t)\|_{m(t)}\right|_{0+}
=\operatorname{Tr} Z_\rho\log Z_\rho
-\operatorname{Tr}\Phi(\rho)\log\tau
+(q-1)\operatorname{Tr}\rho\log\sigma
-q\operatorname{Tr}\rho\log\rho .
$$

此式正是 (2) 两个普通相对熵的差。$J$ 可有零特征值，因为 $F(t)$ 的秩恒定，求导中可约定 $0\log0=0$。在 (2) 取 $p=2$ 即得同一辅助参考态的断言。

## 允许任意辅助参考态

再证
$$
 \widetilde D_{4/3}(Z_\sigma\Vert\tau\otimes\sigma)
 \le \widetilde D_2(Z_\sigma\Vert\tau\otimes\omega). \tag{3}
$$

记 $K=\sigma^{1/2}\omega^{-1/2}\sigma^{1/2}$，$P=\sigma^{3/4}K^{-1}\sigma^{3/4}$。则
$$
 \operatorname{Tr}P=\operatorname{Tr}(\sigma^{1/2}\omega^{1/2})\le1,
 \qquad P\#K=\sigma^{3/4}.
$$

$P\#K=P^{1/2}(P^{-1/2}KP^{-1/2})^{1/2}P^{1/2}$ 是矩阵几何平均，第二式由 $\sigma^{3/4} K^{-1} \sigma^{3/4}=P$ 的唯一正解性质得到。定义

$$
 B(z)=P^{1/2}(P^{-1/2} K P^{-1/2})^{z/2},\qquad
 L(z)=J^{1/2}\big(\tau^{-z/4}\otimes B(z)\big).
$$

$B(z)B(z)^*$ 只随实部变化，在实部 $0,1/2,1$ 分别为 $P,\sigma^{3/4},K$。所以 $\Re z=0$ 时 $\|L(z)\|_2\le1$。在 $\Re z=1$ 时，与 $B(z)$ 具有相同左 Gram 矩阵的因子可以互换，特别可换为 $\sigma^{1/2}\omega^{-1/4}$。故 $\log\|L(z)\|_4=\widetilde D_2(Z_\sigma\Vert\tau\otimes\omega)/4$。在中点，可把 $B(1/2)$ 换为 $\sigma^{3/8}$，因此
$$
 \tfrac18\widetilde D_{4/3}(Z_\sigma\Vert\tau\otimes\sigma)
 =\log\|L(1/2)\|_{8/3}
 \le \tfrac18\widetilde D_2(Z_\sigma\Vert\tau\otimes\omega).
$$

这证明 (3)。结合 (2) 得到 (1)。若右侧有限，$\rho$ 支撑包含于 $\sigma$ 的支撑，且 $Z_\sigma$ 支撑包含于 $\tau\otimes\omega$ 的支撑。先把输入限制到 $\sigma$ 的支撑、输出限制到 $\Phi(\sigma)$ 的支撑，用对应投影外送到支撑内固定态的通道处理 $\tau,\omega$。在这两个支撑内参考态满秩。再令 $\rho$ 加入趋零比例的 $\sigma$，以有限维连续性取极限即可。

## 对格点外部的具体归约

设 (1) 中 $B$ 是边长与 $r$ 可比的矩形，$A\subset B$。以[热迹界](thermal.md)的有限周期热态边缘作 $\sigma$。选用的一个纯化是整个有限周期热双态，$R$ 包括原层上 $B$ 的外部和辅助层的全部点。若在这个有限几何中找到乘积参考态满足

$$
 \widetilde D_2(Z_\sigma\Vert\tau_A\otimes\omega_R)\le C ,
$$

则与局部相对熵界合用，便控制了 $A$ 对真正外部的互信息。此推论也可先在有限离散近似上用三个方向的有限热迹证明，再对固定几何取极限。此时上式的右侧须有能通过离散逼近的估计。

尚未解决的是有限几何中**整个** $R$ 同时出现的二阶比较。若仅取与 $A$ 有直条带间隔的一侧，可由矩阵乘积的条带估计处理。把几侧分别估计再简单相加不能控制整个外部，因各侧可有共同编码的信息。
