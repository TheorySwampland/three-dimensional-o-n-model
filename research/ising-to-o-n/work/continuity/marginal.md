# 稀疏变分式只需要单点边缘紧性

固定三维最近邻零场球面铁磁，整数 $1\le N<\infty$，$\beta>0$。记 $\mathcal G$ 为平移不变 Gibbs 态集，$\mathcal E$ 为其中平移遍历的态。以下给出[稀疏变分式](quenched.md)及[等长定理](sphere.md)所需的短版本。只用[两步尾不变](tail.md#尾条件均值)和[周期单点多项式高斯支配](../embedding/polynomial.md#周期格反射)，不先证明所有遍历态的反射正性、尾平凡或整个 $\mathcal E$ 的紧性。

## 固定核的二次界

对一个实单点多项式 $W$ 记 $W_x=W(s_x)$。设 $w$ 是格上有限支撑实权，$\sum w=0$。给任意 $\mu\in\mathcal G$ 有
$$
 \mu\left[\left(\sum_x w(x)W_x\right)^2\right]
 \ \le\ C_W\int_{[-\pi,\pi]^3}
             \frac{|\widehat w(p)|^2}{\lambda(p)}\,\frac{dp}{(2\pi)^3},
 \qquad \lambda(p)=2\sum_{j=1}^3(1-\cos p_j).                   \tag{1}
$$
左端指平方的期望。$C_W$ 与 $\mu,w$ 无关。

在边长 $L$ 的偶周期格上以 $\pi_L$ 表示周期律，$T$ 表示由 $w$ 给出的卷积，$Z=T W$。如[两个盒平均](quenched.md#两个盒平均)，$B=C'_W T\mathcal L^{-1}T^{\mathsf T}$ 给全部线性组合的次高斯界，$\mathcal L$ 为正的周期 Laplace 算子，在常量上把逆置零。因为 $w$ 固定且和为零，$\|B\|$ 一致有界。取固定 $t>0$ 使 $2t\|B\|\le1/2$，高斯积分给
$$
             \log\pi_L(e^{t|Z|^2})\le2t\operatorname{Tr}B .
$$
把 $\mu$ 的 $L$ 盒边缘读成同一组变量的另一律。由有限区域条件律与周期律只差边界作用量，其密度比至多 $e^{C L^2}$。故
$$
       \frac{1}{L^3}\mu(|Z|^2)
         \le \frac{2}{L^3}\operatorname{Tr}B+\frac C{t L}.
$$
左边除去距边界至多固定常数的项后由平移不变性趋于 (1) 左边。右边的周期和趋于积分，商在原点外连续且有界。先送 $L\to\infty$，所以无须 $t$ 对不同核一致。

## 整盒与奇偶类

置 $Q_a=[-a,a]^3\cap\mathbb Z^3$，$u_a=\mathbf1_{Q_a}/|Q_a|$，$v_{a,r}$ 是 $r+2Q_a$ 上的均匀权，$r\in\{0,1\}^3$。写 $U_a=\sum u_a(x)W_x$，$V_{a,r}=\sum v_{a,r}(x)W_x$。任一支在至少 $a^3$ 个不同点上的均匀权 $b$ 都满足
$$
        \int |\widehat b|^2/\lambda\le C/a ,
$$
其中积分用概率 Haar 测度。半径 $1/a$ 内用 $|\widehat b|\le1$ 及三维 $|p|^{-2}$ 的积分，其余用 $C a^2$ 乘 Parseval 的 $\sum b^2$。故在 (1) 取 $u_a-u_k$ 及 $v_{a,r}-u_a$，得到
$$
 \|U_a-U_k\|_{L^2(\mu)}^2+
 \|V_{a,r}-U_a\|_{L^2(\mu)}^2\le C_W/a,\qquad k\ge a\ge1 .        \tag{2}
$$
第二个差只需 $r=0$。记 $P$ 为给定全格尾域的条件期望，$P_{\rm inv}$ 为给定平移不变域的条件期望。对每一坐标应用[尾条件均值](tail.md#尾条件均值)的双份计算，得 $\tau_{2e_j}P W_0=P W_0$。此处平移作用于测试函数，$P$ 与平移对易。故 $P V_{a,0}=P W_0$。又 $U_a\to P_{\rm inv}W_0$ 于 $L^2$，不变函数属于尾域，因为可用局部函数逼近再移至任意固定盒外。因此 (2) 给
$$
                  P W_0=P_{\rm inv}W_0 .                            \tag{3}
$$
多项式一致稠密，故 (3) 对每个连续单点函数成立。没有对多点测试断言 (3)。在[稀疏变分式](quenched.md)下界中，对 $\nu\in\mathcal E$，原单点权的盒外条件均值即趋于常量 $\nu(W_0)$。上界中，对标记趋零后得到的平移不变极限 $\zeta$，同一条件均值与普通盒平均趋于同一随机变量。两处正是需要尾域的地方。


## 单点边缘集合

记 $\rho_\nu$ 为 $\nu$ 的原点自旋分布。则
$$
              \mathcal S=\{\rho_\nu:\nu\in\mathcal E\}
$$
在单点概率测度的弱拓扑下紧。事实上，若 $\nu_j\in\mathcal E$ 且 $\rho_{\nu_j}\to\rho$，取全格弱聚点 $\mu\in\mathcal G$。在 (2) 第一项对 $\nu_j$ 先送 $k\to\infty$，再固定 $a$ 送 $j\to\infty$，得
$$
                  \mu[(U_a-\rho(W))^2]\le C_W/a .
$$
送 $a\to\infty$ 知 $P_{\rm inv}W_0=\rho(W)$ 于 $L^2(\mu)$。作平移遍历分解，几乎处处的分量仍满足 Gibbs 条件律，因为不变域包含于尾域，对可数稠密的一组局部条件测试即可同时条件化。每个多项式的原点均值在几乎所有分量都等于 $\rho(W)$。取有理系数的可数多项式族再用稠密性，得到几乎每个分量的单点边缘都恰为 $\rho$，故 $\rho\in\mathcal S$。单点概率空间紧可度量，证毕。

若只为选择一个这样的分量，亦可取满足 $P_{\rm inv}W_0=\rho(W)$ 的全部 $\mu\in\mathcal G$。对各有理多项式，这个条件由上面每个 $a$ 的闭线性不等式等价刻画，用了 (2) 送 $k\to\infty$。它定义 $\mathcal G$ 的面，因为 $\lim_a\mu[(U_a-\rho(W))^2]=0$ 在凸分解中逐项保持。该非空紧面有极点，极点是平移遍历的。

[稀疏变分式 (1)](quenched.md)中被最大化的表达式只读 $\rho_\nu$，即在 $\mathcal S$ 上最大化连续函数。上界的遍历分解已使每个分量给出 $\mathcal S$ 的一点，故所得积分不超过这个最大值。对[固定磁化坐标](sphere.md#固定一个磁化坐标)的约束与二次惩罚同理，极限点在 $\mathcal S$ 中就可以再选遍历代表。正交旋转保持此集合。球谐正性也只需对所选代表使用。等长分类完成后，连续性用[周期红外上界](periodic.md#从等长到连续)，纯性用[支撑面纯性](resample.md#投影律和尾事件)，空间反射正性再用[对称周期选态](periodic.md)即可。
