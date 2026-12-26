# 直接补回外部半径的预测比较

研究推导，待复核。取三维最近邻 XY 在 $\beta_\chi$ 的零场自由态。用[真二荷包络](sparse.md)
$$
   a_R=X_R/R^3,\qquad
   B_R=\max_{1\le l\le R}(l/R)^\rho
                   \langle z_0^2\bar z_{le_1}^2\rangle^{1/2},
                 \qquad 3/2<\rho<3.
$$
$X_R$ 是全格普通点积二点的盒和。以下各个量都允许先在任意有限图上读取，只需各边为最近邻且强度不超过 $\beta_\chi$。用 $G$ 表该图普通二点，$G_{-T}$ 为删去点集 $T$ 后的二点矩阵，删点处取零。令 $V=Q_{LR}$，$L$ 固定，$N=|V|$，$Y=\mathbf1_V$。取非负表 $v\le Y$，其支撑距 $T^c$ 至少 $cR$，$c>0$ 固定。

## 两图与有向核

以每点不超过 $2v_i p_i^2/X_R$ 的速率按时间在根 $i$ [删除单层一圈](../current/background.md#只删一个角层)。保留整数背景，初态半径一、背景零。有向核记作 $K_s$，允许速率按公开的历史选择。对任意非负窗 $0\le f\le Y$ 和任意 $s\ge0$，有
$$
     \boxed{\qquad
       \frac{\mathbb E (G_{-T}(f,f)-K_s(f,f))_+}{N X_R}
                 \le C_{L,c,\rho}\,s\, X_R B_R .
                     \qquad}                                       \tag{1}
$$
不要求选中的圈都留在 $T$，也不要求底图只在固定倍数的有限盒中。

确实，在任意点 $j$，$K_s(j,j)=p_j(s)^2$。按[有向秩一损失和单项平方上鞅](../current/background.md#状态和结论)，
$$
  \mathbb E[1-p_j(s)^2]
       \le\frac1{X_R}\int_0^s\sum_i v_i
                    \mathbb E[K_t(j,i)K_t(i,j)]\,dt
       \le \frac{s}{X_R}\sum_i v_i G(i,j)^2 .                      \tag{2}
$$
第一式使用速率中的平方半径抵消秩一式的分母，第二式为 Cauchy。随机时钟可用固定总速率加空步，故对所有选根规则成立。$j\notin T$ 时，由[滑动红外](../../infrared/scale.md)与 Ginibre，在 $Q_{4(L+1)R}$ 内右边至多 $C s a_R$，距原点 $l\ge 4(L+1)R$ 时至多 $C s a_l^2/a_R$。

将 $f$ 除以 $\sqrt{NX_R}$ 得 $h$。由[有向窗的 Ginibre 下界](../current/background.md#状态和结论)及普通二点单调性，逐样本有
$$
                      K_s(h,h)\ge G_{-T,p(s)}(h,h).
$$
右边是确定删点图再按半径 $p(s)$ 削弱的**零背景**二点。只需补回 $T^c$ 中的半径。把窗端因子从 $p_j$ 补到一，代价至多
$$
         2\sum_{j\in V\setminus T}h_j(1-p_j)(G h)_j .
$$
由 $G h\le C_L\sqrt{a_R}$ 和 (2)，期望至多 $C s a_R$。

补回边强时，每条边的变动至多为常数乘两端 $1-p_j^2$ 之和。由[同号荷的逐边费用](sparse.md#单边费用只读临界图的一点)，只须对各点 $j\notin T$ 将 $1-p_j^2$ 乘
$$
  C H_{jj},\qquad H_{jj}=\left\langle z_j^2\bar Z_h^2\right\rangle_{\rm 全格}.
$$
这里补边前先将外腿恢复为原窗，沿途的同号上盖只在全强度格上计算。近区有 $H_{jj}\le C B_R$，故期望费用为 $O(s R^3 a_R B_R)$。若 $|j|_\infty\asymp l\ge4(L+1)R$，用同一[无限臂与普通二点的乘积](../drift/cone.md#小锥和两端)，因 $h$ 的总量为 $O(1/\sqrt{a_R})$，得
$$
       H_{jj}\le C B_l a_l/a_R,\qquad
       B_l\le C(R/l)^{1/2} B_R .
$$
后一式由[二荷的逐点尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)，将包络内的位置按是否大于 $R$ 拆开即可。故一层的期望费用至多
$$
              C s\, l^3 B_l a_l^3/a_R^2
                  \le C s X_R B_R (R/l)^{1/2}
$$
用到 $a_l\lesssim (R/l)a_R$。二进求和，连同端因子项，得 (1)。端因子项可吸收，因为 $R^3B_R$ 有正下界。

## 有号预测

若在所取列上 $X_R B_R\to0$，原图满足[有向行逼近](../current/flow.md#行逼近)的四点小量和二点无接触条件，则对任意 $|b|\le Y$ 支在距 $T^c$ 至少 $cR$ 的点、$0\le f\le Y$，有
$$
       \boxed{\quad G_{-T}(f,f)\le G(f-b,f-b)+o(NX_R).\quad}          \tag{3}
$$
取 $v$ 为 $b$ 支撑的指标，使用[正势的预解式](../current/flow.md#正势的预解式)的停行规则。对固定 $s>0$，(1) 及有向行逼近给
$$
       G_{-T}(f,f)/X_R
          \le f^{\mathsf T} A(I+s v A)^{-1} f +o_s(N)
          \le G(f-b,f-b)/X_R+N/s+o_s(N),\qquad A=G/X_R .
$$
末式是对角势配方。先取列极限，再送 $s\to\infty$。也可先在足够大的有限自由图上逼近全格及删点后的二点，再作上述估计，(1) 对外盒一致。

[包络幂降](../drift/record.md#每个前缀的平方泡图与普通增长纪录)给某个 $\rho$ 和 $\delta>0$ 使 $X_R B_R\lesssim R^{-\delta} X_R^2/R^3$。故 $X_R\le R^{3/2+\kappa}$、$2\kappa<\delta$ 的列无需核对整圈越界概率。若有普通 $1+\epsilon$ 下增长历史，还可在 (1)–(3) 中以真实二荷轴值平方根代替包络。并未证明所有无接触 Wick 列都满足 $X_R B_R\to0$。

若只在 $X_R B_R=O(1)$ 的列上，另可将 $c$ 的固定正间隙换成远距。令 $T$ 包含 $Q_{M R}$，$M\ge 8(L+1)$，则不再有端因子和近区项，(1) 右侧可改为 $C_{L,\rho}s X_R B_R M^{-1/2}$。这时仍须同时考虑扩大 $T$ 对预测左侧造成的影响。
