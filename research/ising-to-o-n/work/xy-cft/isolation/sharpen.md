# 白噪声似然的全部槽只付对数幂

**研究推导，待复核。** 把[单方向对数微分](logarithm.md)改为全导数张量的 Hilbert–Schmidt 范数。高斯平滑的号似然具有按总次数增长的矩界，而高斯卷积后的分部积分使张量阶数可以直接插值。对一张任意秩表，所得常数只看后验重叠矩，不随观测维数增长。

## 二阶插值

在有限维欧氏空间上设 $\mu$ 是严格正光滑密度，$I$ 为指定的一组正交坐标。只要求
$$
                    \nabla_I^2\log\mu\ \ge -\mathrm{Id}_I .
$$
这一条件对给定其余坐标后 $I$ 的律为标准高斯平移混合时自动成立，因为左边加单位阵等于信号的条件协方差。对任意有限维 Hilbert 值光滑函数 $f$，设
$$
          B_j=\|\nabla_I^j f\|_{L^2(\mu;\mathrm{HS})}.
$$
以下各阶均有限。则对于 $1\le j\le n$，
$$
      \boxed{\quad
          B_j\le B_0\left(n+(M_n/B_0)^{2/n}\right)^{j/2},
               \qquad M_n=\max_{0\le k\le n}B_k,\qquad B_0>0 .
            \quad}                                                 \tag{1}
$$

令 $\delta_{\mu,I}$ 是 $\nabla_I$ 关于 $\mu$ 的伴随。对紧支光滑向量场 $V$，
$$
 \begin{aligned}
       \|\delta_{\mu,I}V\|_2^2
        &=\int\big(\textstyle\sum_{i,l\in I}\partial_i V_l\partial_l V_i
                          -\langle V,\nabla_I^2\log\mu\, V\rangle\big)\,d\mu\\
        &\le\|\nabla_I V\|_2^2+\|V\|_2^2 .
 \end{aligned}
$$

首式直接交换 $\partial_i$ 与 $-\partial_l-\partial_l\log\mu$。对张量的一个槽使用再对余下槽求和，故分部积分和 Cauchy 给
$$
             B_k^2\le B_{k-1}\sqrt{B_k^2+B_{k+1}^2},
                                      \qquad 1\le k<n .
$$
一般情形先对 $f$ 作大球截断，在有限个阶数上同时逼近。当 $B_{k-1},B_k>0$ 时置 $a_k=B_k/B_{k-1}$，则
$a_{k+1}^2\ge a_k^2-1$。写 $R=(M_n/B_0)^{1/n}$。若 (1) 在第 $j$ 步首次违反，则 $a_j^2>n+R^2$，其后的比值全都大于 $R$。故 $B_n>B_0 R^n$，矛盾。若某阶为零则更高阶也为零，推理不变。

## 后验矩给出的阶数代价

令 $Y_I=X+Z_I$，$Z_I$ 为独立标准高斯，给定表上其余全部资料后仍独立于 $X$。给定全表 $Y$ 后取两份条件独立样本 $X,X'$。设对每个 $r\ge1$
$$
               \|X\cdot X'\|_r\le (C U r)^C,\qquad U\ge1 ,
                                                                    \tag{2}
$$
矩是在实际报告及两份抽样上计算。这里允许 $I$ 内有任意多个实坐标。以下假设密度光滑，若只在 $I$ 内光滑，则在其余坐标的条件下分部积分，再对这些坐标积分，(1) 同样成立。

例子是[两份后验的换权 (1)](../concentration/replica.md#结论)中的非高斯伸缩协变自由 XY，$1<2\Delta<3/2$。在任一半径 $m$ 的盒内用有界强度读任意正交白噪声子表，取 $U=C(1+m)^3$ 即可，**不需要柱曲率上界**。确实取两独立先验下同一组信号的内积，[无界支撑上的磁矩 (4)](../concentration/replica.md#无界支撑上的严格磁矩)给 $r$ 阶范数至多 $C U^2(1+r)$。再用该文的后验换权只需将 $r$ 换成 $2r+CU^C$。允许 $I$ 为子表而给出其余报告，或先作任意确定正交压缩及标准高斯降幅。

记 $\phi_I$ 为标准高斯密度，$p$ 为 $Y$ 的密度，$S_k^p=(\phi_I/p)\nabla_I^k(p/\phi_I)$，$S_0^p=1$。由高斯核 $S_k^p=\mathbb E[X^{\otimes k}\mid Y]$。因而
$$
        |S_k^p|_{\rm HS}^2=\mathbb E[(X\cdot X')^k\mid Y],
         \qquad \big\||S_k^p|_{\rm HS}\big\|_r
                          \le (C U k r)^{Ck},\qquad k\ge1,\ r\ge2 .
                                                                    \tag{3}
$$
以下以 (3) 为实际假设。给第二份 $q$ 也满足 (3)，取
$\mu=(p+q)/2$，$\ell=(q-p)/(q+p)$。以 $\nabla_I^k(q/\phi_I\pm p/\phi_I)$ 乘 $\phi_I/(p+q)$，按权 $q/(p+q)$ 与 $p/(p+q)$ 作 Jensen，所得张量在 $\mu$ 下仍满足 (3)。因此对任何固定多项式 $f$，
$$
          \big\||\nabla_I^j f(\ell)|_{\rm HS}\big\|_{r,\mu}
                         \le (C_f U j r)^{C_f j},
                \qquad j\ge1,\ r\ge2 .                              \tag{4}
$$
商法则逐项给 $j^{O(j)}$ 个张量积，总次数为 $j$，用至多 $j$ 次的 Hölder。Hilbert–Schmidt 范数对张量积直接相乘。

若 $H(p,q)\le d\le1$，则 $\|\ell\|_{2,\mu}\le d$。取 $n=\lceil 1+j+\log(1/d)\rceil$，在 (1) 以 $f(\ell)-f(0)$ 为输入，(4) 供给 $M_n$。得
$$
        \boxed{\quad
            \big\||\nabla_I^j f(\ell)|_{\rm HS}\big\|_{2,\mu}
                 \le C_{f,j}\,d\,[U(1+\log(1/d))]^{C_{f,j}} .
               \quad}                                               \tag{5}
$$
在 (1) 右边可把 $B_0$ 换成给定上界，因该式对 $B_0$ 非减。同理，对任意两个已知满足 (4) 的张量值函数之差，若原差二阶至多 $d$，则 (5) 仍成立。

## 每一场自己的整体与短表

将资料分为 $I,B,C$，给一份报告律 $p$，置
$$
           \widehat p=p_{I B}\,p_{C\mid B},\qquad
                H(p,\widehat p)\le e\le1 .
$$
假设 $p,p_{IB}$ 对 $I$ 槽都满足 (3)。给定 $B,C$ 后，$\widehat p$ 在 $I$ 上也是高斯平移混合，$S_k^{\widehat p}=S_k^{p_{IB}}$。所以可将 (5) 用于
$\ell=(p-\widehat p)/(p+\widehat p)$。有
$$
 \boxed{\quad
     \big\||\nabla_I\log p-\nabla_I\log p_{IB}|\big\|_{2,p}
                 \le C e\,[U(1+\log(1/e))]^C .
       \quad}                                                       \tag{6}
$$
事实上在 $|\ell|\le1/2$ 上直接由
$2\nabla_I\ell=(1-\ell^2)(\nabla_I\log p-\nabla_I\log p_{IB})$。
余集在 $p$ 下概率 $O(e^2)$。两个得分中的 $-Y_I$ 精确相消，剩下 $S_1^p-S_1^{p_{IB}}$。后者各在真实边缘上有 (3)，故取 $r=4+2\log(1/e)$ 阶用 Hölder 即够。没有使用两场的交叉矩。

若读完整表，可先在各份资料上取递增有限投影。(3) 中每个固定槽的张量分量由后验鞅收敛传递，再由 Fatou 传递全部平方和。对 (5) 可同样逐槽用混合模型下的带号后验矩。对 (6) 如果直接给出整份 $B,C$，只压缩 $I$，则 Hellinger 界按数据处理仍成立，(3) 按同样的矩传递取极限即可。不需要在只减掉 $B$ 中一部分坐标时仍有相同的条件距离界。
