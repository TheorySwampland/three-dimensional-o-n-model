# 任意侧内读取后的条件开方

下文只对经典联合概率开方。给定两端 $A,H$，令各自的局部通道独立输出 $(U,A'),(V,H')$。其中 $U,V$ 是要先钉扎的记录，$A',H'$ 可以是原来的完整记录，也可以任意粗化、另加噪声或丢弃部分坐标。各空间为标准 Borel。给定 $m=(U,V)$ 后记 $P_m$ 为 $(A',H')$ 的联合概率，$d_m$ 为其与条件边缘乘积的总变差，$S_m$ 为 $\sqrt{P_m}$ 的纯态熵，$e_m=1-\operatorname{Tr}\rho_m^2$，$\rho_m$ 是该纯态的任一侧约化矩阵。

## 原密度迹范数的平均收缩

假设对某些概率参考 $q_A,q_H$，原密度 $dP_{AH}/d(q_A\otimes q_H)$ 的迹范数至多 $T$。给参考概率用同样通道并分别沿 $U,V$ 析取，记参考为 $q_{A'|U},q_{H'|V}$。对几乎所有 $m$，条件律 $P_m$ 相对于这对参考的乘积有密度，记密度的迹范数为 $T_m$。则

$$
 \boxed{\quad
      \mathbb E T_m\le T,\qquad
      (\mathbb E d_m)^2/9\le \mathbb E e_m\le 4\mathbb E d_m,\qquad
      \mathbb E e_m\le\mathbb E S_m\le C\sqrt{T\,\mathbb E d_m}.
 \quad} \tag{1}
$$

令原密度的实奇异展开为 $\sum_i s_i f_i(a)g_i(h)$。对输出取参考下条件期望，将 $f_i,g_i$ 换成 $\widehat f_i(U,A'),\widehat g_i(V,H')$，二次范数各至多一。输出密度仍为这些张量的同一加权和。令 $w(m)$ 为 $P_{UV}$ 对 $q_U\otimes q_V$ 的密度。逐个 $m$ 有

$$
 w(m)T_m\le\sum_i s_i
     \|\widehat f_i(U,\cdot)\|_{L^2(q_{A'|U})}
     \|\widehat g_i(V,\cdot)\|_{L^2(q_{H'|V})}.
$$

按乘积参考积分，每项至多 $s_i$，同时保证几乎处处的迹范数收敛。由[迹类开方](trace.md)及 Cauchy 得到熵上界。设 $\lambda$ 是约化矩阵的最大特征值。与条件边缘的乘积向量比较得 $1-\lambda\le 2d_m$，故 $e_m\le1-\lambda^2\le4d_m$。首 Schmidt 乘积态与原纯态的迹距离为 $\sqrt{1-\lambda}$，测量后总变差不增，用首项的两个边缘过渡即有 $d_m\le3\sqrt{1-\lambda}\le3\sqrt{e_m}$。最后 $1-x\le-\log x$ 给 $e_m\le S_m$。

## 一端的无噪恢复

令 $V$ 为 $H$ 的任意局部读数，$U$ 平凡，保留 $A,H$。设

$$
 R(V)=\mathbb E\|P(A\mid H)-P(A\mid V)\|_{\rm TV}.
$$

因 $A-H-V$ 成链，这就是 (1) 的 $\mathbb E d_m$。还有一个对**不钉扎时**开方熵的估计。记 $S(A:H),S(A:V)$ 为两份经典联合概率开方的纯态熵。若 $R(V)\le1/8$，有

$$
 \boxed{\quad
 |S(A:H)-S(A:V)|
       \le C\sqrt{T R(V)\,[1+\log(T/R(V))]} .\quad} \tag{2}
$$

在同一右侧 $(H,V)$ 上比较真实的 $P(A,H,V)$ 与只按 $V$ 重抽 $A$ 的律。两者的开方均为对应较小空间上的开方向量作单侧等距提升，非零 Schmidt 系数分别不变。两律的总变差恰为 $R(V)$，开方的 Hilbert 空间距离至多 $\sqrt{2R(V)}$。第一份来自 $P(A,H)$ 在右侧追加记录。第二份先由 $P(A,H)$ 生成 $P(A,V)$，再在右侧按真实 $P(H\mid V)$ 补齐。由 (1) 的无钉扎情形，二者都可选到密度迹范数至多 $T$ 的参考。[连续模 (1)](continuity.md)即给 (2)。该推导没有使用开方熵本身在粗化下单调的假设。

在自由 XY 中取[单端几何](../pressure/sparse.md)，$A$ 为真内区，$H$ 为全真壳。若标准柱曲率一致有界，[分隔壳比较](../../ising-ii/compact.md)给固定半径下与格距无关的 $T$。另取二点幂上界 $31/20$ 及一列有标度律的磁场极限。[有号屏蔽 (S)](../pressure/kernel.md)等价于

$$
 \lim_{t\to\infty}\limsup_{a\downarrow0}
       \mathbb E\,[1-\operatorname{Tr}\rho_{V_{a,t}}^2]=0,
 \qquad\text{亦等价于}\qquad
 \lim_{t\to\infty}\limsup_{a\downarrow0}
       \mathbb E S_{V_{a,t}}=0 .                                    \tag{3}
$$

这里 $V_{a,t}$ 可用整壳高斯报告，也可用[每个小格一枚真角](../pressure/sparse.md#二固定精度的移植)。须对所有固定半径组取 (3)。由 (1) 和单端判别得到两条等价，第一条甚至不用曲率界。成立时按 (2) 可在同一次序把 $S(A:V_{a,t})$ 换成 $S(A:H)$。判据本身尚未对临界 XY 证明。

## 有噪侧的 Fisher 能量

[接触面](touch.md)和[整壳](shell.md)的有噪小区 $Y_A$ 可另有一个不要求 $T$ 的结论。令右侧原记录 $D=(Y_B,X)$ 经任意通道生成 $(M,D')$。允许先钉扎 $M$，再把余下的右侧任意粗化到 $D'$。则给定 $M$ 后开方所得的平均熵仍有接触面小区界 $C|A|^{1/4000}$。一般的有界权表下也保留平均的一致谱尾。

确实取右侧真实边缘为参考，左侧用其自身白化的标准高斯参考，记密度为 $f(y,d)$。右侧变换参考不影响左侧的任一分频梯度平方积分。输出密度是 $\widehat f(y,M,D')=\mathbb E[f(y,D)\mid M,D']$，条件期望按右侧真实律取。每个正交投影 $Q$ 有

$$
 \|Q\nabla_y\sqrt{\widehat f}\|^2
       \le \mathbb E[\|Q\nabla_y\sqrt f\|^2\mid M,D'] .
$$

这是对 $\mathbb E[\sqrt f\, Q\nabla_y\sqrt f\mid M,D']$ 用 Cauchy，再除以 $\widehat f$。可先在有限格表上对高斯卷积密度积分微分。右侧参考本身就是输出真实边缘，沿 $M$ 析取后不再有额外归一化。逐级相加即得[分层 Hermite 能量](gaussian.md#hermite-基及谱尾)的同一平均上界。该页的 Gibbs 熵及熵尾证明逐个 $M$ 作，再用 $x\log(1/x)$ 的凹性平均即可。这里是对单侧能量作数据处理，允许忘掉导致钉扎的部分记录。

两种方法都只覆盖侧内通道。若在两端之间额外读一条不由任何单侧原记录生成的带，就不能把它当成上述 $M$。特别地，[开缝](slit.md)中的整片无噪条件记录一般跨过原有的分离区域。
