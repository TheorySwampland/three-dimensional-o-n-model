# 非面积点阵的未归一磁通对应

**条件定理，研究推导待复核。** 在[临界长波比较](critical.md)的条件下，将[临界点阵](fractal.md)和[可增长的真整数荷](packet.md)直接接到原 GG 的相同宏观散度与实窗。与带荷自归一不同，这里还保留总质量。在有限 Newton 能以上的集中情形，会出现一份需要单独记录的短距 Maxwell 费用。

## 两套乘子

固定 $t_N\to t$，假设原 GG 有 $G(t,H)\sim c_*|H|^3$ 于零。$T\ge1$ 固定后令 $N,L\to\infty$，每层已取任意无偏正方偶周期热力学聚点，最后送 $T\to\infty$。用 $k=L^2$，$s=L^3$。实际整数荷表 $q=\sum_i n_i\delta_{p_i}$ 在同一细格点先相加。写
$$
     z_i=\frac{x(p_i)}{TL},\qquad w_i=\frac{|n_i|}{k},\qquad
     \rho_{N,L,T}=\sum_i(n_i/k)\delta_{z_i}
                       \rightharpoonup\rho_T .
$$
每份表中性，$z_i$ 在共同紧集，$\sum_i w_i\le K$。假定每个固定 $T$，
$$
   \max_i w_i\to0,\qquad
   \lim_{\delta\downarrow0}\limsup_{N,L}
         \int_0^\delta\left(\sum_{i\ne j:\,|z_i-z_j|\le r}
                                       w_iw_j\right)^{1/3}\frac{dr}{r}=0 .
                                                                    \tag{1}
$$
空表的最大值取零。最后送 $T$ 时假设 $\rho_T\rightharpoonup\rho$ 且 $V_{\rho_T}\to V_\rho$ 强 $L^{3/2}$。可令 $\rho_T$ 恒等于 $\rho$。若 (1) 的积分条件对所有充分大 $T$ 一致，强收敛即为推论，证明见下节。

按[实际逐点乘子](../step/atom.md#真实配分的逐点乘子)，$\epsilon=a_N$，$C=e^2/(4\pi^2)$，$c_N=C\epsilon$，以 $G_{\rm lat}=G_{\mathbb Z^3}$ 记无限格 Green 核，置
$$
 \begin{aligned}
   D^{\rm pt}&=\sum_i
       \left[\frac{n_i^2 G_{\rm lat}(0)}{2c_N}
                      +\Delta_{n_i}\log(1/\epsilon)+b[n_i]\right],\\
   \Gamma&=\frac1{2c_N s}
             \sum_{i\ne j} n_i n_j G_{\rm lat}(p_i-p_j),\\
   Y(F)&=(TL^3)^{-1}J_N(F(\cdot/(TL))),\\
   \Xi^{\rm pt}&= e^{D^{\rm pt}} z_N(q)\operatorname{Law}_q(Y),\qquad
         \Xi^{\rm sub}= e^{s\Gamma}\Xi^{\rm pt}.
 \end{aligned}                                                       \tag{2}
$$
第一份只用真实单点定标。第二份对标量仍逐点，只将 Maxwell 项改为完整的无限格二次型。$J_N$ 采用真面和精确线积分，$z_N$ 是裸配分比。

## 结论

在强缓增分布空间有
$$
 \boxed{\begin{aligned}
    \lim s^{-1}\log \int e^{s v(F)}\,d\Xi^{\rm sub}
       &=\max_v\{v(F)-\mathcal J_\rho(v)\},\\
    \limsup s^{-1}\log \Xi^{\rm sub}(K')&\le-\inf_{K'}\mathcal J_\rho,\\
    \liminf s^{-1}\log \Xi^{\rm sub}(O)&\ge-\inf_O\mathcal J_\rho ,
 \end{aligned}}                                                     \tag{3}
$$
其中 $F$ 实 Schwartz，$K'$ 闭、$O$ 开，取限按前述次序。费用为
$$
             \mathcal J_\rho(v)=a_*\int|v|^{3/2},
             \qquad \operatorname{div}v=\rho,\qquad
                         a_*=\frac2{3\sqrt{3c_*}},
$$
其它取无穷。在 (2) 中用 $\Gamma$ 的 $|z_i-z_j|\le\delta_T$ 部分替换全体仍有 (3)，只须 $T\delta_T\to\infty$，允许 $\delta_T\to0$。若另有
$$
       \lim_{T\to\infty}\limsup_{N,L}|\Gamma|=0,                    \tag{4}
$$
则纯逐点的 $\Xi^{\rm pt}$ 也有 (3)。特别若
$$
      \limsup_{N,L}\sum_{i\ne j}\frac{w_i w_j}{|z_i-z_j|}=o(T)
$$
则 (4) 成立。所有公式可同时加实窗倾斜并按自身归一。纯逐点与另扣 $\Gamma$ 的**概率律**恰好相同。

在 $\beta_\chi$ 的 XY 真谐波条件及共同 $c_*$ 下，取满足[原点阵 (1)](fractal.md#条件及结论)或[增长荷条件 (1)](packet.md#结论)的任意真实表，其 $\rho_k\rightharpoonup\rho$。用每点真二点单位及 $Y=X/k$，格距先于 $k$ 送极限。这时 (3) 正是该表未归一核的结论。不需先将全表压成固定数目的宏观点，也不需逐端作稀释。若要在 GG 侧使用完全相同的每个位置表，可以每个 $L,T$ 先取格距极限，把 $TL x_i$ 近似到足够精细的格上。若 $N,L$ 联动，须对实际放置后的点表检验 (1)。删去的确定因子不在未归一公式中自动消失。

## 宏观场的可积性

每个 $T$ 对任一绝对经验表的弱星聚点 $\mu_T$，有 $|\rho_T|\le\mu_T$。因 $\sum_i w_i^2\to0$，由开集下半连续性和 Fatou，按[环带证明 (6)](fractal.md#近似表的散度场)有
$$
        \int_0^\delta D_{\mu_T}(r)^{1/3}\frac{dr}{r}
             \le\liminf_{\text{所选列}}
                \int_0^{2\delta}D_{N,L,T}(r)^{1/3}\frac{dr}{r},
$$
$D_{N,L,T}$ 为 (1) 括号内的非对角和，$D_{\mu_T}(r)$ 在连续表上包含对角。先将积分限于固定的正下端以上即可。故 $\mu_T$ 无原子，且 $V_{\rho_T}\in L^{3/2}$。若所给端点控制对 $T$ 一致，则小半径场的 $L^{3/2}$ 尾一致可去，截断的核在弱星极限下局部一致收敛，远处由中性有 $O(|x|^{-3})$ 界，即有强收敛。特别允许任何[正维点表 (2)](fractal.md#条件及结论)的极限，并允许非整数的维数。

## 两次缩放的负对数

(1) 蕴含[标量逐点的 Dini 条件](../step/atom.md#荷量和局部集中)，因为相同非对角和的平方根受三分之一次幂乘常数控制。由该页[式 (11)](../step/atom.md#真实配分的逐点乘子)，每个固定 $T$ 的 $\Xi^{\rm sub}$ 费用为[整表第二次缩放 (1)](stability.md#结论)加
$$
             \lambda\int|V_{\bar\rho_T}|^{3/2}
                         =\lambda\int |V_{\rho_T}|^{3/2}.
$$
$\bar\rho_T$ 是按 $x\mapsto Tx$ 的推前。无原子故没有其它有限项。记 $V_T=V_{\rho_T}$，两项抵消后内层的费用为
$$
          \mathcal J_T(v)
             =\frac{\|v-V_T\|_2^2}{2CT}
                               +\int T^3J_t(v/T^2),
                          \qquad\operatorname{div}v=\rho_T .
                                                                    \tag{5}
$$
允许 $V_T\notin L^2$。$v-V_T$ 必须平方可积，不满足条件取无穷。

由小源条件和[余项增长](growth.md#结论)，有
$$
     0\le T^3 J_t(z/T^2)\le K |z|^{3/2},\qquad
         T^3 J_t(z/T^2)\to a_*|z|^{3/2}
$$
于紧集一致，且在 $0<|z|\le T$ 时相对误差一致趋零。故 (5) 等紧地 $\Gamma$ 收敛至 $\mathcal J_\rho$。给出具体论证。对 $|v|\le c T^2$，固定 $c$ 充分小，余项至少为 $(a_*/2)|v|^{3/2}$。其余部分若 $|v|\le2|V_T|$ 由 $V_T$ 的三半次积分控制，若 $|v|>2|V_T|$ 则由 (5) 的二次项控制。因此有共同比较
$$
                  \int |v|^{3/2}\le K\left(1+\mathcal J_T(v)\right).
$$
有界费用列可抽 $L^{3/2}$ 弱极限，散度正确。在 $|v|>T$ 的部分一次积分至多 $K T^{-1/2}$，删去它不改弱极限，低值余项的相对误差即给下界。反向给 $v=V_\rho+u$ 且 $u$ 无散，先用紧支光滑单位核磨光 $u$ 到 $u_j\in L^2\cap L^{3/2}$，以 $V_T+u_j$ 作试值。固定 $j$ 时二次项消失。余项由 $L^{3/2}$ 强收敛和统一三半次上界给积分收敛，再送 $j$ 即得恢复。实窗线性项在上述有界球连续，其增长可由三半次项吸收，故同样有极值和倾斜极限。

按[逐次开闭集的论证](critical.md#规范侧的传递)，上述变分极限即给 (3)。最后由格 Green 核 $|G_{\rm lat}(p)|\le K/(1+|p|)$，有
$$
      |\Gamma_{|z_i-z_j|>\delta_T}|\le
              \frac{K'}{T\delta_T}\left(\sum_i w_i\right)^2 .
$$
故可只扣给定短距项，或在 (4) 下全部撤去。对任一固定几何相似的稀疏表，是否能在两边都用纯点乘子，仍由这个交叉项判定。
