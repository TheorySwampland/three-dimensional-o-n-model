# 高斯与独立稀疏一谐波问询的全阶比较

这里在**任意先验**下比较两个实验对同一平方可积量的预测。一个是逐点高斯，另一个在每个点独立抽 Poisson 次，每次只读一枚固定强度的二值回答。两边精度只相差固定倍数，比较没有随点数累积的误差。不要求两种颜色的正关联。以下为研究推导，待复核。

## 有限表上的精确比较

设 $(s_i)_{i\in I}$ 为任意有限圆自旋表，$F$ 为同一概率空间上的任意实 $L^2$ 变量。允许先给出任意资料 $U$。所有新随机数独立于原实验。比较

* $G_\lambda$ 在每点读 $\sqrt{\lambda_i}s_i+N_i$，噪声独立标准二维高斯。
* $P_p$ 在每点独立取 $M_i\sim\operatorname{Pois}(p_i)$。每次独立均匀选坐标 $k\in\{1,2\}$，以概率 $(1+\alpha\sigma s_i^k)/2$ 回答 $\sigma=\pm1$，$0<\alpha<1$ 固定。给出次数及全部问询的坐标和回答。

记 $\mathcal R(Z)=\mathbb E\operatorname{Var}(F\mid U,Z)$。存在只依赖 $\alpha$ 的 $0<c<1<C$ 及 $p_*>0$，使得在 $0\le p_i\le p_*$ 时
$$
       \boxed{\qquad \mathcal R(G_{Cp})\le\mathcal R(P_p)
                               \le\mathcal R(G_{cp}).\qquad}          \tag{1}
$$
这里 $p$ 可为任意非齐次强度表。也可以在某些位置原有其它任意通道，保持它们不变。结论只比较平方损失，不要求存在把两份报告互相模拟的概率核。

## 单个点的所有谐波

固定其它资料，临时省略其条件记号。以 $s=(\cos\theta,\sin\theta)$ 表当前自旋，$F_0=F-\mathbb EF$。置
$$
           d_k=\mathbb E[F_0 e^{ik\theta}],\qquad
           B(t)=\sum_{k\ge1}\frac{t^k}{k!}|d_k|^2 .
$$
以 $J$ 表本次读数带来的预测平方增益 $\mathbb E|\mathbb E(F_0\mid\text{新报告})|^2$。当 $0\le\lambda,p\le1$ 时有
$$
 \begin{aligned}
         c_0 B(\lambda/3)&\le J_G(\lambda)\le C_0 B(\lambda),\\
         e^{-1}B(\alpha^2 p/4)&\le J_P(p)\le C_1 B(C_2 p).
 \end{aligned}                                                       \tag{2}
$$
第一行的常数绝对，第二行的常数只依赖 $\alpha$。

**高斯报告。** 在标准高斯测度 $\gamma$ 下令
$$
       f(y)=\mathbb E[F_0 e^{\sqrt\lambda y\cdot s}],\qquad
       g(y)=\mathbb E[e^{\sqrt\lambda y\cdot s}].
$$
则 $J_G=e^{-\lambda/2}\int f^2/g\,d\gamma$。由
$|\log g(y)|\le\sqrt\lambda|y|\le |y|^2/4+1$，可把 $J_G$ 夹在常数倍的两份 $\int f^2\,d\gamma_v$ 之间，$\gamma_v$ 的协方差分别为 $vI$，$v=2/3,2$。用独立副本及圆周展开，
$$
  \int f^2\,d\gamma_v
      =e^{v\lambda}\mathbb E[F_0 F'_0 e^{v\lambda s\cdot s'}]
      =2e^{v\lambda}\sum_{k\ge1} I_k(v\lambda)|d_k|^2 .
$$
这里 $I_k(x)$ 为 $e^{x\cos\theta}$ 的第 $k$ 次 Fourier 系数，由级数有
$$
       (x/2)^k/k!\le I_k(x)\le e^{x^2/4}(x/2)^k/k!
                 \qquad (x\ge0).
$$
故得第一行。

**独立问询。** 条件于次数 $m$，将每个回答写成复数 $W=\sigma$ 或 $\mathrm i\sigma$，分别对应第一、第二坐标。给定自旋后均值为 $\alpha e^{i\theta}/2$。因而以 $W_1\cdots W_m$ 作测试，用 Cauchy 得条件增益至少为 $(\alpha^2/4)^m |d_m|^2$。对次数取平均即得下界。

对上界，以独立均匀四字母为参考，给定自旋的联合密度 $L(\theta)$ 是次数至多 $m$ 的三角多项式，且
$$
             (1-\alpha)^m\le L(\theta)\le(1+\alpha)^m.
$$
相对该参考，条件增益为 $|\mathbb E(F_0 L)|^2/\mathbb E L$ 的平均。用系数的 Cauchy 及 Parseval，它至多为
$$
             2\left(\frac{(1+\alpha)^2}{1-\alpha}\right)^m
                                      \sum_{k=1}^m |d_k|^2 .
$$
记括号为 $C_2$。乘 Poisson 权后用
$\sum_{m\ge k} z^m/m!\le e^z z^k/k!$，得到第二行。

因 $B(qt)\le qB(t)$ 对 $q\in[0,1]$ 成立，(2) 给
$J_G(cp)\le J_P(p)\le J_G(Cp)$，上限取 $p_*\le1/C$。把当前点留到最后，给定表内其它点的全部报告，条件先验完全任意，增益比较依然成立。逐点替换即得 (1)。此处两个报告的增益都使用**同一个** $F$，所以系数为绝对值平方。可与[给定振幅后的单调函数比较](../channel/substitution.md)对照。

## 在临界 XY 中的一侧预测

采用[有号屏蔽](../pressure/kernel.md)的二点幂上界、收敛列及极限标度律，$A$ 为内盒真表，$H$ 为有隙中间壳真表。令 $a=1/L$，$c_a=b(a)^2L^3$。在 $H$ 上取等强度 $p=t/c_a$。则 (S) 等价于对所有上述半径组有
$$
 \boxed{\qquad
      \lim_{t\to\infty}\limsup_{a\downarrow0}
        \mathbb E\|\mathcal L(A\mid H)-\mathcal L(A\mid P_{t/c_a})\|_{\rm TV}
              =0 .\qquad}                                           \tag{3}
$$
证明取 $A,H$ 的**独立边缘乘积**为先验，$K$ 为真联合律相对它的密度。令 $F=\sqrt{K(A,H)}$，$U=A$，则 $\|F\|_2=1$。对任一从 $H$ 生成的报告 $Z$，令 $P$ 表给定 $A,Z$ 的条件投影。由[平方根风险 (5)](../pressure/risk.md#四由平方根损失恢复分离核)，
$$
   \mathcal R(Z)\le \|K-PK\|_1
      =2\mathbb E\|\mathcal L(A\mid H)-\mathcal L(A\mid Z)\|_{\rm TV}
        \le 2\sqrt{\mathcal R(Z)}+\mathcal R(Z).
$$
中间的平均可在真实的 $H,Z$ 下取。应用 (1) 并用[高斯单端等价](../pressure/sparse.md)，即得 (3)。没有假设无噪核的一致可积性。只看真假配对硬币的普通风险也服从 (1)，但由该普通风险反推完整核时须另防[稀有大密度](../pressure/risk.md#五只看普通风险时的限制)。

固定 $t$ 时，问询总数的期望为 $t|H|/c_a=O(t/b(a)^2)$。若 $L^3/c_a^2\to0$，例如全列指数 $\Delta<3/4$，出现重复点的概率至多 $|H|t^2/(2c_a^2)=o(1)$。这时可以令每点独立以概率 $1-e^{-t/c_a}$ 读至多一枚原强度的二值回答，不改变 (3)。两种表在同一自旋下只以趋零概率不同，对比给定报告后的条件核，平均变差至多多付常数倍的此概率。

## 只再追加两层

设 $J_n$ 是 $H$ 第一格层，$J_{n-1}$ 是紧邻它的内层。已有 $P_{t/c_a}$ 后，在这两层之间追加[同步 Poisson 字母](letter.md) $W$。已有问询的次数彼此独立，**追加**字母才对同边两端使用同一个次数。则 (S) 等价于
$$
      \lim_{t\to\infty}\limsup_{a\downarrow0}
      \mathbb E\|\mathcal L(A\mid P_{t/c_a},W)
                           -\mathcal L(A\mid P_{t/c_a})\|_{\rm TV}=0 .
                                                                     \tag{4}
$$
给出降级后的相同字母计数 $Z$，则给定 $P_{t/c_a},Z$ 后 $A$ 与 $H$ 条件独立。故 (3) 的总变差至多为 (4) 的总变差，先用该条件独立性再将 $Z$ 换成 $W$ 即可。反向将真壳向内加一层，记作 $H'$。右侧的增量至多为 (3) 中的总变差再加
$$
        \mathbb E\|\mathcal L(A\mid H')-\mathcal L(A\mid H)\|_{\rm TV}.
$$
在 (S) 下这项由[移动一层的强收敛](../pressure/kernel.md#结论)趋零。具体地，两个分离密度分别只读 $J_{n-1}$ 和 $J_n$，在同一个内端及一份独立的全格外样本上都在 $L^1$ 趋于同一连续密度。其差的一阶范数即为显示量的两倍。

最后，读完 $P_{t/c_a}$ 后按任意顺序逐枚揭露追加的 $W$，以 $\mathcal F_j$ 记新一枚之前的全部资料，$i_j$ 为该枚所在点。由[有界跳幅的检验 (1)](letter.md#逐次揭露的能量)，(4) 等价于
$$
     \lim_{t\to\infty}\limsup_{a\downarrow0}\mathbb E\left[
       1\wedge\sum_j
       |\mathbb E(s_{i_j}\mid A,\mathcal F_j)
                      -\mathbb E(s_{i_j}\mid\mathcal F_j)|^2\right]=0 .
$$
这只涉及稀疏一谐波问询后的 $O(L^2)$ 次附加揭露，次数按期望计。尚未得到原格上这一步的消失。
