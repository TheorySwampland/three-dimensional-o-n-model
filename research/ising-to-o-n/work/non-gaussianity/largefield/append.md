# 在强场余图上独立追加整对端点

**研究推导，待复核。** [追加独立对](../continuation/hidden/append.md)和[同时打乱](../continuation/link/shuffle.md)的换律可用于任意固定有限分量。在这里先对强度参数积分，能在打乱以前保留每对真实伙伴。证明只需控制单对端点落在极小集合上的概率。用交换性把后续一对的预测律做成鞅，按读路步数平摊截断相对熵。无需在余图上逐位置比较磁矩与高斯配对和。

## 结论

沿[余图一访行](row.md#结论)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$ 与该温度偶周期热力学极限，假设 W，沿可积二荷纪录取共同子列。每个 $R$ 取充分大的偶周期图，主磁窗 $U$ 支在固定宏观立方体 $D$，$X_i=\sqrt2 s_i^1$，写
$$
  V_a(i,j)=\langle X_i X_j\rangle_a,\quad
  V_a=V_a(U,U),\quad V_0=1,\quad d=1-\langle X_U^4\rangle_0/3,
       \qquad \tau=\sqrt d\to0 .
$$
下标 $a$ 表所有已读普通桥扣去实际时间得到的平方半径表，$0$ 表初图。用[指定桥律](remainder.md#图与记号) $\Pi_m,\ p_m=\|\Pi_m\|,\ \mathcal P_m=\Pi_m/p_m$。旧桥律 $\mathcal B_s=\mathcal B(s/(2\tau))$ 对应磁源 $\sqrt{s/\tau}\,X_U$，保留计数、所有路径及时间。

给定旧桥后，在余图 $a$ 上取 $k$ 条有编号有方向的指定 $U\to U$ 普通桥，仍共同扣量。以 $H_{a,k}$ 表其**未归一**测度 $\Pi_k^a$ 的全部 $k$ 个有序端点对的边缘。另记
$$
 \gamma^a(i,j)=U_i U_j V_a(i,j)/V_a,\qquad
       r^a_i=\sum_j\gamma^a(i,j),\qquad \pi_i=U_i V_0(i,U) .
$$
只需 $V_a>0$ 的表，有限图上实际停留时间给出的余表几乎处处满足这一点。对任一固定正紧区间 $J$ 和每个固定 $k\ge1$，
$$
 \boxed{\qquad
  \int_J\mathbb E_{\mathcal B_s}
       \|H_{a,k}-(\gamma^a)^{\otimes k}\|_1\,ds\longrightarrow0 .
 \qquad}                                                            \tag{1}
$$
范数取绝对质量。还可选 $k=k_R\to\infty$ 足够慢，使同一结论同时适用于任意 $1\le l\le k_R$ 及每个固定 $J$。可要求 $k_R^2\tau\to0$。此处无事先指定的发散速度。

## 端点落在小集合上的概率

实际上对每个 $c>0$，
$$
 \lim_{R\to\infty}\sup_{s\in J}
 \mathbb E_{\mathcal B_s}
       \gamma^a\{(i,j):\gamma^a(i,j)>c\,\pi_i\pi_j/\tau\}=0 .        \tag{2}
$$
先以 $r^a$ 替换 $\pi$。选非负光滑内支 $w$，
$v_i=w(i/R)/(R^3 b_R)$，$S=\sum v_i T_i$ 是另外一条 $U\to U$ 桥的时间。记 $\widehat\mu_a=\mu^a_{UU}/V_a$，$K_a(w)$ 为[余图的二荷二阶矩](row.md#结论)。对 $E=\{\gamma^a>M r^a\otimes r^a\}$，有 $(r^a\otimes r^a)(E)\le1/M$，故由[一访矩阵的平方和 (2)](../overlap/density.md#任意有限图的一访问法)，
$$
        \gamma^a(E)
           \le \widehat\mu_a\{S\le1/\lambda\}
                     +\lambda\sqrt{K_a(w)/M}\qquad(\lambda>0).
$$
令 $M=c/\tau$，对每个固定的 $w,\lambda$，第二项的期望趋零，由[混合场的推论](row.md#在主窗上先读一条新桥) $\tau\,\mathbb E K_a(w)\to0$。

说明第一项可以任意小，兼顾 $w$ 内支的限制。由[带场单桥的变差 (2)](row.md#在主窗上先读一条新桥)和[余图方差均方界](../continuation/hidden/flow.md#结论)，$\mathbb E\widehat\mu_a$ 到 $\mu^0_{UU}$ 的绝对质量差趋零。在初图上以 $e\,e^{-\lambda S}$ 上控指示，按照[零场衰减](../saturation/zero.md#宽纪录)及[主窗逼近](../overlap/density.md#未筛选桥的短时间)，上极限至多为
$$
   e\,G_{\lambda w}(F,F),\qquad
    0\preceq G_{\lambda w}\preceq G,\qquad
    \sqrt w G_{\lambda w}\sqrt w\preceq(\alpha\lambda)^{-1} I ,
$$
其中 $F$ 是主窗的连续极限。在 $D$ 内取 $F_1$ 紧支且 $\|F-F_1\|_2$ 任意小，取内支 $w$ 在其支撑上等于一。由于 $G$ 在 $D$ 上是有界算子，
$$
       G_{\lambda w}(F,F)\le
         2\|G\|_{\rm op}\|F-F_1\|_2^2+2(\alpha\lambda)^{-1}\|F_1\|_2^2 .
$$
再取充分大的固定 $\lambda$ 即可。最后用[强场单端边缘 (2)](../overlap/margin.md#开着少量余场的行)，先删去 $r^a_i>L\pi_i$ 或 $r^a_j>L\pi_j$ 的两类端点，在保留部分把 $c$ 改为 $c/L^2$，最后送 $L\to\infty$，即得 (2)。

## 固定总数下的预测律

现取 $0<c<C<\infty$，整数 $m$ 在 $I_R=[c/\tau,C/\tau]$ 中。由 (2) 有
$$
  \tau\sum_{m\in I_R}
    \mathbb E_{\mathcal P_m}
       \gamma^a\{\gamma^a>\pi\otimes\pi/\tau\}\to0 .                 \tag{3}
$$
确实在 $\mathcal B_s$ 中 $m$ 的概率是均值 $s/(2\tau)$ 的 Poisson 概率乘 $p_m/(e^{-s/(2\tau)}P_0(s/(2\tau)))$。在该区间上 $p_m$ 有正底，分母至多一，见[不重号估计 (6)–(7)](remainder.md#停在第-m-条桥)。对 $s$ 在 $[c,4C]$ 上积分，Poisson 因子的积分是 $2\tau$ 乘形状 $m+1$、尺度一的 Gamma 随机量落在 $[c/(2\tau),2C/\tau]$ 的概率，后者一致趋一。以下允许略放大 $I_R$。

将整数依次分成长度 $B=\lceil\tau^{-1/2}\rceil$ 的块。对每块取右端 $M$，在 $\mathcal P_M$ 下按编号读全桥。到第 $m$ 条的资料为 $\mathcal F_m$，余表为 $a_m$。另记这时的前缀律为 $\mathcal Q_{M,m}$。当 $m$ 在本块内，
$$
         \frac{d\mathcal Q_{M,m}}{d\mathcal P_m}
             =\frac{p_m}{p_M}\|\Pi_{M-m}^{a_m}\|,
       \qquad \|\mathcal Q_{M,m}-\mathcal P_m\|_1=o(1) .             \tag{4}
$$
确实 $B\tau\to0$，由[典型余图 (2) 及其后推论](remainder.md#结论)，右边密度在一次范数趋于一，对这些 $m,M$ 一致。记 $Y_l$ 为第 $l$ 条桥的有序端点对。对 $m<M$ 置
$$
       P_m=\operatorname{Law}_{\mathcal P_M}(Y_{m+1}\mid\mathcal F_m).
$$
这里 $P_m$ 是概率表，与带实参数的余图配分 $P_a(x)$ 区分。依指定桥的交换性，它还是 $Y_M$ 的条件律，所以在同一块内为概率值鞅。

记 $P_{m,k}$ 为后续 $k$ 对的条件联合律，仅在 $m+k\le M$ 时定义。对固定 $k$ 比较包含旧桥记录 $\omega$ 的两份联合测度，得到
$$
 \left\|\mathcal Q_{M,m}(d\omega)\,P_{m,k}
       - \mathcal P_m(d\omega)\,H_{a_m,k}\right\|_1=o(1).             \tag{5}
$$
这是 (4) 用在 $m+k$，再用 $p_{m+k}/p_m\to1$，最后忘去后 $k$ 条桥的路径。对 $k=1$，由 $H_{a_m,1}=V_{a_m}\gamma^{a_m}$，且 $\mathbb E_{\mathcal P_m}|V_{a_m}-1|\to0$，结合 (4)、(5) 可知
$$
          \mathbb E_{\mathcal Q_{M,m}}\|P_m-\gamma^{a_m}\|_1=o(1).
                                                                    \tag{6}
$$

## 在一块内平摊截断相对熵

置 $\xi=\pi\otimes\pi$，只在其支撑计算，$T=2/\tau$。令 $h_T(x)=(1+x)\log(1+x)-x$ 于 $0\le x\le T$，其后沿切线延伸。置
$$
   \mathcal H(P)=\sum_{i,j}\xi_{ij} h_T(P(i,j)/\xi_{ij}),\qquad
          0\le\mathcal H(P)\le \log(1+T)
$$
对任一概率表成立。对固定 $j\ge1$ 及 $m+j<M$，令 $p=P_{m+j}/\xi,\ q=P_m/\xi$，逐点取比。对 $p,q\le T$ 有
$$
 h_T(p)-h_T(q)-h_T'(q)(p-q)\ge\frac{(p-q)^2}{2(1+p+q)} .
$$
其余点左边仍非负。乘 $\xi$ 并求和，取 $\mathcal P_M$ 期望。一次项由鞅性消失。以 Cauchy 得
$$
 \mathbb E\left(\sum_{p,q\le T}\xi|p-q|\right)^2
    \le 6\big[\mathbb E\mathcal H(P_{m+j})-\mathbb E\mathcal H(P_m)\big].
$$
在同一块内对 $m$ 求和，右边至多 $6j\log(1+T)$。共有 $O(1/(B\tau))$ 块，乘 $\tau$ 后趋零。故按同一平均，左边括号的一次方也趋零。

余点只需付出 $\sum\xi[p\mathbf1_{p>T}+q\mathbf1_{q>T}]$。对任意两概率表 $P,Q$，
$$
       P\{P>T\xi\}\le Q\{Q>T\xi/2\}+3\|P-Q\|_1 .
$$
代入 (6)、(4)、(3)，得到这些尾项按同一平均趋零。因此
$$
       \tau\sum_{m\in I_R,\ m+j<M}
                 \mathbb E_{\mathcal P_M}\|P_{m+j}-P_m\|_1\to0 .    \tag{7}
$$
求和中 $M$ 随块变化。此论证只需 (3) 中门槛为某个 $T_R/2$ 且 $\log(1+T_R)=o(B)$。例如若图列另有 $\tau\log|\operatorname{supp}\pi|\to0$，即使不用 W 与二荷纪录，也可改用 $\xi$ 为支撑上的均匀概率之积，取 $T_R=2|\operatorname{supp}\pi|^2$，再选 $\log(1+T_R)\ll B\ll1/\tau$。

## 从一步还原全部后续对

给定 $\mathcal F_m$，对联合测试依次将最后一对到第一对换成 $P_m$ 的独立抽样。第 $j+1$ 对的误差，在已读前 $j$ 条新桥的资料上至多为 $\|P_{m+j}-P_m\|_1$，因测试可先对已经换掉的后面各对按乘积律平均。故
$$
   \mathbb E_{\mathcal P_M}
       \|P_{m,k}-(\gamma^{a_m})^{\otimes k}\|_1
     \le k\,\mathbb E_{\mathcal P_M}\|P_m-\gamma^{a_m}\|_1
          +\sum_{j=1}^{k-1}\mathbb E_{\mathcal P_M}\|P_{m+j}-P_m\|_1 .
$$
用 (4)、(5) 比较包含旧桥的联合测度，再用 (6)、(7)，得到
$$
     \tau\sum_{m\in I_R}
       \mathbb E_{\mathcal P_m}
             \|H_{a,k}-(\gamma^a)^{\otimes k}\|_1\to0 .             \tag{8}
$$
每块最后不足 $k$ 条的位置至多付 $2k$，因为 $\mathbb E_{\mathcal P_m}\|H_{a,k}\|=p_{m+k}/p_m\le1$。故其总贡献为 $O(k/B)$。这里始终只在两份概率表之间用乘积的变差界。

最后对 $s\in J$ 积分时，每个计数的权至多 $C_J\tau$，由 Poisson 权积分及 $e^{-L}P_0(L)\ge e^{-L^2d/2}$，其中 $L=s/(2\tau)$。取 $0<c<\inf J/2$、$C>\sup J/2$，区间以外的总权趋零，乘以条件期望至多付两倍。(8) 即给 (1)。同时对可数个 $J=[1/l,l]$ 和固定 $k$ 作对角选择，得到发散条数的版本。

## 用于多组标签

在[单层试验](../continuation/space/pair.md#磁源标签试验)中允许任意固定数目的互相正交的块，各用一根实轴或一张平面。各 $x_b$ 在正紧矩形中积分，$s=\sum_b x_b$，$\lambda_b=x_b/(2\tau)$。给定各块的桥数，每条桥按该块给出两个实标签，或一正一负两个复标签。最后按块和类别独立打乱。

先完整抽取旧桥与其块号。每块追加 $k_b$ 个独立 $\gamma^a$ 对，所有块共用余表且给定旧桥后独立。令 $k_b\to\infty$ 足够慢，$\sum k_b\le k_R$。各块可事先指定固定数目的首槽从相应类别的新标签中均匀无放回选取，余下新旧标签在同类内随机插排。只读最终计数及打乱的位置，则与原试验的积分总变差趋零。

确实用 (1) 把所有新对同时换成未归一的真实桥，矩形中 $s$ 的推前密度有界。计数 $q_b$ 的原律相对独立 Poisson 的密度正比于 $p_{\sum q_b}$，有统一上界。真实桥合并使原计数权乘
$$
           \prod_b q_b^{\underline{k_b}}/\lambda_b^{k_b} .
$$
在参照 Poisson 律下此因子均值一，二阶矩至多 $\exp(\sum_b k_b^2/\lambda_b)$，由[共同下标计数](../continuation/hidden/append.md#两次换律)。故它对原律的一次平均误差也趋零。给定合并的完整桥集，各块中新增桥是均匀子集。任一块有两枚指定首槽来自同一桥的概率至多为 $O(1/k_b)$，原试验为 $O(1/q_b)$。在没有这种重合时，选中的编号在全部有序互异编号中均匀，余下插排不受影响。若首槽不足，可任意补定义，相关概率趋零。全程只用实际指定桥的对称性和配对计数，不用块间的振幅反序。

所以[两组打乱的反对称估计](../continuation/link/shuffle.md#只有两种伙伴分布就足够)的条件独立步骤对任意固定有限分量成立。其后在确定概率表上的分割论证同样适用，但仍须另证相应的密度紧性和分割条件。(2) 仅给 $\tau\,\gamma^a(I,J')/(r_I^a r_{J'}^a)\to0$ 于自身取对 $(I,J')\sim\gamma^a$ 的概率尺度，且 (1) 只保证一列足够慢增加的条数，尚不能直接满足原来的充分条件。
