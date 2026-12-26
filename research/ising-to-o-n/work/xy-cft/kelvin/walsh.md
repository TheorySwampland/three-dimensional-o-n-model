# 给定真场后的次数与平均删位

**有限维推导，待复核。** 使用[平均删位](../isolation/erase.md)的同一批二值报告，及[有限概率矩阵](../isolation/symbol.md)的五次闭源。以下只对具体的闭源给估计。给定真场后，用独立位的次数计算可预测方向的损失。这使初始闭源的费用只有常数倍，且允许一次删去很大的一批位置。继续删到少数几位还需要新估计。

## 条件次数

设读数 $U$ 给定时，$b_i$ 独立取 $\pm1$，均值 $U_i$，$|U_i|\le1/2$。给定 $U$ 后以
$$
      z_i=\frac{b_i-U_i}{\sqrt{1-U_i^2}},\qquad z_A=\prod_{i\in A}z_i
$$
作正交标准基。按[立方体微分](../hodge/cube.md#矩阵)取 $j$ 次交错表 $w$，系数 $w_J$ 只读 $J$ 外的位。写
$$
  w_J=\sum_{A\subset S\setminus J} w_{J,A}(U) z_A,\qquad
       a_l(w)=E\sum_{J,\,|A|=l}|w_{J,A}(U)|^2 ,
$$
其中 $J$ 按递增序求和。定义
$$
   H(w)=\sum_l l a_l(w)
        =\sum_{J,i\notin J} E(1-U_i^2)|\partial_i w_J|^2 .
$$
第二式由 $\partial_i z_i=1/\sqrt{1-U_i^2}$。用 $q_i=(b_i-U_i)/(1-U_i^2)$，对 $K$ 为 $j-1$ 元集，$v_i=w_{iK}$，$i\notin K$，$C=\operatorname{Cov}((q_i)_{i\notin K}\mid b_{S\setminus K})$。则
$$
 \begin{aligned}
   \mathcal Q(w):=\sum_K E\langle v,Cv\rangle
       &\le \sum_{J,i\in J} E\frac{|w_J|^2}{1-U_i^2}
               +\sum_{J,i\notin J} E|\partial_i w_J|^2-\|dw\|^2 \\
       &\le \tfrac43(j\|w\|^2+H(w)) .                              \tag{1}
 \end{aligned}
$$
事实上可从第一行右侧再减去
$\sum_K E|E[\sum_{i\notin K}q_i v_i\mid b_{S\setminus K}]|^2$
得到等号。把方差展开，因 $v_i$ 不用第 $i$ 位，给定 $U$ 后对角项如上。两位交叉项用 $E[q_i f\mid U,b_{\ne i}]=\partial_i f$ 两次，得
$$
        \sum_K\sum_{i\ne k,\ i,k\notin K}
                 E\overline{\partial_k w_{iK}}\,\partial_i w_{kK}.
$$
这正是所有一阶差分平方和减去 $\|dw\|^2$，按 $\{i,k\}\cup K$ 分组即得。没有对 $C$ 的每个元素先取绝对值。

## 平滑五次源

令 $T:\mathbb R^n\to\mathcal H$ 为线性映射，$Z$ 为标准高斯，$\alpha$ 为有界光滑柱四形式。取
$$
        \Omega(y)=E_Z T^*\alpha(Ty+Z),\qquad w=dR\Omega=R d\Omega ,
$$
使用[面平均](../isolation/binary.md#逐坐标的同伦)。令 $\sigma=\|T\|_{\rm HS}\le1$，$M=\sup_x\|\alpha(x)\|$，则任意固定正整数 $l$ 有
$$
      \boxed{\quad
           \sum_{k\ge l} k a_k(w)\le C_l M^2\sigma^{10+2l},
         \qquad
     \mathcal Q(w)\le C_l\big(\|w\|^2+ M^2\sigma^{10+2l}\big) .
             \quad}                                                \tag{2}
$$
对互异的 $l$ 枚指标组成的集合 $I$，写 $\partial_I=\prod_{i\in I}\partial_i$。由独立基展开，
$$
   \sum_{J,\,|I|=l,\,I\cap J=\varnothing}
         E\prod_{i\in I}(1-U_i^2)|\partial_I w_J|^2
                         =\sum_{k\ge l}\binom{k}{l}a_k(w) .
$$
每次差分用相应坐标上的导数平均表示。把全部 $l$ 次导数及 $d$ 的一次导数移到标准高斯密度上，得
$$
             |\partial_I w_J|
                \le C_l M\prod_{i\in I\cup J}\|Te_i\| .
$$
这里 $e_i$ 为标准基，$d$ 对五个槽的和只付五倍。高斯导数的积分上界与柱维数无关，因在给定的 $l+1$ 个方向所张成的空间内计算即可。平方求和至多 $C_l M^2\sigma^{10+2l}$。用 $k\le l\binom{k}{l}$ 再用 (1) 即得 (2)。

在[稀疏设计](../isolation/scatter.md#一次随机求积)上 $\sigma\le C N^{-5/32}$，取[截断四形式](../isolation/symbol.md#将极点四形式放上立方体)时 $M\le C N^C D^{-4}$。于是任给 $B<\infty$，选一枚与 $N,D$ 无关的 $l$ 即得
$$
           \mathcal Q(w)+H(w)
                     \le C_B\big(\|w\|^2+N^{-B}D^{-8}\big).
                                                                  \tag{3}
$$

## 一次删去大批位置

可把实际需要反复删位的起点改到原来 $O(N^{-\eta})$ 比例的位置，任取 $0<\eta<5/16$。这一步只换表，不作逐位后验预测。固定[原来的设计和振幅](../isolation/symbol.md#真实符号的每个前段)，令 $\delta_i$ 为另抽的独立 Bernoulli 位，保留率 $p=N^{-\eta}$，置
$$
                 T_p e_i=\frac{\delta_i}p Te_i .
$$
任给固定 $B$，先要求原设计在 (4) 的失败概率至多 $N^{-B-2}$，常数 $1/4$ 可先换成 $1/8$。有一份**固定子表**使
$$
    \#\{i:\delta_i=1\}\le 8np,\qquad
    \|T_p\|_{\rm HS}\le 4 p^{-1/2}\sigma,\qquad
              \Pr_\Phi(\|T_p U-X\|>1/4)\le N^{-B}.                 \tag{4}
$$
原表的其它位不再使用。前两项各由 Markov 不等式以至少 $7/8$ 概率成立。对末项，给定真场后各列 $h_i=U_i T e_i$ 固定，$\sum_i\|h_i\|^2\le\sigma^2$。由[求积矩阵的列](../isolation/scatter.md#一次随机求积)，$d=\max_i\|Te_i\|\le C N^{-6+(5/2)\Delta+1/4}$。对任意固定整数 $m\ge1$，
$$
   E_\delta\left\|\sum_i(\delta_i/p-1)h_i\right\|^{2m}
       \le C_m\sum_{l=1}^m
                   (\sigma^2/p)^l(d/p)^{2m-2l} .
$$
展开 $m$ 个内积，保留每个指标都至少出现两次的项。恰有 $l$ 个不同指标时，次数 $k$ 的标量矩至多 $2p^{1-k}$，每个指标留两次用平方和，其余用最大列界，得上式。两种基底 $\sigma/\sqrt p,d/p$ 都小于 $N$ 的固定负幂。取 $m$ 充分大，再在真场上平均并对设计用 Markov 即得 (4)。

原表的重建估计用任意固定高矩，所以可先把 $1/4$ 换成 $1/8$，只排除任意小负幂概率的设计。用 $T_p$ 代 $T$ 重作[前段和](../isolation/symbol.md#真实符号的每个前段)只要 $\|T_p\|_{\rm HS}\le C N^{-5/32+\eta/2}$，故原有重建、面平均及极点积分估计仍可用，所需常数矩阶可依 $\eta,B$ 选。(2)、(3) 在新表保持。可把原来的零列也全部先删去，(4) 中的 $n$ 就只计非零列。

## 沿删位还需的量

设 $w_r$ 是任意闭源由[随机无放回删位](../isolation/erase.md#只看一枚源)所得，$r$ 为剩余位数，$\bar A_r=E_{\rm 顺序}A_M(w_r)$ 用[补偿范数 (10)](../witten/compensate.md#可选的行平方系数)。初始均值上界充分小，固定 $j$ 后在全过程同一选取。令
$$
         h_r=\frac{E_{\rm 顺序}H(w_r)}{\bar A_r}
$$
零分母时取零。由 (1) 和补偿范数递推，
$$
      \bar A_{r-1}\le \bar A_r
                         \left(1+\frac{C_j(1+h_r)}r\right).
$$
因此若 $\sum_{r=j}^n h_r/r\le C\log(2n)$，该源有多项式费用的原函数。这里 $C$ 在极点应用需独立于截断幂。(2) 只控制第一份表，(4) 允许直接替换起点，尚未控制反复删位引入的条件高次项。也不能把初源的 $C_B$ 当成与 $B$ 无关的常数用于整个递推。
