# 内区真空比较与整批荷的切缝稳定区间

在[自由侧壁的实际传递核](proof.md)上，设原始临界柱刚度为 $T=\mathcal T_R(\beta_\chi)$，$L=2R+2$。允许把任意边按时间平移不变地减弱到 $0<J_e\le\beta_\chi$。$K,\lambda_p,E_p,\psi_p$ 取减弱后算子、扇区首特征值、相对能量及单位首向量。以下的 $T$ 始终是**未减弱**模型的值。

在临界全空间自由态记 $G(x)=\langle s_0\cdot s_x\rangle$。令 $D_3=\mathbb Z^3$，$D_2$ 为过原点、平行于缝的坐标平面。记
$$
 S_d=\sum_{x\in D_d,\ |x|_\infty\le 32R}G(x),\quad
 B_d=\sum_{x\in D_d,\ |x|_\infty\le 32R}G(x)^2,\quad
 H_d=\max\left\{S_d,\sqrt{R^d B_d/T}\right\}\quad(d=2,3).
$$

$d=3$ 时选取全部边，$d=2$ 时仅选取横跨一条直缝的边。选定边在每个时间步同时乘 $e^{-t}$。则有与 $p,R$ 及所选背景一致的常数 $C$ 使
$$
 \boxed{\quad
 p+T+R E_p(t)\ \le\ e^{C H_d t}\big(p+T+R E_p(0)\big),
 \qquad t\ge0,\quad p\ge1 .\quad}                                      \tag{1}
$$

因此在临界创纪录半径上，对[主文](proof.md)中的 $P_R\asymp T$，可同时将所有边乘 $e^{-u/H_3}$，再将一条缝上的边乘 $e^{-v/H_2}$。任意固定 $A<\infty$ 有
$$
 \sup_{0\le u,v\le A}\max_{1\le p\le P_R}\frac{R E_p(u,v)}{p}
 \le C_A .                                                               \tag{2}
$$
这里先取 $p=P_R$，再用能量整数凸性。特别地，[主文的必要相遇界与折返界](proof.md)在这一整个新窗口仍然成立。

[临界红外界](../infrared/scale.md)给 $S_2\le C R$、$B_2\le C\log(2R)$。故切缝的对数幅度至少可以取到
$$
 \frac{c}{R}\min\left(1,\sqrt{\frac{T}{B_2}}\right).
$$
这把[多荷开迹估计](trajectory.md)中整批荷的 $1/(R\sqrt{\log(2R)B_2})$ 至少放大了 $c\sqrt{\log(2R)}$ 倍，使用了 $T\ge c_*>0$。当 $T\gtrsim B_2$ 时全荷窗口达到 $1/R$。在 $d=3$ 时 $S_3^2\le C R^3B_3$，(2) 也不缩小温度窗口。以下给出证明。

## 带荷端点与中段真空


在 $[-L,R+L]\times B_R$ 上取内区 $I=[0,R]\times B_R$ 和两端 $A_-,A_+$，后两者分别是时间 $-L,R+L$ 两整层。令 $\nu$ 是此有限柱自由态，两端层内边各计半，写 $A=A_-\cup A_+$。若 $F\ge0$ 只依赖 $I$ 的角变量，且有绝对可和的非负 Fourier 系数，则对任意两端角构形 $b$，
$$
 \mathbb E_\nu(F\mid b)\le \mathbb E_\nu(F\mid \mathbf0)
 \le e^{C T}\mathbb E_\nu F.                                                \tag{3}
$$

第一步由[任意角度与全对齐比较 (3)](../ising-ii/annulus/twist.md)逐项应用于固定两端的模型。第二步用 Bayes 公式。令 $p_A$ 为两端的密度，$s$ 为内区构形。对端角零点的积 Fejér 核逐项用同一比较，再用条件密度连续性，得
$$
 \frac{p_A(\mathbf0\mid s)}{p_A(\mathbf0)}
 \le\frac{p_A(\mathbf0\mid I=\mathbf0)}{p_A(\mathbf0)}
 \le\frac{p_A(\mathbf0\mid I=\mathbf0)}{p_A(\mathbf0\mid I=\boldsymbol{\pi/2})}.
$$
最后一步是[正交钉扎的负比较 (7)](../ising-ii/annulus/twist.md)，以及 $I$ 的全零与全 $\pi/2$ 两种密度相等。分母条件中的 $\boldsymbol{\pi/2}$ 指所有内区角都为 $\pi/2$。给定内区后两侧独立，右端分式为两个长度 $L$ 的柱体角比的乘积，内区的额外层权均已消去。每个角比对数由[角零点比较](../lee/phase/angle.md)至多为相应曲率的 $2\log2$ 倍，后者由[相位单调性](../lee/phase/rayleigh.md)至多是 $T$。这给出 (3)。这里没有对任意非对齐构形直接声称逐点密度比界。

令 $N=2L+R$。在两份同参数的柱子上，取非负且有绝对可和非负 Fourier 系数的共同内区观测 $F$。令 $\langle F\rangle_{p,0}$ 表示传递中插入 $F$，两端均夹 $\psi_p\otimes\psi_0$，除以 $(\lambda_p\lambda_0)^N$。此读数可由有限端点荷插入后送两侧延伸长度至无穷获得，未对实角配置宣称其为概率。对两个副本同时用 (3) 的证明，先全对齐，再用两个条件密度比，得
$$
 \big|\langle F\rangle_{p,0}\big|\le
       e^{C T+N E_p}\,\mathbb E_{\nu\otimes\nu} F.                           \tag{4}
$$
确实，取两端向量逐点模，固定外端后对中段套用条件上界。剩余核为 $K^N\otimes K^N$，两端取模后仍为单位向量，故积分至多 $\lambda_0^{2N}$。由于 $N\le9R$，损失只含 $T$ 和 $R E_p$。

## 真空中的交叉耦合

令 $F_d$ 为选定边中两个端点都在 $I$ 的部分。写 $h_{XY}=J_{XY}\mathbf1_{\{X,Y\}\in F_d}/2$，按两方向组成实对称矩阵 $h$。定义
$$
 F(a)=\exp\left[a\sum_{X,Y}h_{XY}
              (z_X\bar z'_Y+\bar z_X z'_Y)\right],\quad z_X=e^{i\theta_X}.
$$
$a\ge0$ 时满足 (4) 的条件。令 $G_0$ 为 $\nu$ 下在 $F_d$ 端点集上的点积矩阵。写 $M=G_0^{1/2}hG_0^{1/2}$，则
$$
 \mathbb E_{\nu\otimes\nu}F(a)
 \le \det(1-a^2 M^2)^{-1}
 \le \exp(C a^2 R^d B_d)\qquad(0\le a\le c/S_d).                         \tag{5}
$$
第一步是逐项对两副本分别应用[有标签的复 Wick 界 (2)](../loop/overlap.md)，以独立圆对称复高斯向量代替两份自旋，其协方差为 $G_0$。对 $M$ 正交对角化后，每个特征值 $\sigma$ 只需积分两个方差一的标准圆复高斯变量 $Z,W$ 上的 $\exp(2a\sigma\Re(Z\bar W))$。先积分 $W$ 得 $\exp(a^2\sigma^2|Z|^2)$，再积分 $Z$ 得 $(1-a^2\sigma^2)^{-1}$。

自由边界增边给 $0\le G_0(X,Y)\le G(X-Y)$。端点集的大小至多 $C R^d$，在缝情形它包含于两个相邻的平行平面。用[坐标压缩比较](../infrared/scale.md)将相邻平面压回同一平面，得每行的和及平方和分别至多 $C S_d,C B_d$。因 $h$ 的行和一致有界，$\|M\|\le C S_d$，并且
$$
 \operatorname{Tr} M^2=\operatorname{Tr}(G_0 h G_0 h)
   \le \|G_0 h\|_{\rm HS}^2\le C\operatorname{Tr} G_0^2\le C R^d B_d.
$$
在 $a\|M\|\le1/2$ 时对行列式取对数，即得 (5)。

## 标记与能量微分

按[多荷轨道标记 (7)](trajectory.md)，在有限延长柱的荷 $p,0$ 双流上，把蓝流反向，均匀配对，令 $L_{F_d}$ 为所有贯穿开迹在 $F_d$ 中经过的副本总数。在每条开迹上任取偶数个标记，逐对翻转其间差方向，即得到 $F(a)$ 的非负展开中的项。保留无向配对可还原各贯穿开迹的原方向，故给出保权单射。若某条迹经过 $l$ 个可标记副本，它的总标记权为 $((1+a)^l+(1-a)^l)/2$。因此固定 $R,p$ 先送两侧延长长度 $n\to\infty$，由 (4)、(5) 有
$$
 2^{-p}\limsup_{n\to\infty}\mathbb E_{p,0;n}(1+a)^{L_{F_d}}
 \le \langle F(a)\rangle_{p,0}
 \le \exp(C[T+R E_p+a^2 R^d B_d]),\qquad 0\le a\le c/S_d.
$$
取 $a=c/H_d$ 并用 $H_d\ge S_d\ge1$，得到
$$
 \limsup_{n\to\infty}\log\mathbb E_{p,0;n}
       \exp(c' L_{F_d}/H_d)\le C(p+T+R E_p).                              \tag{6}
$$

给定合并重数，原方向及差方向独立同律，故一个副本红蓝计数差的条件均值为定向均值的平方，非负且不超过副本位于贯穿迹的条件概率。与[开迹能量响应](trajectory.md)相同，局部计数差的期望在长柱极限是该边对基态对数特征值差的对数耦合导数。$F_d$ 包含每类所选边至少 $R$ 步，因此 Jensen 和 (6) 给
$$
 0\le R\partial_t E_p\le
 \limsup_{n\to\infty}\mathbb E_{p,0;n} L_{F_d}
 \le C H_d(p+T+R E_p).
$$
这里 $t$ 是减弱所选边的对数幅度，$T,H_d$ 只取原临界数据，沿整段减弱过程不变。积分得 (1)。

这项改进利用了大荷与刚度同阶，可以承担固定端角比较中 $O(T)$ 的代价。临界性进入 $S_d,B_d$ 的量级及 $T$ 的全尺度下界。由于 $H_2$ 仍可能随 $R$ 发散，这条比较尚未实现完全切断，也未排除近线性能谱。
