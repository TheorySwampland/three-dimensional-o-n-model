# 镜像记录的条件单调性和接缝问题

## 对角信息随条件递减

沿用[两道分离面](screen.md)的模型。$Z,Z'$ 为正时间记录及其关于时间零平面的镜像，$M$ 为任意一组平面自旋。设 $p(z\mid m)$ 是单侧条件密度，$p(z,z'\mid m)$ 是双侧条件密度。定义

$$
L(M)=\mathbb E_{M,Z}\log\frac{p(Z,Z\mid M)}{p(Z\mid M)^2}. \tag{1}
$$

在 (1) 中，第一个 $Z$ 的值也被用作第二个自变量。因给定整平面后的条件独立和反射对称，$L(M)\ge0$。令 $C$ 为和 $M$ 不交的另一组平面自旋。则

$$
\begin{aligned}
 L(M)-L(M,C)
 &=I(C:Z\mid M)\\
 &\quad+\mathbb E_{M,Z}D\big(p(C\mid M,Z)\Vert p(C\mid M,Z,Z'=Z)\big)
 \ge0. \tag{2}
\end{aligned}
$$

证明只需将 $p(z,z\mid m,c)/p(z\mid m,c)^2$ 除以 $p(z,z\mid m)/p(z\mid m)^2$。Bayes 公式给出比值

$$
\frac{p(c\mid m,z,z)}{p(c\mid m,z)}
\frac{p(c\mid m)}{p(c\mid m,z)} .
$$

按真实的 $p(c\mid m,z)$ 对其负对数积分即得 (2)。同一论证适用于任何条件独立于两侧记录的额外随机化，从而擦去 $M$ 的部分信息只能增大 $L$。例如对有限记录随机舍弃一部分并记下舍弃位置，先对给定位置用 (2)。

令 $U_z(m)=\sqrt{p(m,z,z)}$，可直接去掉逆密度，

$$
L(M)\le 2\mathbb E_M\log\int \sqrt{p(z,z\mid M)}\,dz
\le \log\int\Big(\int U_z(m)\,dz\Big)^2dm . \tag{3}
$$

前一个 Jensen 用 $p(z\mid m)$ 作概率，后一个用 $p(m)$ 作概率。也可把 (3) 视为在固定 $m$ 时对单侧预测核 $q(z\mid m)$ 最小化 $\int p(z,z\mid m)/q(z\mid m)\,dz$。

## 删边比较的范围

若参考律 $q$ 在给定 $M$ 时使 $Z,Z'$ 条件独立同分布，则有

$$
L(M)=\mathbb E_{p(M,Z)}\log\frac{p(M,Z,Z)}{q(M,Z,Z)}
       -2D(p_{M,Z}\Vert q_{M,Z})+D(p_M\Vert q_M)
\le\log\sup_{m,z}\frac{p(m,z,z)}{q(m,z,z)} . \tag{4}
$$

当 $q$ 由扩大支撑外删边得到时，[无外场对齐比较](annulus/twist.md)的 (9) 可控制最后一项。困难出在要让 $Z,Z'$ 在给定 $M$ 后独立，割集可能紧贴 $M$ 的边界。先用 (2) 擦除其邻域 $C$，剩余的 $M\setminus C$ 就不再阻断经过 $C$ 的上下层路径。只把割集移向新的边界又会产生同样的近场代价。故 (4) 尚未给出所需尺度一致的上界。

## 保留同一平面记录的第二条路线

下面给出一个更弱的充分条件，消去对任意中间钉扎的逐点比较。设 $X$ 表示平面上除 $M$ 外的全部顶点。把有限盒的 Gibbs 指数分成上下两部分，每部分包含一半的平面内边指数。固定 $M=m,X=x,Z=z$，将上半盒其余顶点积分，得正振幅 $\Psi_z(m,x)$。写

$$
A_z(m)=\left(\int\Psi_z(m,x)^2 dx\right)^{1/2},
\qquad B_z(m)=\int\Psi_z(m,x)dx .
$$

原图 $G$ 有 $p_G(m,z,z)=A_z(m)^2/Z_G$。另作图 $H$，只复制 $X$，两侧各接自己的 $X$ 副本，保留 $M$ 的单份自旋。平面上的边按两半权重分配，若两端都在 $M$ 则仍是原来一条边的总权重。此时 $p_H(m,z,z')=B_z(m)B_{z'}(m)/Z_H$。在 $H$ 的每对 $X$ 副本之间加同强度铁磁边再令强度趋无穷，积分时除去不依赖记录的单边常数，即得到 $G$。

所需的一个充分条件为

$$
\frac{\int dm\left(\int dz\,A_z(m)\right)^2}{\int dm\,A_0(m)^2}
\le
\frac{\int dm\left(\int dz\,B_z(m)\right)^2}{\int dm\,B_0(m)^2}. \tag{5}
$$

其中 $0$ 指全部角为零的记录。若 (5) 成立，(3) 将给出

$$
L(M)\le\log\frac{p_G(Z=0,Z'=0)}{p_H(Z=0,Z'=0)}, \tag{6}
$$

右边的 $p$ 表示密度。式 (6) 可用 [对齐增边比较](annulus/twist.md) (9) 以 $H$ 图上的一项全对齐扭转控制，其一端是 $Z\cup Z'$，另一端是 $X$ 两个副本或任意分离它们的界面。关键在于 $M$ 不在该比值中，$X$ 与 $Z\cup Z'$ 在几何上有厚缓冲。

强于 (5) 的逐对候选为

$$
\frac{\int A_z(m) A_{z'}(m)\,dm}{\int A_0(m)^2\,dm}
\le \frac{\int B_z(m)B_{z'}(m)\,dm}{\int B_0(m)^2\,dm}. \tag{7}
$$

对 $z=z'$，(7) 正是无场增边比较，对所有同向标签均成立。若 $M=\varnothing$，对角式即推出 (7)。对一般 $M$，Cauchy–Schwarz 只会给出右侧分子两范数的乘积，不能替换为内积。**目前 (5) 及一般的 (7) 都没有完整证明。** 这一缺口与全对齐扭转的尺度估计相互独立。
