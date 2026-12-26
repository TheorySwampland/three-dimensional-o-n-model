# 有方向局部源的高层替换

**研究推导，待复核。** 用[平滑局部权重](envelope.md)及[恒源下逐层修复](descent.md)。参数、共同容许周期和定向网格如该两页。仍在原齐次未加源的正增广律 $\mathbb P$ 上写积分，热场中心可先取同一体积零质量差的均值。

## 结论

写
$$
         U=R H\cdot K+\sum_Q\phi_\delta(u_Q,y_Q) .
$$
盒子可取相同的平移模板，不需反射对称。以下对一份固定有限模板族任意指定模板也成立。定义 $U_j$ 只在[全窗口 $E_j$](descent.md#结论)上使用。保留恒源原值，热窗按[熵逼近](../diagonal/entropy.md#结论)用
$$
      \mathcal T_j(f)=S_j^\flat(f)-\mathbb E_0 S_j^\flat(f),
$$
磁通按 $J=c_eY,\ c_e=e/(2\pi)$ 用
$$
        \mathcal J_j(v)=c_e a_j^{3/2}\sum_p v_{\perp p}(y_p)
                                     \sigma_p X_j(p) ,
$$
其中 $y_p$ 为第 $j$ 层面心，$\sigma_p$ 为星号方向符号。$X_j$ 直接用终点主角除以 $g_j$。保留热插入的轨道及其中心均取无源零增量基线。取 $j=N$ 时直接用 $U_N=U$。$U_h$ 在终点窗口上用同一表达式及[整数周期](constant.md#在共同高度上读取周期)。有
$$
  \boxed{\qquad
     \left|\frac1V\log\mathbb E e^U
          -\frac1V\log\mathbb E[\mathbf1_{E_h^+}e^{U_h}]\right|
             \le C_\delta(\ell_h^{-\beta}+V^{-1}) .
   \qquad}                                                         \tag{1}
$$
$E_h^+$ 即[全成功及更窄终点](descent.md#结论)。严格按固定 $\delta>0$ 后取 $h$ 充分大，每个 $N>h$ 环面充分大。没有让 $\delta$ 与最高层联动。实际使用时先在 $\phi_\delta$ 下过极限，再将 $\delta$ 送零。

## 熵参数不预先限制

对每一固定 $p>0$，
$$
                     \log\mathbb E e^{p|U|}\le C_p V.              \tag{2}
$$
恒源用[全层二次界](packing.md#一份同时的面惩罚)。各盒上用 Lipschitz 界后只余绝对值的一次和，把每个槽的两种符号展开，选择数至多 $e^{C V}$。每个总测试有一致上界，磁源系数平方和 $O(V)$，热源用[有限环面热窗估计 (3)–(4)](../gauge/thermal.md#从压强到全部紧支窗)，用 Cauchy 分开即可。特别 $\log\mathbb E e^U\ge-CV$。

若概率 $\mu$ 支在 $E_j$，有
$$
      \mathbb E_\mu|U-U_j|
         \le C a_j^{1/24}
                         (V+\operatorname{Ent}(\mu\mid\mathbb P)).
                                                                    \tag{3}
$$
说明[同时逼近式 (2)](../diagonal/entropy.md#结论)的两个细节。首先，热场部分在该页证明中只有相对熵和 $V$ 的一次组合。以 $D_\mu=\operatorname{Ent}(\mu\mid\mathbb P)$ 记，换回零增量后至多 $2D_\mu+C V$。每个 $i\ge j$ 的步涨落总误差至多 $C a_i^{1/10}(V+D_\mu)$。小规范失败盒期望数至多 $C a_i^{3/4}(V+D_\mu)$，每个失败盒代价至多 $C a_i^{-41/60}$。其余确定项每盒 $O(a_i^{1/24})$。将这些几何尾相加给 (3) 的热插入部分。理想核与实际核可以共用全部噪声，在 $E_j$ 上所需的 $j$ 及更细层恰为实际读数。

其次，磁通误差要避免在 $j$ 靠近 $N$ 时损失 $\epsilon/a_j$。把 $\mathcal J_j$ 沿真面平均展开到最细层。由[五进平均的列和](packing.md#一份同时的面惩罚)，提取 $\epsilon^{3/2}$ 后每枚面上的测试是附近 $C a_j$ 内粗面测试值的凸组合。由 Lipschitz 性，测试之差一致 $O(a_j)$，若用对偶边平均也如此。仍在各盒内，故全部磁通误差绝对值和乘 $a_j^{-1}$ 在原律的对数矩至多 $CV$，再用熵不等式即得。这个估计没有把过渡到 $j$ 层的实际表当作无条件高斯场。

## 限制积分的双向比较

取任意 $0\le W\le\mathbf1_{E_j}$，可以含其它层的指标、惩罚和任意剩余限制。令
$$
           Z=\mathbb E[W e^U],\qquad
           Z'=\mathbb E[W e^{U_j}] .
$$
若 $Z$ 或 $Z'$ 其中一个至少为 $e^{-A V}$，则在 $j$ 充分大时
$$
          |\log Z-\log Z'|\le C(1+A)a_j^{1/24} V .                 \tag{4}
$$
以有下界的那一份的归一概率为 $\mu$。因为 $W\le1$，有
$$
       D_\mu\le A V+\mathbb E_\mu |U|
                             +\mathbb E_\mu |U-U_j|
         \le (A+C)V+\tfrac12D_\mu
                             + C a_j^{1/24}(V+D_\mu)
$$
由 (2) 和 (3)。固定有限格上熵有限，用有界的终点读数或原实指数矩即可。吸收后得 $D_\mu\le C(1+A)V$。用 Jensen 即得另一份的对数下界，只多 $C(1+A)a_j^{1/24}V$。再从另一侧用同一论证，得到 (4)。

## 逐级处理

取[实面惩罚](packing.md#一份同时的面惩罚)及同一 $\gamma=C_1\ell_h^{-\beta}$。用 $P_\delta$ 代替恒源倾斜概率。由 (2)，$D(P_\delta\mid\mathbb P)\le C V$，故 $\mathbb E_\delta B_{[h,N]}\le C V$。再用 (2) 及 Cauchy，把[大周期截断 (2)](packing.md#一份同时的面惩罚)的 $B_*$ 取大即可有 $P_\delta(\mathcal K)\ge1/2$。全部理想标量的强制仍由[标量限制 (3)](packing.md#预先限制所有理想标量)的证明得到。确实[平滑实权的逐点矩 (2)](envelope.md#结论)足够使用，其中的对数幂额外损失可并入尾。改变最细标量时 $\phi_\delta$ 的附加代价至多 $C\epsilon^2$ 乘这些改变坐标的模长平方和及数目，也被原来的编码费用估计覆盖。

把[逐层限制及新限制](descent.md#从一层停止到下一层)记为 $W_j,W'_j$，即抽去期望号后的指标与惩罚，$W_N$ 按该页的单独约定。对固定 $j$ 先用 $e^{U_j}$ 作权重。按[同一高度的修复比较 (4)](descent.md#面代价与编码)有
$$
       \log\mathbb E[W_j e^{U_j}]
         \le \log\mathbb E[W'_j e^{U_j}]
                         +(2\eta_j+C a_j^{-3}e^{-c\ell_j^2})V .    \tag{5}
$$
需说明对附加权重的支付。

* 磁通读数的改变至多 $C a_j^{3/2}\|\Delta X_j\|_1$，可用任意小固定份的负差平方及 $C a_j^3 k$ 支付，$k$ 仍为修复记录数。原恒源不变。
* 最细热窗不变。其余热插入用[折叠读数](../diagonal/localize.md#定义)，每站只读半径 $O(\ell_j)$ 的球，故受影响的根数至多 $C k\ell_j^3$。由[插入定义和界 (3)](../diagonal/insertion.md#定义与场界)，每个根在全部盒的绝对代价至多 $C a_j$，因为只读该粗胞下的测试，且折叠后归一输入有界。加法中心精确相消。

$\phi_\delta$ 的 Lipschitz 常数固定，所以原阈值比较仍成立，可放大 $C_1$ 并统一缩小 $\beta$。不改变 $W_j,W'_j$ 的几何条件。

现在从原 $e^U$ 下的 $W_N$ 积分开始。每步用 (4) 换成 $e^{U_j}$，用 (5) 改到 $W'_j$，再用 (4) 换回 $e^U$，最后用 $W'_j\le W_{j-1}$，末步直接用 $W'_{h+1}\le\mathbf1_{E_h^+}$。所有起始积分的每体积对数已有固定下界 $-A_0$。在 (4) 中先留 $A=A_0+2$，因为 $\sum_{j\ge h}a_j^{1/24}$ 及 (5) 的尾和趋零，对 $h$ 充分大，这些步骤的总损失小于一。因此逐步下界保持，(4) 的前提不是额外假设。得到
$$
       \mathbb E[\mathbf1_{E_h^+}e^U]
                     \ge \tfrac12 e^{-C_\delta\ell_h^{-\beta}V}
                                                       \mathbb E e^U .
$$
反向直接用指标至多一。最后在 $E_h^+$ 上再用一次 (4) 得 (1)。
