# 强场余图的密度与分割可以从零场条件角图传递

**研究推导，待复核。** $N=3,4$。只在应用到压力时需要三维方窗的谱条件。本页把[余图的两项检验](../hidden/mix.md#两个检验)中的第二组同时转给**初图零场**的随机 XY。角图的端点密度只须相对**它自己的**随机边缘紧，无需相对原场边缘紧。也不要求角图方差集中或其四点亏损趋零。尚未证明三维临界下这些角图满足检验。

## 结论

沿[追加独立对](../hidden/append.md#条件独立抽样)的极点子列，$d=\tau^2\to0$，$s$ 限于正紧区间。令 $a$ 是 $\mathcal B_s$ 读完的实际余表。另在初图零场取任一固定二维平面的全图平方振幅 $p$，记其律为 $\nu$。给定 $p$ 后该平面是各点半径 $\sqrt{p_i}$ 的零场 XY。两图都用同一个主窗 $v$ 和初始场单位。取[周期端点与对角列](../trace/posterior.md#单层实验)，所有振幅分解先在充分大的有限偶周期图上做。在任一图上记
$$
 W_{ij}=v_i v_j\langle z_i\bar z_j\rangle,\quad h_i=\sum_j W_{ij},\quad
 V=\sum_i h_i,\quad \gamma=W/V,\quad r=h/V,\quad
 \kappa(i,j)=\gamma(i,j)/(r_i r_j).
$$
$z=(Y^1+\mathrm iY^2)/\sqrt2$ 取图内所选平面，含实际半径和原定标。$W$ 在这里总是未归一的。用上标 $a,p$ 分别指两图。令
$$
 b(\epsilon)=\inf_{\epsilon\le r(S)\le1-\epsilon}\gamma(S,S^c)
$$
（空族取一）。若在 $\nu$ 下对每个 $0<\epsilon<1/2$ 有
$$
 \lim_{\delta\downarrow0}\limsup_R
       \Pr_\nu\{b^p(\epsilon)<\delta\}=0,                         \tag{1}
$$
则在 $\mathcal B_s$ 下 $b^a$ 同样满足 (1)。若
$$
 \lim_{L\to\infty}\limsup_R
       \mathbb E_\nu\gamma^p\{\kappa^p>L\}=0,                     \tag{2}
$$
则 $\mathcal B_s$ 下 $\kappa^a$ 同样满足 (2)。两条传递各自独立，在 $s$ 上一致。也可同时把 (1)、(2) 中的 $\nu$ 换为概率 $V^p d\nu$。于是方窗谱条件下，**初图**条件角图的 (1)、(2) 一起推出精确压力 $\rho=0$。

量化地，任取 $L\ge1$、$M\ge1$，有
$$
 \boxed{\quad
 \mathbb E_{\mathcal B_s}\gamma^a\{\kappa^a>M\}
 \ \lesssim\ \sqrt\tau+
   \left(\mathbb E_\nu\gamma^p\{\kappa^p>L\}\right)^{1/2}
          +[L\log(2L)(M^{-1}+\tau)]^{1/3}.\quad}                              \tag{3}
$$
例如 $\sqrt\tau\log(1/\tau)\,\kappa^p\to0$ 于角图取对概率即给 $\sqrt\tau\,\kappa^a\to0$ 于余图取对概率。取 $M=c/\sqrt\tau$ 和 $L=\epsilon/[\sqrt\tau\log(1/\tau)]$，先过子列再送 $\epsilon\downarrow0$ 即可。此较弱的密度结论若想直接用[第一组检验](../hidden/mix.md#两个检验)，还须对余图的行重叠 $H$ 另证分割界。

## 同号两端和边缘乘积的比较

以下先在一张确定的图上作。令
$$
 Q_{ij}=\tfrac12 v_i v_j\langle z_i z_j\bar z_v^2\rangle .
$$
对任意端点对事件 $D$，有
$$
       0\le Q\le h\otimes h\quad\text{逐项},\qquad
       (r\otimes r)(D)\le C\left(Q(D)/V^2\right)^{1/3}.             \tag{4}
$$
前一个上界在物理图由[抽一对](../hidden/append.md#一个块内的逐位置上界)给出，在 XY 上可用[同号源负相关](../../reconnect/pin.md#钉点后的同号源)或逐对抽取。这里只对 $V>0$ 的图工作，去掉 $h_i=0$ 的位置。

关键是 $h h^{\mathsf T}-Q\succeq0$，由[一访矩阵](../../traceaxis/active.md#一访的矩阵)的证明把固定的负源换成 $\bar z_v$ 即得。故存在实向量 $u_i$ 使
$$
       1-Q_{ij}/(h_i h_j)=u_i\cdot u_j,\qquad |u_i|\le1 .
$$
对任一点集 $S$，令 $v_S=v\mathbf1_S$。保留负源也在 $S$ 的项，按 Jensen 和二点 Cauchy 得
$$
 Q(S,S)\ge\tfrac12\langle |z_{v_S}|^4\rangle
       \ge\tfrac12 W(S,S)^2\ge \tfrac12 V^2 r(S)^4.                \tag{5}
$$
固定 $i$，令 $S_i=\{j:Q_{ij}\le\delta h_i h_j\}$，$0<\delta<1$。对 $j,k\in S_i$，有 $|u_i-u_j|^2,|u_i-u_k|^2\le2\delta$ 且 $|u_j|,|u_k|\ge1-\delta$，故 $1-u_j\cdot u_k\le6\delta$。于是 $Q(S_i,S_i)\le6\delta V^2 r(S_i)^2$，与 (5) 合用得
$$
                 \sup_i r(S_i)\le\sqrt{12\delta}.
$$
在 $D$ 中分出这些行内集合，其余项至多付 $\delta^{-1} Q(D)/V^2$，优化 $\delta$ 即得 (4)。这个论证允许 $D$ 是任意点对表，且对每张角图分别有效。仅靠 $Q$ 的总质量有正底，不能据此控制选出来的稀疏事件。

## 在密度受限的点对上走可逆链

直接在 $\kappa\le L$ 上用 (4) 会付 $L$ 的一次幂。这里给出一个适用于任意对称 $D$ 的改进，
$$
   \boxed{\qquad
   \gamma(D\cap\{\kappa\le L\})
        \le C\left[L\log(2L)\,Q(D)/V^2\right]^{1/3}.
        \qquad}                                                     \tag{6}
$$
固定 $0<\delta<1$。在 $Q_{ij}>\delta h_i h_j$ 的部分，左边至多 $L Q(D)/(\delta V^2)$。令 $A=D\cap\{\kappa\le L\}\cap\{Q_{ij}\le\delta h_i h_j\}$，把它看成无向边集，两种方向都计，环计一次。只需考虑 $m=\gamma(A)>0$。反复去掉在当前集合中沿 $A$ 的行转移概率小于 $t=m/4$ 的点，同时去掉其相连的边。因删除一枚 $i$ 至多损失 $2tr_i$，终有非空剩余点集 $F$，每点的剩余行转移至少 $t$。每条边上的 $|u_i-u_j|\le\sqrt{2\delta}$，且 $F$ 内各向量模至少 $1-\delta$。

在 $F$ 上保留边权 $A_{ij}'=\gamma_{ij}\mathbf1_A(i,j)$（仅取两端均未删除的边），其行和 $d_i'\ge tr_i$。按行归一得转移 $P$，从正比于 $d'$ 的平稳律出发走 $k$ 步，位置记作 $X_l$。有
$$
        \mathbb E\max_{l\le k}|u_{X_l}-u_{X_0}|^2\le C k\delta .
$$
确实，设 $M_l$ 为沿前 $l$ 步累加 $u_{X_j}-(Pu)_{X_{j-1}}$ 的鞅，$B_l$ 为沿同一段逆向累加 $u_{X_{j-1}}-(Pu)_{X_j}$。后者是从 $k$ 起回走的反向鞅在 $k$ 和 $k-l$ 的差。每步鞅差的均方至多 $2\delta$，由可逆性及用上一步的向量预测可见。故 Doob 不等式控制两者的最大模平方期望。又 $M_l-B_l$ 正是 $(I+P)u$ 在 $X_l$ 与 $X_0$ 的差，而 $|(I-P)u|\le\sqrt{2\delta}$，即得上式。

于是存在 $i\in F$，从它出发前 $k$ 步全留在 $B=\{j\in F:|u_i-u_j|\le C_0\sqrt{k\delta}\}$ 的概率至少一半，$C_0$ 为绝对常数。对任何 $S\subset B$，由直径和模下界给 $Q(S,S)\lesssim k\delta V^2r(S)^2$。按 (5)，
$$
   r(S)\lesssim\sqrt{k\delta},\qquad
   A'(S,S)\le\gamma(S,S)\lesssim\sqrt{k\delta}\,r(S).
$$
故将 $P$ 限于 $B$ 的子矩阵 $P_B$ 在 $\ell^2(d')$ 上的算子范数至多 $C_1(\sqrt{k\delta}/t)^{1/2}$。为核对，取 $g\ge0$ 支在 $B$ 上，积分 $S=\{g^2>x\}$ 的上式得
$$
   \sum_{j,l} A_{jl}'\min(g_j^2,g_l^2)
           \lesssim (\sqrt{k\delta}/t)\|g\|_{\ell^2(d')}^2 .
$$
改取最大值时直接付两倍范数平方。两式用 Cauchy 即控制二次型，实函数可先取绝对值。

取 $k=\lceil\log_2(2L)\rceil+1$。若 $t>C_2\sqrt{k\delta}$，可令 $C_2$ 足够大使 $\|P_B\|\le1/2$。首步的密度界给
$$
     \frac{P(i,j)}{d_j'}\le\frac{L}{t^2}.
$$
因此首步分布相对 $d'$ 的密度的二范数至多 $\sqrt L/t$。从第二步起用算子范数，则留球概率至多
$$
       (\sqrt L/t)\,2^{1-k}\sqrt{d'(B)} .
$$
这里为避免小 $t$ 的损失，还可用 $d'(B)=A'(B,F)$。因 $B$ 的所有边邻居都在半径 $(C_0+\sqrt2)\sqrt{k\delta}$ 的扩大球 $B'$ 中，前述两式亦适用，故 $d'(B)\le\gamma(B',B')\lesssim k\delta$。取 $C_2$ 足够大即得留球概率严格小于一半，矛盾。于是 $m\lesssim\sqrt{\delta\log(2L)}$。与前一部分相加，取 $\delta=(LQ(D)/[V^2\sqrt{\log(2L)}])^{2/3}$ 即得 (6)。若此值为零则送 $\delta\downarrow0$，若不小于一则调整常数后用概率至多一。

## 同时耦合二点和同号四点

令 $\mathcal F$ 是已读全部旧桥及实际时间。在 $a$ 上另抽一个二维平面的平方振幅 $p_-$。将旧桥全染到互补的 $N-2$ 维块，由[共同染色 (1)–(2)](../../traceaxis/color.md#一份公共的底层测度)再对桥数求和，$p_-$ 的边缘正是初图加互补块实场 $\sqrt{s/\tau}\,M^1$ 后该平面的平方振幅律。这里第一轴指场轴，$z$ 用横向两轴。尤其
$$
  \mathbb E[W^{p_-}\mid\mathcal F]=W^a,\qquad
  \mathbb E[Q^{p_-}\mid\mathcal F]=Q^a .                           \tag{7}
$$
这两个条件均值也直接由余图按振幅分解得到。

实场的条件配分比随平面振幅递减，原因是互补块为 Ising 或 XY，场的偶次展开逐项用相应单调性。由[两块振幅格条件](../../../os/vector/cluster.md#振幅单调差与正链权)，$p_-$ 的律受 $\nu$ 随机支配。按单调耦合定理在 $p_-$ 上续取 $p\sim\nu$ 使 $p\ge p_-$ 逐点成立。此处只要求 $p$ 的**边缘**是 $\nu$，绝不要求 $p$ 独立于旧桥。XY 的 Ginibre 给出 $W^p\ge W^{p_-}$、$Q^p\ge Q^{p_-}$ 逐项成立，包括各端腿本身的半径。

记初图 $L_0=s/(2\tau)$，沿用[强场余图](../hidden/flow.md#结论)的 $P_0,C_0,B_0$。两差的总质量均值分别为
$$
 1-C_0(L_0),\qquad 1-d-P_0''(L_0)/P_0(L_0).
$$
确实 $Q$ 的总质量是 $\langle |z_v|^4\rangle/2$，由平面旋转即一根实横轴窗的四次矩除三。在场轴外加横轴场 $b$ 时配分变为 $P_0(L_0+b^2/2)$。又 $C_0\le1$，$1-C_0(L_0)\le L_0d$ 且 $B_0(L_0)\le d$，所以两差均为 $O(\tau)$。最后 $\|h^a\otimes h^a-Q^a\|_1=d_a$，由[强场余图 (1)](../hidden/flow.md#结论)其期望为 $O(\tau)$。归并得
$$
 \boxed{\quad
   \mathbb E\|\mathbb E[W^p\mid\mathcal F]-W^a\|_1+
   \mathbb E\|\mathbb E[Q^p\mid\mathcal F]-h^a\otimes h^a\|_1
              \lesssim\tau .\quad}                                \tag{8}
$$
正是第二式允许在两图里都用自身边缘。对 $h^p\otimes h^p$ 直接断言同样的条件均值误差，会把角图的方差涨落漏掉。

## 传递两个检验

全程有 $\mathbb E_\nu(V^p)^k\le (2k-1)!!$，由条件 Jensen 和物理图同窗 Wick 上界可见。又 $\mathbb E[(V_a-1)^2]\lesssim\tau$。取 $D=\{\kappa^a>M\}$，它由 $\mathcal F$ 决定。因 $(r^a\otimes r^a)(D)\le1/M$，(8) 给
$$
       \mathbb E Q^p(D)\lesssim M^{-1}+\tau .
$$
按 $\kappa^p>L$ 与否拆分，第一部分 $W^p$ 质量的期望由 Cauchy 至多 $C(\mathbb E_\nu\gamma^p\{\kappa^p>L\})^{1/2}$。第二部分用 (6) 至多
$$
       C[L\log(2L)]^{1/3}\mathbb E[(V^p)^{1/3} Q^p(D)^{1/3}]
                  \lesssim [L\log(2L)(M^{-1}+\tau)]^{1/3}.
$$
由 (8) 换回 $W^a$，再付 $\mathbb E|V_a-1|$ 即得 (3)。先固定 $L$ 送 $M$ 趋于无穷，后送 $L$ 趋于无穷，得到紧性传递。

若余图 (1) 失败，沿进一步子列可取 $\mathcal F$ 事件 $E$，概率有正底，并在其上选出 $\mathcal F$ 可测的 $S$ 使 $1/2\le V_a\le2$，$r^a(S),r^a(S^c)\ge\epsilon$，$\gamma^a(S,S^c)=o(1)$ 一致成立。由 (8)，
$$
    \mathbb E[\mathbf1_E W^p(S,S^c)]=o(1),\qquad
    \liminf\mathbb E[\mathbf1_E Q^p(S,S^c)]>0 .
$$
因 $Q^p(S,S^c)\le(V^p)^2 r^p(S)r^p(S^c)$ 及上述矩界，可固定 $0<c<C$，使在概率有正底的 $E$ 的子事件上同时有 $c\le V^p\le C$ 和 $r^p(S),r^p(S^c)\ge c$。由首式再去掉概率趋零的例外即可要求 $\gamma^p(S,S^c)=o(1)$。即使 $S$ 还看了其它资料，每张在此事件内的角图本身已存在所需分割，故与 (1) 矛盾。

证明只传递了检验。随机 XY 的边强受整张振幅调制，可能有很小的半径，亦失去逐图平移不变性。初图退火二点的谱条件并未直接给出 (1)、(2)，这里没有从均匀 XY 的验收结论引入这一步。


最后说明振幅律的加权版本。$\mathbb E_\nu V^p=1$，且密度证明中的尾项在使用 Cauchy 以前恰为 $\mathbb E_\nu[V^p\gamma^p\{\kappa^p>L\}]$。分割证明中的失败子事件上 $V^p$ 有正底，故换律后仍有正概率。因而允许角图方差很小时两个检验都没有控制。
