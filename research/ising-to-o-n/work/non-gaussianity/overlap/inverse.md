# 条件磁协方差在逆磁核下的发散

**研究推导，待复核。** 同[一步余协方差](remainder.md)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点、周期极限、W 及 $3/2<\rho<2$ 的宽二荷纪录。设磁谱含至少两个支撑点。一步散度的非零极限仍可由各定宽二差在极限中趋零来检测。下文给这个差额的矩阵范数代价。

## 同一盒中的两张表

$\Pi_R$ 给出一张真面的全部自旋。固定闭立方盒 $D$ 在该面的定标开侧，与面有正距离。所有矩阵在盒内 $R^{-1}\mathbb Z^3$ 点列上使用通常的欧氏范数。沿用 $X_R(i)=\sqrt{2/g_R}\,s_i,\ Z_i=X_R(i)-\Pi_R X_R(i)$，格点变量 $i$ 未除 $R$。令
$$
      A_{ij}=R^{-3}\nu(X_R^1(i)X_R^1(j)),\qquad
      D_{ij}^{\,\circ}=R^{-3}\Pi_R(Z_i^3 Z_j^2-Z_i^2 Z_j^3).
$$
$A$ 为确定的原图单色磁协方差，$D^\circ$ 为真面给定后的二色交叉协方差之差。$A$ 正定由有限点的满支撑即得。写 $S_p$ 为 Schatten 范数，$p' = p/(p-1)$。则
$$
  \boxed{\begin{aligned}
    \|A^{-1}D^\circ A^{-1}\|_{S_{p'}}&\longrightarrow\infty
       &&\left(2\le p<\infty,\quad 5-2\rho>3/p\right),\\
    \|A^{-2}D^\circ A^{-2}\|_{\rm op}&\longrightarrow\infty .
  \end{aligned}}                                                    \tag{1}
$$
两行均为依概率发散。特别地 $p=3$ 总可用；$\rho<7/4$ 时取 $p=2$ 给出 Hilbert–Schmidt 范数发散，可积纪录也在这个范围内。实际只要普通核在该盒有 $\rho$ 的上界即可，允许把 $\rho$ 改为任一满足上限的较大值。第二行为先按给定真面的资料各选两枚有号格点窗的结论，即
$$
          \sup_{f,h\ne0}
            \frac{|f^\top D^\circ h|}{\|A^2 f\|_2\,\|A^2 h\|_2}
                         \longrightarrow\infty
$$
于概率。两行结论可只用盒内的测试，窗无需伸到给定的真面。

## 一张有号边表

取非负非零 $\varphi\in C_c^\infty(\operatorname{int}D)$，写 $\varphi_i=\varphi(i/R)$。对 $l$ 个格距、$h=l/R$ 充分小，定义反对称矩阵
$$
        (K_l)_{i,i+le}=\frac{\varphi_i-\varphi_{i+le}}{2h^2},
                       \qquad e\in\{\pm e_1,\pm e_2,\pm e_3\} ,
$$
余处取零。用实 Hilbert–Schmidt 配对。由[一步与固定比例](remainder.md#条件均值和余项)，
$$
 \begin{aligned}
     \langle D^\circ,K_l\rangle
         &= R^{-3}\sum_i\varphi_i C_{R,l}(i),\\
     \langle D^\circ,K_1\rangle
          &\Longrightarrow -\int\varphi(x) B(x)\,dx,\\
     \langle D^\circ,K_{\lfloor rR\rfloor}\rangle
          &\longrightarrow0\quad\text{于二阶，每个固定的小 }r>0 .
 \end{aligned}                                                       \tag{2}
$$
第一行的 $1/2$ 用两种定向相加消去。末行用紧集一致的二阶趋零，逐位置列成立即给一致性。第二行右侧无零点质量。事实上[散度公式 (5)](remainder.md#由散度得到一阶下界)给该随机量的方差严格正。它是两个独立高斯颜色之间的双线性式，在第一份上选一根方差一方向使其系数不恒零。这个系数为另一份的非退化高斯，故几乎处处非零。给定另一份及第一份余下的正交坐标，该式已有连续分布。

## 逆核检验只需正核估计

所需的一致界为
$$
 \boxed{\qquad
      \|A(K_l-K_1)A\|_{S_p}
             \lesssim_\eta h^\eta,\quad
      0<\eta<\min(2-\rho,\ 5-2\rho-3/p).
      \qquad}                                                      \tag{3}
$$
另有 $\sup_R\|A\|_{S_3}<\infty$。于是对 $D^\circ$ 的同一检验，分别用 Schatten 对偶及
$$
   \|A^2(K_l-K_1)A^2\|_{S_1}
            \le\|A\|_{S_3}^2\|A(K_l-K_1)A\|_{S_3}.
$$
若 (1) 中任一范数至多为给定的 $L$，则 (2) 末两行的格点差额绝对值至多 $C_\eta L r^\eta$，这里 $l=\lfloor rR\rfloor$。先送格距，再送 $r\downarrow0$，由无零点质量知这份事件的概率上极限为零。

## 格点核估计

证明 (3)。以下暂把点位都除以 $R$，写 $\delta=1/R,\ |x|_\delta=|x|\vee\delta$，核按体积元 $d_R x$ 即 $\delta^3$ 倍计数书写。$A$ 的核 $a_R(x-y)$ 满足
$$
            |\partial^\gamma a_R(u)|\lesssim |u|_\delta^{-\rho-|\gamma|},
                       \qquad |\gamma|\le2,                         \tag{4}
$$
格差除以步长。零阶在固定倍盒内用[宽纪录普通核](../twoplane/regular.md#结论)。离开固定格数后，按最大坐标留出正比例空带，两端点腿的反射平方仍有同阶上界。一次和二次差分别由[转移谱锥](../../continuity/prediction.md#跨空带的微分)支付。固定格数以内直接由零阶界。下文积分只到固定大盒，缩短空带与固定倍放大盒无关。

一张核若支在 $|x-y-v|\le Ct$ 上且模至多 $M$，$v$ 固定、$t\ge\delta$，则
$$
      \|\cdot\|_{\rm op}\lesssim Mt^3,\qquad
      \|\cdot\|_{S_2}\lesssim Mt^{3/2},\qquad
      \|\cdot\|_{S_p}\lesssim Mt^{3-3/p}.
                                                                    \tag{5}
$$
分别为行列和、平方和与奇异值插值。对 $a_R$ 的二进环取 $M=Ct^{-\rho}$，即得 $S_3$ 一致界。

将 $A K_l A$ 的核记为 $b_h(x,y)$。合并反向边，记 $a_x(u)=a_R(x-u)$，有
$$
 b_h(x,y)=\frac12\sum_{j=1}^3\int
   \frac{\varphi(u)-\varphi(u+he_j)}h
   \left[a_x(u)\frac{a_y(u+he_j)-a_y(u)}h
             -a_y(u)\frac{a_x(u+he_j)-a_x(u)}h\right]d_Ru .
                                                                    \tag{6}
$$
因 $\varphi$ 的支撑留有余量，所有非零边都在盒内。

先取 $|x-y|\le8h$。在 (6) 方括号中原点乘积抵消，按两个核的卷积有
$$
        |b_h(x,y)|\lesssim
                 h^{-1}\sum_{e=\pm e_j}|x-y+he|_\delta^{3-2\rho}.
$$
这是将卷积按到两奇点的较小距离分圈，使用 $3/2<\rho<2$。按每个平移后距离的二进档 $t\le 9h$ 套 (5) 并求和，费用为 $O(h^{5-2\rho-3/p})$。对 $b_\delta$ 在 $|x-y|\le8\delta$ 同算。在 $8\delta<|x-y|\le8h$，(6) 用 (4) 的一次差得 $|b_\delta|\lesssim |x-y|^{2-2\rho}$，在 (5) 中累加仍是所述费用。

最后设 $t=|x-y|>8h$。在 (6) 的差 $b_h-b_\delta$ 中得到
$$
                |b_h(x,y)-b_\delta(x,y)|
                            \lesssim h^{2-\rho}t^{-\rho}.            \tag{7}
$$
说明细节。在到 $x$ 或 $y$ 至多 $3h$ 的两球内分别估计两项。近处核的零阶和一步差分的一次积分至多为 $C h^{3-\rho},C h^{2-\rho}$，步长 $h$ 的差写成一步差的平均亦然。远核付 $C t^{-\rho}$ 或 $C t^{-1-\rho}$。在两球外，改 $\varphi$ 的差商只付 $O(h)$，乘原卷积至多 $C h t^{2-2\rho}$。改 $a_y$ 的差商用二阶格差，费用至多
$$
      C h\int_{|u-y|>3h,\ |u-x|>3h}
                  |u-x|^{-\rho}|u-y|^{-2-\rho}\,d_Ru
                 \lesssim h^{2-\rho}t^{-\rho}.
$$
按到 $y$ 的距离小于 $t/2$、到 $x$ 小于 $t/2$ 及其余外环切开即得，$a_x$ 的项交换坐标。这证明 (7)。把 (7) 在二进档 $8h\lesssim t\lesssim1$ 及有界的远档用 (5) 相加，费用至多 $C h^{2-\rho}\sum_t t^{3-\rho-3/p}$。允许任意小幂吸收临界对数，得到 (3)。
