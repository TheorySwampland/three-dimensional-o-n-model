# 跨距损失时内臂的振幅读数

**研究推导，待复核。** 沿用[内窗条件亏损](defect.md)的三维零场模型、偶周期磁化率端点、极限次序、$r,s,u,v,\rho,p,\theta,\lambda,F,W$。设 $N\ge5$。若 $v$ 比 $u^{2+\eta}$ 小很多，则一访取样时，给定外平面的全部振幅，内臂在另一个角平面平方振幅上留下的统计偏差必须很小。估计保留真实前后两臂，不要求 W 或可积纪录。

## 平均掉内平面

在有限偶周期图上记 $a,b$ 为 $A,B$ 两个正交平面各点平方半径。给定 $b$，互补 $d=N-2$ 维的球面图各点平方半径为 $1-b$，记该图的普通二点为 $G_*$。置
$$
 P_i=\lambda_i G_B(i,W),\qquad
 U=G_A(P,F),\qquad U_*=G_*(P,F)=\mathbb E[U\mid b],\qquad
 H=\tfrac12\langle z_P^2\bar z_F^2\rangle_A,\qquad K=U^2-H .
$$
在 $G_*$ 中仍用同一平面的 $z$。令 $H_*=\mathbb E[H\mid b]$，$K_*=U_*^2-H_*$。$K,K_*\ge0$ 分别由[条件亏损 (3)](defect.md#确定角图的两个上界)和[一访矩阵](../traceaxis/active.md#一访的矩阵)得到。设
$$
                    A_0=b_r\sqrt u,\qquad
                    \epsilon=v^{\theta/4}/\sqrt u .
$$
取 $\epsilon\le1$，则
$$
 \boxed{\qquad
  \limsup_{\rm vol} \mathbb E\big[|U-U_*|+\sqrt K+\sqrt{K_*}\big]
                               \lesssim_p A_0\sqrt\epsilon .
 \qquad}                                                          \tag{1}
$$
这里 $\mathbb E U\asymp A_0$，见[内外尺度的一访界](../arrival/planes.md#内外尺度)。同一式允许在 $P,F$ 处各换成只依赖 $b$ 的任意非负子窗，右端保持原单位。对原窗的分割也有下述估计。若 $P_j\le P$、$F_j\le F$ 都只依赖 $b$，且 $\sum_j P_j\otimes F_j\le P\otimes F$，则保留这些窗的标签后
$$
    \limsup_{\rm vol}\sum_{j=1}^m
       \mathbb E|G_A(P_j,F_j)-G_*(P_j,F_j)|
                \lesssim_p A_0\,m^{1/4}\sqrt\epsilon .              \tag{2}
$$
$m$ 固定于过体积极限时，可以随半径改变。

确实，$0\le U-\sqrt H\le\sqrt K$。按[带权的二次型界 (1)](defect.md#结论)和 Cauchy 有
$\limsup_{\rm vol}\mathbb E\sqrt K\lesssim_p A_0\epsilon$，因为 $\mathbb E(1+L_A)(1+L_B)$ 一致有界。置 $Z=\sqrt H$。给定 $b$，有 $\mathbb E[Z^2\mid b]\le U_*^2$，故
$$
  \mathbb E[(Z-U_*)^2\mid b]+K_*
             =2 U_*\,\mathbb E[U-Z\mid b].
$$
因此在条件内先开根，再取期望做 Cauchy，总费用至多 $2(\mathbb E U\,\mathbb E\sqrt K)^{1/2}$，即得 (1)。若直接在 $\mathbb E K=\mathbb E K_*+\mathbb E\operatorname{Var}(U\mid b)$ 中从带权估计去掉权，会要求额外的尾控制。

对于 (2)，写 $K_j$ 为对应子窗的亏损。逐个四标签的系数非负，见[双定向数 (3)](../../switch/identity.md#四个外腿)，故 $\sum_j K_j\le K$。对 $\sum_j\mathbb E\sqrt{K_j}$ 用 Cauchy 得 $\sqrt m\,\mathbb E\sqrt K$。又因各子窗 $U_j$ 的均值合计不超过 $\mathbb E U$，按上一段在全部 $j$ 一起用 Cauchy，费用为 $C_p A_0 m^{1/4}\sqrt\epsilon$。若 $\sqrt m\epsilon>1$，直接付 $2\mathbb E U$ 即可。

## 真实臂的两种读法

在原图上按非归一质量
$$
                         T(\lambda)\,d\mu_{FW}
$$
抽普通桥，并在 $T(\lambda)$ 内选出带位置 $i$ 的切口。记从 $F$ 至切口、从切口至 $W$ 的两段时间表为 $S,T$。这是[真实切口](../traceaxis/active.md#普通链的绝对时间)给出的指定两桥，端点为 $(F,i)$ 和 $(i,W)$，位置权 $\lambda_i$。总质量正是 $\mathbb E U$。令 $q=\mathbf1-S-T$，在余图上抽取 $2+2+(N-4)$ 三块平方半径，前两块记为 $a_0,b_0$。按[分块染色 (2)](../traceaxis/color.md#一份公共的底层测度)逐块分解，
$$
     (a,b)=(a_0+S,b_0+T)
$$
的律相对初图的振幅律为 $U/\mathbb E U$，这里先对桥作概率归一。尤其 $b$ 的边缘密度为 $U_*/\mathbb E U$。保持这张 $b$ 表，另按初图给定 $b$ 的条件分布重新抽取 $a'$。则 (1) 给出
$$
  \limsup_{\rm vol}
  \|\mathcal L(a_0+S,b_0+T)-\mathcal L(a',b_0+T)\|_{\rm TV}
                    \lesssim_p \sqrt\epsilon .                     \tag{3}
$$
若还记住切口所在的 $m$ 个分区之一，在第二种读法中同时保持该标签，再按给定 $b$ 的**初图**条件分布抽 $a'$，由 (2) 右侧只须再乘 $m^{1/4}$。分区允许由 $b$ 选择。此处的总变差允许在看到两张表后作任意检验，并未说两段时间本身趋于独立。

例如 $v=o(u^{2+\eta})$ 时取 $p$ 充分大使 $(2+\eta)\theta>2$，则 $\epsilon\to0$。若能在这批真实臂上找出一个振幅检验，在不记切口或只记有界分区的条件下仍以固定优势区分 (3) 的两种读法，便排除此类跨距。$N=4$ 时保持 $b$ 已确定 $a$，这项检验没有内容。
