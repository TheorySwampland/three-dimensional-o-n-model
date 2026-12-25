# 极点附近交替圈的同圈概率和逐圈空间分布

**研究推导，待复核。** 沿用[极点稿](../planes/pressure.md#假设与尺度)的全部假设和记号。取 $N=3,4$，三维方窗有二点平方尾条件，单层磁窗亏损 $d\to0$，取定零点剖面 $F$，令 $\eta=d^{1/4}$。下面的图形只用非负权。新判据给出了两枚竖边标签落在同一条圈上的目标概率。该概率在每个固定的正总量区间上有正底，但尚未证明达到目标。

## 交替圈

对有序竖边位置表 $I=(i_1,\ldots,i_n)$，用[非负链权 (6)](../../../os/vector/cluster.md#振幅单调差与正链权)展开一层的自旋矩
$$
 \mathbb E\prod_{a=1}^n Y_{i_a}^{c_a}
   =\sum_\pi h_I(\pi)\prod_{\{a,b\}\in\pi}\mathbf1_{\{c_a=c_b\}},
 \qquad h_I(\pi)\ge0 .
$$
$n$ 为偶数，$\pi$ 遍历**标签**的完美配对。已把各点缩放吸入 $h_I$。该表示在给定窗的无限体积也存在。每个权以同轴全矩为上界，有限图沿取热力学极限的序列再对可数个表和配对取对角子列即可。无需假设表示唯一。

两份配对 $\pi,\pi'$ 的边交替组成一族圈 $\mathcal C$，两份同边给出长度二的圈。每圈长度 $\ell_C$ 为其标签数。令 $Z=\mathbb E e^W$，取如下概率
$$
 \mathbb P_{\rm loop}(I,\pi,\pi')=
     \frac{h_I(\pi)h_I(\pi') N^{|\mathcal C|}}{Z\,n!}.
$$
这就是展开竖边后对每个圈选色求和，因为沿圈的颜色相同。空表也保留。再给每个圈独立等概率选一个坐标颜色 $c_C$。记
$$
 L_R=\eta^2 n,\qquad X_{j,R}=\eta^2\sum_{C:c_C=j}\ell_C,\qquad
 P_R=\sum_C(\ell_C/n)^2 ,
$$
$n=0$ 时 $P_R=0$。给定圈，$P_R$ 是有放回均匀抽两枚标签的同圈概率。

## 同圈概率的上下界

沿任意使[未归一矩阵测度](../planes/pressure.md#矩阵极限)趋于 $\mu=\mu_*+\rho$ 的子列，可再取子列使 $(L_R,P_R)$ 依分布收敛到 $(L,P)$。以 $\mathbb E_\mu$ 表归一化后取期望，写 $T$ 为该矩阵，$S=\operatorname{tr} T$。有 $L\overset{\rm law}=S>0$ 几乎必然，并且
$$
 \boxed{\quad
 \frac{2}{N+2}-\mathbb E_{\rm loop}[P\mid L=l]
   =\frac{2N}{(N-1)(N+2)}
      \mathbb E_\mu\left[1-\frac{\operatorname{tr}(T^2)}{S^2}
                                \,\middle|\, S=l\right] .
 \quad}                                                          \tag{1}
$$
对几乎处处 $l>0$，有
$$
 \frac{2}{N+2}
 \frac{F(l)}{\mathbb E[F(lB)F(l(1-B))]}
 \ \le\ \mathbb E_{\rm loop}[P\mid L=l]\ \le\ \frac{2}{N+2},
 \qquad B\sim{\rm Beta}(1,(N-2)/2).                                \tag{2}
$$
特别地，下界在任意有界 $l$ 区间上有正底，且与上界只差 $O(l^2)$ 于 $l\downarrow0$。沿初始的、固定 $F$ 的序列，精确压力等价于一个期望取到上界，
$$
 \boxed{\quad
 \frac{\eta^N}{D^N}Z\longrightarrow
       (2\pi)^{-N/2}\int_{\mathbb R^N} F(|u|^2)\,du
 \quad\Longleftrightarrow\quad
 \mathbb E_{\rm loop} P_R\longrightarrow\frac{2}{N+2} .
 \quad}                                                          \tag{3}
$$

**证明。** 对每个有界实向量 $t$，在零附近有
$$
 \mathbb E_{\rm loop}e^{\sum_j t_j X_{j,R}}
     =\mathbb E_W\exp\left\{
                \sum_j\frac{e^{\eta^2t_j}-1}{\eta^2}T_{jj}
                        \right\}.
$$
来自逐色改变竖边强度。右边有一致指数矩，所以极限是 $\mu$ 归一化后的对角元母函数。于是各色量及其和 $L_R$ 联合收敛，$0\le P_R\le1$ 可一并取子列。$S>0$ 由主项和[两块密度 (3)](../planes/pressure.md#两块的联合密度比较)得出。因此空表概率趋零，改用不放回抽样也不改变 (3)。

给定圈，抽到两枚同圈标签时必同色，不同圈时同色概率为 $1/N$。故在 $L_R>0$ 上，
$$
 \mathbb E_{\rm loop}\left[\sum_j X_{j,R}^2/L_R^2
                         \,\middle|\, I,\pi,\pi'\right]
             =\frac1N+\frac{N-1}N P_R .
$$
乘 $L_R$ 的任意有界连续测试后取极限。另一方面，对给定的 $T$，按独立的 Haar 正交矩阵共轭后，对角平方和的均值是 $(S^2+2\operatorname{tr}(T^2))/(N+2)$，直接用单位球面四阶矩即可。由 $\mu$ 的共轭不变性得到 (1)。$T\succeq0$ 保证右边非负，且恰在秩一时内部差为零。结合[额外质量的秩](../planes/pressure.md#额外质量的秩)，每个极限在期望上达到上界当且仅当 $\rho=0$，取子列原理给 (3)。

由 (1)，条件同圈概率等于下式在 $S=l$ 下的条件均值，
$$
     \frac{2}{(N-1)(N+2)}
                  \left(\frac{N\operatorname{tr}(T^2)}{S^2}-1\right).
$$
这在全部矩阵上非负，在 $\mu_*$ 上等于 $2/(N+2)$。令
$w_j(x)=x^{j/2-1}/(2^{j/2}\Gamma(j/2))$。沿 $S$ 的主项密度为 $w_N(l)F(l)$，总测度密度由两块比较至多为
$$
 \int_0^l w_2(x)w_{N-2}(l-x)F(x)F(l-x)\,dx
   =w_N(l)\mathbb E[F(lB)F(l(1-B))].
$$
这给 (2)。$F$ 在每个有限正区间上连续且严格正，靠近零处用[剖面乘积差 (1)](../planes/pressure.md#假设与尺度)即可。

还有一条关于**长圈本身**的推论。取 $0<a<b<\infty$，令 $c_b>0$ 为 (2) 左端在 $0\le l\le b$ 的下确界。给定 $L_R\in[a,b]$，至少有一条长度不小于 $(a c_b/2)\eta^{-2}$ 的圈的概率下极限至少为 $c_b/2$。确实 $P_R\le\max_C\ell_C/n$，而 $L$ 的密度在该区间上严格为正，无边界原子。按任意极限计算条件期望即得。

## 每条长圈的空间位置

设 $|a_i|\le1$ 是任意随窗变动的确定实表，$\bar a=\sum v_i^2 a_i$。有一致界
$$
 \boxed{\quad
   \mathbb E_{\rm loop}\sum_{C\in\mathcal C}
      \left[\eta^2\sum_{p\in C}(a_{i_p}-\bar a)\right]^2
              \ \le\ C_N'\eta^2 .
 \quad}                                                          \tag{4}
$$
常数允许依赖平方尾序列。特别地，对每个固定 $\epsilon>0$，
$$
 \mathbb E_{\rm loop}
   \max_{C:\ell_C\ge\epsilon\eta^{-2}}
       \left|\frac1{\ell_C}\sum_{p\in C}a_{i_p}-\bar a\right|^2
        \ \le\ C_N'\epsilon^{-2}\eta^2 ,
$$
空族最大值定义为零。这包括看完样本以后选择哪条长圈，但表须事先指定。

令 $b_i=a_i-\bar a$。看第一种颜色的总读数
$$
           H=\eta^2\sum_{C:c_C=1}\sum_{p\in C}b_{i_p}.
$$
给定圈以后，$H$ 的方差为 (4) 内部的和乘 $(N-1)/N^2$。另一方面，在第一轴把竖边强度改成 $e^{t\eta^2b_i}$，对配分函数除以 $Z$ 后在零处二次微分，得到
$$
 \mathbb E_{\rm loop} H^2
   =\mathbb E_W\left(\eta^2\sum_i b_iY_i^1{Y'_i}^1\right)^2
     +\eta^4\sum_i b_i^2\mathbb E_W Y_i^1{Y'_i}^1 .
$$
第一项由[空间权重 (1)](../planes/spatial.md#结论)为 $O(\eta^2)$，因为 $\|K^{1/2}\operatorname{diag}(b)v\|\le2$。第二项由跨层二点非负及 $\mathbb E_W\operatorname{tr}T=O(1)$ 同样为 $O(\eta^2)$。所以给定圈的条件方差之均值也有这一上界，得 (4)。

**缺口。** (4) 控制单条长圈的竖边位置分布，不能判定长圈之间如何分配总长度。要由 (3) 消去额外质量，仍须证明同圈概率达到上界。即使做到这一点，得到的也只是单层亏损趋零假设下的精确压力，还需独立的三维压力估计来反驳该假设。

## 每一个固定竖边次数的锐上界

这一侧还有不用取极限的版本，适用于任意有限零场铁磁图和 $N\ge2$，不要求平方尾或亏损趋零。对每个固定的正偶数 $n$，在总长度为 $n$ 的条件下，
$$
 \boxed{\quad
   \mathbb E_{\rm loop}[P_R\mid n]\le
                  \frac{2+2N/n}{N+2}.
 \quad}                                                         \tag{5}
$$
一处单点窗取等。更一般地给出差额恒等式。令 $H=\sum_i Y_i{Y'_i}^{\mathsf T}$，$\operatorname{tr} H=W$，此处单独使用 $H$ 表示矩阵。写
$$
  d_n=1-\frac{\mathbb E[W^{n-2}\operatorname{tr}(H^2)]}
                       {\mathbb E W^n}.
$$
这非负。事实上令 $G=\mathbb E[Y^{\otimes n}]$，$Y$ 拼成空间乘颜色向量。分母为 $\|G\|^2$，上式分数的分子为 $\langle G,\tau G\rangle$，其中 $\tau$ 仅交换前两个标签的**颜色**指标，保留位置指标。因此 $d_n=\|G-\tau G\|^2/(2\|G\|^2)$，一处单点窗有 $d_n=0$。

用 $p_n=\mathbb E_{\rm loop}[(nP_R-1)/(n-1)\mid n]$ 表示无放回同圈概率。固定次数展开 $\mathbb E W^n$ 并要求前两枚标签同色，
$$
 \frac{1+(N-1)p_n}{N}=
 \frac{\mathbb E[W^{n-2}\sum_j H_{jj}^2]}{\mathbb E W^n}.
$$
对右边共轭平均，平方和可换成
$(W^2+2\operatorname{tr}(H^2)+2\|\operatorname{skew}H\|_{\rm F}^2)/(N+2)$，
因为 $\operatorname{tr}((\operatorname{sym}H)^2)=\operatorname{tr}(H^2)+\|\operatorname{skew}H\|_{\rm F}^2$。只旋转一层的 $i,j$ 平面，对保持不变的 $\mathbb E W^n$ 求二阶导数得
$$
 (n-1)\mathbb E[W^{n-2}(H_{ij}-H_{ji})^2]
       =\mathbb E[W^{n-1}(H_{ii}+H_{jj})] .
$$
对 $i<j$ 求和除以二即得反对称项。代回并解出 $p_n$ 给出
$$
 \frac{2+2N/n}{N+2}-\mathbb E_{\rm loop}[P_R\mid n]
    =\frac{2N(n-1)}{(N-1)(N+2)n}\,d_n .
$$
在 (3) 的假设下，$n$ 依概率趋于无穷大，故精确极点还等价于在真实的总次数律下 $\mathbb E_{\rm loop}d_n\to0$，空表令 $d_0=0$。这要求在随机的大次数处交换两枚颜色的相对平方误差趋零。单独控制每个固定的低阶矩不能直接推出这一点。
