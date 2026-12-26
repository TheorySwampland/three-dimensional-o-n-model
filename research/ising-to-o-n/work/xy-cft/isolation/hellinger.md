# 只用平方根距离和有界短核差的似然展开

**研究推导，待复核。** 下面是有限表的概率恒等式与估计，不要求场论输入。它替代[短表的对数链式估计](../exit/chain.md)中的局部对数差，以便只用一侧真实历史上的 Hellinger 距离。保留了[空间平均](average.md)所用的标准差因子。

## 记号和结论

有限表长为 $n$，两份真实律为 $P,Q$，假定对同一乘积参考有正密度。真条件密度 $P_i,Q_i$ 给定所有前史。另取两列依赖前史的概率核 $p_i,q_i$，可以各自只给定同一短前史。设
$$
 \begin{split}
    H^2(p,q)&=\int(\sqrt p-\sqrt q)^2,\\
    E_P^h&=\sum_i \mathbb E_P H^2(P_i,p_i),\qquad
    E_Q^h=\sum_i \mathbb E_Q H^2(Q_i,q_i),\\
    B_h&=\sum_i\mathbb E_P H^2(p_i,q_i),\qquad
    u^2=E_P^h+E_Q^h+B_h,\\
    c_i&=2\,\frac{q_i-p_i}{q_i+p_i}(Y_i),\qquad C=\sum_i c_i .
 \end{split}                                                       \tag{1}
$$
积分一律只在当前坐标上，期望再按相应历史取。$B_h$ 只在 $P$ 的历史上测。两个 $E^h$ 在取真实短条件时分别不超过[对应的条件互信息和](../exit/score.md#一次截断后的有号测度)。

对任一实或复测试 $F$，$2<s\le\infty$，写 $G=F-\mathbb E_P F$，$A_s=\|G\|_{L^s(P)}+\|G\|_{L^s(Q)}$。则
$$
 \boxed{\begin{split}
   &|\mathbb E_Q F-\mathbb E_P F-\operatorname{Cov}_P(C,F)|\\
   &\ \le C_0\|G\|_{L^2(P)}(\sqrt{E_P^h}+\sqrt{E_Q^h})
                       + C_0 A_s\,n^{1/s}u^{2-2/s}.
 \end{split}}                                                       \tag{2}
$$
特别地，有界测试的二阶误差只付 (1) 三个平方和。下文协方差用双线性约定。

## 从单步到整表

先取任意一份顺序核乘积 $R=\prod_i r_i$。有
$$
          H^2(P,R)\le C_1\sum_i \mathbb E_P H^2(P_i,r_i).             \tag{3}
$$
令 $Z_i=\sqrt{dR_{\le i}/dP_{\le i}}$，$Z_0=1$，在 $Z_i$ 首次超过二时停止，最晚在 $n$ 停，记作 $\tau$。$Z_i^2$ 在 $P$ 下为均值一的鞅，且
$$
       \mathbb E_P[Z_i-Z_{i-1}\mid Y_{<i}]
                     =-\tfrac12 Z_{i-1} H^2(P_i,r_i).
$$
故
$$
       \mathbb E_P(Z_\tau-1)^2
          =2(1-\mathbb E_P Z_\tau)
          \le2\sum_i\mathbb E_P H^2(P_i,r_i).
$$
对事件 $D=\{Z_\tau>2\}$，有 $P(D)+R(D)\le5\mathbb E_P(Z_\tau-1)^2$，因为 $R(D)=\mathbb E_P[Z_\tau^2\mathbf1_D]$。在补集 $Z_n=Z_\tau$，在 $D$ 上 $(Z_n-1)^2\le 1+Z_n^2$，即得 (3)。这一步不把单步误差改在两份不同历史上平均。

置 $\widetilde P=\prod p_i,\ \widetilde Q=\prod q_i$。由 (3) 和三角不等式，
$$
   H(P,\widetilde P)\lesssim\sqrt{E_P^h},\qquad
   H(Q,\widetilde Q)\lesssim\sqrt{E_Q^h},\qquad
   H(P,\widetilde Q)+H(P,Q)\lesssim u .
                                                                    \tag{4}
$$

## 控制有界短核差的漂移

逐个前史有
$$
      \int p_i c_i=-\int\frac{(q_i-p_i)^2}{q_i+p_i},\qquad
      \int p_i c_i^2\le 8 H^2(p_i,q_i).
$$
写 $a_i=H(P_i,p_i)$，$h_i=H(p_i,q_i)$。由 $|c_i|\le2$，
$$
      \int P_i c_i^2\le C_2(h_i^2+a_i^2),\qquad
           \left|\int P_i c_i\right|\le C_2(h_i^2+a_i^2).
$$
第一式把 $\sqrt{P_i}$ 拆成 $\sqrt{p_i}$ 加差，第二式的误差用
$\int(\sqrt{P_i}-\sqrt{p_i})(\sqrt{P_i}+\sqrt{p_i})c_i$ 和 Cauchy 即得。于是
$$
   C=M+V,\qquad \|M\|_{L^2(P)}\lesssim u,\qquad
   \|V\|_{L^1(P)}\lesssim u^2,\qquad
   \sum_i\mathbb E_P c_i^2\lesssim u^2,                              \tag{5}
$$
其中 $V=\sum_i\mathbb E_P[c_i\mid Y_{<i}]$，$M$ 是正交鞅差之和。特别是 $P(D)\lesssim u^2$ 的任意事件均满足 $\mathbb E_P[|C|\mathbf1_D]\lesssim u^2$。若 $p_i,q_i$ 都只读同一短前史，且 $p_i$ 是实际短条件核，另有更直接的 $\mathbb E_P c_i^2\le 8\mathbb E_P h_i^2$。

## 整表的余量

令 $X=\sqrt{d\widetilde P/dP}, Y=\sqrt{d\widetilde Q/dP}$，$R_0=2(Y-X)-C$。由 (4)、(5)，有
$$
                        \|R_0\|_{L^1(P)}\lesssim u^2,\qquad
                        \|R_0\|_{L^2(P)}\lesssim\sqrt n\,u .         \tag{6}
$$
说明首式。坏集取 $X,Y$ 中任一个不在 $[1/2,2]$，或至少一枚 $|c_i|>1$。概率至多 $C_3 u^2$。其上对 $Y-X$ 用 Cauchy 和 (4)，对 $C$ 用 (5)。在好集，$|2(t-1)-2\log t|\lesssim(t-1)^2$ 对 $t=X,Y$ 成立，而
$$
     2\log(Y/X)=\sum_i\log(q_i/p_i)(Y_i),\qquad
                 |\log(q_i/p_i)-c_i|\le C_4 c_i^2 .
$$
后一式只在当前坐标的 $|c_i|\le1$ 使用，由 $\log(q_i/p_i)=2\operatorname{arctanh}(c_i/2)$ 即知。再用 (4)、(5) 积分。第二个范数界由 $C$ 的平方和粗界即可。

以下小写 $p,q,\tilde p,\tilde q$ 表整表密度。恒等式
$$
   q-p-Cp=(\sqrt q-\sqrt p)^2
        +2\sqrt p(\sqrt q-\sqrt{\tilde q})
        +2\sqrt p(\sqrt{\tilde p}-\sqrt p)+pR_0
$$
对 $G$ 积分。第一项质量为 $O(u^2)$ 且由 $p+q$ 支配，故费用至多 $C_5 A_s u^{2-2/s}$。中间两项用 (4) 与 Cauchy。最后一项对 (6) 插值到 $s/(s-1)$，费用至多 $C_6 A_s n^{1/s}u^{2-2/s}$。即得 (2)。整个估计未要求任何高斯信号的运输阶数，也没有在截断后验下给测试另加矩界。
