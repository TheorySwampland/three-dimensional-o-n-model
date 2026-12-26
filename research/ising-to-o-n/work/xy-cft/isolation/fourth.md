# 删位时控制整枚形式的四阶矩

**有限维定理，研究推导待复核。** 接[删位同伦](erase.md)。给一张 $j$ 次交错表，先在同一符号串上把全部系数的模平方相加，再取二阶矩。下面证明这种四阶估计仍只用后验协方差的普通算子范数。结合[中间表的截断](clip.md)后，只需对真实样本检验该范数的尾，允许剔除小概率的符号串及掩膜。

## 结论

取 $r=|S|$，给定潜变量后 $b_i=\pm1$ 独立，均值 $U_i$ 满足 $|U_i|\le a\le1/2$。沿用[该文](erase.md#条件和结果)的 $q_i=b_i/(1+b_iU_i)$、实际协方差 $C_A$ 和删位 $P_i$。对实际的一份 $b_S$，
$$
     x=(w_J(b))_{|J|=j},\qquad F=|x|_{\ell^2},\qquad
     \sigma^*=\max_{|K|=j-1}\|C_{S\setminus K}(b_{S\setminus K})\|_{\rm op}.
$$
每个 $w_J$ 对 $J$ 中位不变。以下 $C_j$ 仅依赖 $j$。存在 $a_j>0$，当 $a\le a_j$ 且 $r a^4\le1$ 时，对 $p=2,4$ 均有
$$
      \boxed{\qquad
         \sum_{i\in S} E|P_iw|_{\ell^2}^p
                   \le r E F^p+C_j E[(1+\sigma^*)F^p] .
           \qquad}                                                 \tag{1}
$$
左边各项按对应的删位边缘取平均，与把所有项放在同一份 $b_S$ 上相加完全一致。式中无需 $dw=0$。二阶版直接用[平均删位 (1)](erase.md#条件和结果)，以下只证四阶版。

## 先平均整个向量

令 $\Pi_i$ 把含 $i$ 的分量置零，其余不变。定义
$$
   y_i=\Pi_i E[x\mid b_{S\setminus i}],\quad z_i=P_iw-y_i,\quad
   D_i=|\partial_i x|,\qquad B_i=|(1-\Pi_i)x|,\qquad
   D^2=\sum_i D_i^2 .
$$
其中 $\partial_i$ 为第 $i$ 位端点差的一半，$P_iw$ 也补入相应零分量。$D_i,B_i$ 均不读 $b_i$。有 $|y_i-x|\le 2D_i+B_i$，且
$$
       \sum_i E|y_i|^4\le r E F^4-c\sum_i E\left[
             F^2 (D_i^2+B_i^2)+D_i^4+B_i^4\right]                 \tag{2}
$$
对绝对常数 $c>0$。先看 $F^4-|\Pi_i x|^4\ge F^2 B_i^2$。再给定其余位，取 $\bar X=E[\Pi_i x\mid b_{S\setminus i}]$，则
$$
      E[|\Pi_i x|^4\mid b_{S\setminus i}]-|\bar X|^4
        \ge (|\bar X|^2+\operatorname{Var}(b_i\mid b_{S\setminus i})
                                           D_i^2)^2-|\bar X|^4 .
$$
用条件方差至少 $3/4$ 及 $|\Pi_i x|\le|\bar X|+2D_i$，可控制 $|\Pi_i x|^2D_i^2+D_i^4$。最后 $B_i^2 D_i^2\le (B_i^4+D_i^4)/2$ 即得 (2)。

## 删一位时的点值

在每个 $b_S$ 上有三项估计，
$$
 \begin{aligned}
     \sum_i|z_i|^2
        &\le C_j a^4(r F^2+D^2),\\
     \sum_i|z_i|^4
        &\le C_j a^8\left(r^2 F^4+r\sum_i D_i^4\right),\\
     \left|\sum_i\langle x,z_i\rangle\right|
        &\le C_j\left[(1+\sigma^*)F^2+\sqrt r\,a^2 F D\right].
 \end{aligned}                                                     \tag{3}
$$
第三行是保留符号的地方。对 $i\notin J$，按[删位公式 (3)](erase.md#删位同伦)分解。先处理该文 $\overline w_{i,J}$ 同 $y_{i,J}$ 之差。二者平均第 $i$ 位时，分别漏掉 $J$ 内的位和给出这些位。多给一位会使第 $i$ 位的条件均值至多改变 $C a^2$，这是因为给定其余资料后，两位协方差仍是相应两个 $U$ 的协方差，模至多 $a^2$。所以差至多 $C_j a^2|\partial_i w_J|$。

对 $k\in J$ 令 $K=J\setminus k$，仍用该文两位条件概率 $p_{st}$、边缘均值 $\mu_i,\mu_k$ 及协方差 $c_{ik}$，取 $s=b_i,t=b_k$。由 $V$ 的公式，
$$
             V_{i,k,K}=
               \frac{c_{ik}}{1-\mu_k^2} w_{iK}(b)
                                    +O(a^2|\partial_k w_{iK}|).
$$
于是令 $D_{k,i}^2=\sum_K|\partial_k w_{iK}|^2$，其中 $K$ 不含 $i,k$ 且大小 $j-1$，得到
$$
             |z_i|^2\le C_j a^4\left(D_i^2+r B_i^2
                                                    +\sum_{k\ne i}D_{k,i}^2\right).
$$
用 $\sum_i B_i^2=jF^2$ 及 $\sum_{i\ne k}D_{k,i}^2=jD_k^2$，先求和，或先平方再求和，给 (3) 前两行。所有含差分的误差对第三行至多付 $C_j\sqrt r\,a^2 FD$，这是将它们在 $i$ 和槽上的平方和与 $x$ 重复 $r$ 次后的范数配对。

对剩下的项，固定 $K$，令 $v_i=w_{iK}$，$m_i=E[b_i\mid b_{S\setminus(K\cup\{i\})}]$，$C=C_{S\setminus K}$。有
$$
       \frac{c_{ik}}{1-\mu_k^2}
          = C_{ik}\,(1+b_i m_i)^2
                          \frac{(1+b_k m_k)^2}{1-m_k^2}
                           +O(a^4).
$$
事实上 $c_{ik}=16p_{st}^2 C_{ik}$，并有 $4p_{st}=(1+s m_i)(1+t\mu_k)$，而 $m_k-\mu_k=O(a^2)$、$|C_{ik}|\le C_*a^2$。两侧因子于是只依赖各自的索引和这一整份 $b_{S\setminus K}$。在 $\langle x,z_i\rangle$ 中排序符号把另一个因子变成 $\overline v_k$，主项成为 $C$ 的非对角部左右各乘一枚有界对角矩阵的双线性型。故其模至多 $C_* \sigma^*|v|^2$。误差矩阵的行列和至多 $C_*r a^4\le C_*$。在 $K$ 上求和，得到 (3) 末行。

## 合并四阶项

对任意预定的小 $\eta>0$，展开 $|y_i+z_i|^4$ 并把线性项中的 $y_i$ 换为 $x$，由 $|y_i-x|\le 2D_i+B_i$ 得
$$
 \begin{split}
  |P_iw|^4\le{}& |y_i|^4+4F^2\Re\langle x,z_i\rangle\\
       &+\eta\big(F^2(D_i^2+B_i^2)+D_i^4+B_i^4\big)
                       +C_\eta(F^2|z_i|^2+|z_i|^4).
 \end{split}
$$
这是对差 $y_i-x$ 与 $z_i$ 同时出现的项用二次或四次 Young。先取 $\eta$ 小，(3) 末行含 $D$ 的项再用一次二次不等式，产生至多 $C_{j,\eta} r a^4 F^4$ 及小倍数的 $F^2D^2$。由 $r a^4\le1$，(3) 前两行在余项中只多出
$$
             C_{j,\eta}\left[F^4+a^4\left(F^2D^2+\sum_i D_i^4\right)\right].
$$
最后取 $a_j$ 足够小，由 (2) 吸收所有的差分平方和四次项。这给出 (1)。

## 放宽振幅

将 $\sigma^*$ 改为对 $0\le|K|\le j-1$ 的最大值，(1) 对 $r a^6\le1$ 仍成立。说明 (3) 的改动。令 $c$ 表任一对的条件协方差，去掉其它槽的集合为 $K$。对每个固定 $K,k$，有
$$
              \sum_{i\notin K\cup\{k\}} |c_{ik}|^2
                                      \le C_* a^2\sigma^*,
$$
由[行平方和 (5)](erase.md#两枚方向和一行平方和)即可。
在 $\overline w_{i,J}-y_{i,J}$ 中沿 $J$ 内固定顺序逐次补一位 $k$。每次改变均值至多 $C|c_{ik}|$，此时被略去的其余槽 $K$ 是 $J\setminus k$ 的子集，选法独立于 $i$。故对固定 $J$，所有 $i$ 的均值改变量平方和至多 $C_j a^2\sigma^*$。对 $V$ 中的反号平均换到实际值的误差，仍带 $C|c_{ik}||\partial_k w_{iK}|$。在同 $x$ 配对时，取 $w_{kK}$ 连同 $c_{ik}$ 作一侧，对 $i$ 用行平方和，另一侧全用 $D$。主项的矩阵误差可以写成 $O(|C_{ik}|^2)$，因为 $|m_k-\mu_k|\le C|c_{ik}|$。故 (3) 末行现在为
$$
             C_j\big(\sigma^* F^2+a\sqrt{\sigma^*}\,F D\big).
$$

对 $z_i$ 本身的非差分项，平方和改用
$$
       \sum_{i,k,K}|c_{ik}|^2|w_{iK}|^2\le C_j a^2 \sigma^* F^2 .
$$
因此 (3) 前两行改成
$$
 \begin{aligned}
   \sum_i|z_i|^2&\le C_j(a^2\sigma^* F^2+a^4 D^2),\\
   \sum_i|z_i|^4&\le C_j(a^4(\sigma^*)^2 F^4+r a^8\sum_i D_i^4).
 \end{aligned}
$$
$\sigma^*\le C_*r a^2$，所以 $a^4(\sigma^*)^2\le C_*\sigma^*$，$r a^8\le a^2$。按前一节合并即得。此版只须 $\gamma>1/2$ 就可用于[单位点距的确定格表](common.md#表及参数)，与该文 (1) 在 $s$ 充分小时对全部 $\Delta<1$ 相容。
