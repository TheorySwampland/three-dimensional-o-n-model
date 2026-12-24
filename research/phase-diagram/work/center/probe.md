# 用另一批二值观测估计稀疏记录的有效信息量

**研究推导，待复核。** 取三维偶环面，体积 $V$，平移不变的自旋律为 $\mu$。以下取一族实单点读数 $F$，都在 $[-1,1]$ 内。记 $F_i$ 为第 $i$ 点的平移。假设有共同常数 $C$ 和 $a\ge0$ 使得
$$
 \begin{aligned}
     \log\mu\exp\sum_i v_i F_i
               &\le C\,(v,(-\Delta)^{-1}v)
                         \qquad\left(\sum_i v_i=0\right),\\
     \operatorname{Var}_\mu\left(V^{-1}\sum_i F_i\right)
               &\le a .
 \end{aligned}                                                       \tag{1}
$$
另有一根自旋轴 $Y$。假设对每个 $k\ge1$，该族含有 $Y^k/c_k$，其中 $1\le c_k^2\le C_0^k k!$。允许有限图自旋律及 $a$ 依赖其它参数，下文的常数只读 $C,C_0$。

## 记录

任取下述实验，给定完整自旋表后各次记录独立。

* 每点独立以概率 $p$ 入选，取集合 $S$ 及 $U_i=Y_i+\sigma \xi_i$，$i\in S$。$\xi$ 为标准实高斯，$\sigma$ 为依 $C_0$ 选定的充分大常数。允许 $p=0$。
* 另取有限组二值观测，每组指定一个上述读数 $F^{(j)}$，在每点读出 $B_{ij}\in\{-1,1\}$，条件均值 $\lambda_j F^{(j)}_i$，$|\lambda_j|\le1/2$。

记全部输出为 $\mathcal R$，强度为 $s=p+\sum_j\lambda_j^2$，在 $s=0$ 时按空记录处理。记条件期望 $\widehat F_i=\mathbb E[F_i\mid\mathcal R]$，总期望用 $\mathbb E$。则
$$
 \boxed{\qquad
      \mathbb E|\widehat F_i-\mu F_i|^2
                        \le C_1(\sqrt s + a) .
       \qquad}                                                       \tag{2}
$$
对 $0<r\le1$，取正交投影 $P$，其像垂直于常数列，且 $P(-\Delta)^{-1}P\preceq r^{-2}C_2 I$。还有
$$
 \boxed{\quad
    V^{-1}\mathbb E\|P\widehat F\|^2
           \le C_3 s\,r^{-2}(\sqrt s+r+a).
       \quad}                                                        \tag{3}
$$
$C_3$ 还可依赖 $C_2$。例如 $s=p$ 且 $r\ge\sqrt p$ 时，热力学极限 $a\to0$ 后的每点高频费用是 $O(p/r)$。[只按记录总量付费](../anisotropy/posterior.md#条件均值的短程和长程部分)给出的是 $O(p/r^2)$。这里没有对后验自旋律假设反射正性，也没有要求每点的噪声在 $p\to0$ 时增大。

## 新记录和旧记录的互信息

记 $R(s)$ 为不超过给定强度时，(2) 左边在所有记录和所有指定读数上的上确界。先固定同一张图。不论强度多大都有 $0\le R(s)\le1$。在当前记录之外再独立增加一组二值观测 $B=(B_i)$，条件均值为 $\sqrt\tau F_i$，$0<\tau\le1/4$。当 $s\le1/2$ 时有
$$
       I(\mathcal R;B)\le C_4 V s\, R(s+\tau).                       \tag{4}
$$

按任意确定次序列出旧记录的所有单点输出，每个高斯记录连同是否入选作为一个输出。对一路输出 $A$，记此前的读数为 $\mathcal H$。互信息链式法则中的一项至多为
$$
         I(A;B\mid\mathcal H)\le I(A;B,\mathcal H).
$$
在二值组中，两个 Bernoulli 参数都在 $[1/4,3/4]$。用相对熵的平方差上界，右侧至多为
$$
   C\lambda_j^2 \mathbb E\big[
     (\mathbb E[F^{(j)}_i\mid B,\mathcal H]-\mu F^{(j)}_i)^2\big]
                       \le C\lambda_j^2 R(s+\tau) .
$$
第一步用了给定自旋后的独立性，第二步把条件均值的平方增益放大到看全部记录。

对于高斯记录，入选指标本身独立于 $(B,\mathcal H)$，故只需算入选时的贡献乘 $p$。写 $\phi_\sigma$ 为中心高斯密度，先不计 $p$，新旧输出密度之差为
$$
    \phi_\sigma(x)\sum_{k\ge1}
       \frac{\operatorname{He}_k(x/\sigma)}
                      {\sigma^k k!}\,d_k,\qquad
    d_k=\mathbb E[Y_i^k\mid B,\mathcal H]-\mu Y_i^k ,
$$
其中 $\operatorname{He}_k$ 是概率论规范的 Hermite 多项式。无条件密度由 Jensen 至少为
$\phi_\sigma(x)\exp(-1/(2\sigma^2)+x\mu Y_i/\sigma^2)$。
并且 $\mathbb E d_k^2\le c_k^2 R(s+\tau)$，仍用条件 Jensen，因为只读取 $B,\mathcal H$ 的联合分布时可不区分该点是否入选。

相对熵由两密度的平方差除以无条件密度再积分控制。在所需的加权平方范数中，$\operatorname{He}_k(x/\sigma)$ 的平方积分至多 $C 2^k k!$。事实上配方后只平移了标准实高斯一个模至多 $1/\sigma\le1$ 的数；由 Hermite 平移公式及正交性，平方积分除以 $k!$ 至多为常数乘
$\sum_{l=0}^k \binom{k}{l}/l!\le2^k$。
因此按平方根三角，平均相对熵的平方根至多
$$
                 C\sqrt{R(s+\tau)}
                    \sum_{k\ge1}\left(\frac{\sqrt{2C_0}}\sigma\right)^k .
$$
取 $\sigma\ge 2\sqrt{2C_0}$，级数收敛也说明可以由有限和取极限。恢复 $p$ 并按各输出求和即得 (4)。

## 高频试验与自举

取 $\tau=r^2/4$。对每个 $v$ 在 $P$ 的像中，在新记录自己的无条件律下有
$$
        \log\mathbb E e^{v\cdot B}
            \le \tfrac12\|v\|^2+
                   \log\mu e^{\sqrt\tau\,v\cdot F}
            \le C_5 \|v\|^2 .
$$
首步给定自旋，用二值变量的有界性，末步才用 (1)。给定旧记录的新记录均值是 $\sqrt\tau\,\widehat F$。故熵变分及 (4) 说明
$$
         V^{-1}\mathbb E\|P\widehat F\|^2
             \le C_6\,s r^{-2} R(s+r^2/4) .                         \tag{5}
$$
这里使用的熵只比较新记录的条件律和无条件律。

先取 $P$ 为 $-\Delta$ 的特征值不小于 $r^2$ 的谱投影。其余非零频率的每点平方和用条件 Jensen 和 (1) 的协方差上界，至多为 $C_7 r$，见[壳求和](dilate.md#后验均值)。零频用 $a$。由平移不变性，各点误差相同，故
$$
             R(s)\le C_7 r+a+C_6 s r^{-2}R(s+r^2/4)
                         \qquad(0<s\le1/2).
$$
取充分大的固定常数 $K$，在 $0<s<K^{-2}$ 取 $r=K\sqrt s$。因
$C_6 K^{-2}\sqrt{1+K^2/4}\le1/2$
可满足，逐次把强度乘 $1+K^2/4$，直至超过 $K^{-2}$ 时用一作界，几何求和即得 (2)。对其它投影将 (2) 代回 (5) 证得 (3)；$s>1/2$ 时 (3) 还可直接由有界性放大常数得到。

## 球面单点幂

在[易平面图](leave.md)中，取 $N\ge4$。包含 $X,W,XY$ 和 $Y^k/c_k$ 的族在对前三项作固定倍缩放后满足 (1)，其中 $a=C/(hV)$，$C_0$ 只依赖维数、键强的正紧区间。前三项的梯度界见[酉伸缩](dilate.md)，常数模式由纵横比较和[两点二次谐波](product.md)给出。$Y^k$ 的常数模式用[有场投影](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#有实际场的单符号投影)，因 $-s$ 乘平面外各分量的平方均为凹单点势，只需支付 $k^2/(hV)$。

说明高次幂的常数。用[单层实 Fock 空间](../radial/gradient.md#半整面上任意反对称多项式)，只取 $P_1=Y^k,P_2=1$。产生算子 $Q^*$ 在每个单点特征向量上有
$$
      \|Q^*\psi(v)\|^2
         \le C\,\beta^{-k}\sum_{n\ge0}
                      \frac{\beta^n}{n!}\frac{(n+k)!}{n!}
         \le C'\,(2/\beta)^k k! ,
$$
用了 $\binom{n+k}k\le2^{n+k}$。截断不改上界，湮灭项同样一致有界。故 $c_k^2=C_0^k k!$ 对充分大 $C_0$ 确使梯度高斯支配常数一致。这也允许选定一个共同的 $\sigma$。
