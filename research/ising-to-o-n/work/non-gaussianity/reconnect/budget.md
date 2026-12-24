# 小亏损区间的线性项与二次项

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态，先取热力学极限。将[固定间隔的三腿反射](fixed.md#结论)用于[平移二进划分](../summable/random.md)。每次合并只取随划分层数增长的间隔，消去该页线性项的对数及加性余项。

## 结论

恢复整数下标。沿用[平移二进划分](../summable/random.md#结论)的 $S_p,\|\cdot\|_p,w_j,h_j$，其中 $w_j=L[\chi(\cdot/2^j)]$，$h_j$ 为 $2^j$ 附近的非负光滑径向壳，连续牛顿势在内球等于 $1/2$。设 $p$ 为支在 $Q_{2^a/1000}$ 的任意格点概率。存在可和非负列 $\nu_j$，使所有充分大的 $b>a$ 上，令
$$
 \begin{aligned}
        m&=\sum_{i=a}^b\nu_i,\qquad l=\log(2+b-a),\\
        V_*&=\max_{a\le i\le b}
                           \left(\|w_i\|_p^2+\|h_i\|_p^2\right),
 \end{aligned}
$$
就有
$$
   \boxed{\quad
      \max_{a\le s<t\le b}\|w_t-w_s\|_p^2
                         \lesssim m(1+l^2 V_*^{1/2}).
           \quad}                                                   \tag{1}
$$
特别在 $\max_i p_i\le C_*2^{-3a}$ 时，
$$
   \boxed{\qquad V_*\lesssim_{C_*} m+l^4m^2 .\qquad}                 \tag{2}
$$
这里 $m$ 不需要任何随区间长度变化的附加余项。若 $m\le l^{-4}$，(2) 直接为线性估计。若 $m\asymp l^{-2}$，(2) 仍可为常数量级。

## 对两段的输入

将[原可和列](../summable/random.md#相邻增量和短段)加上
$\widehat\eta_{2^j}^2=\sum_t2^{-|j-t|/4}\eta_{2^t}^2$ 得 $\nu_j$，按前文的几何常数作一次放宽。记 $X_{[s,t)}=w_t-w_s,\ x_I=\|X_I\|_p$，
$\nu(I)=\sum_{i\in I}\nu_i$。空段记零。相邻上界和同层壳比较给
$$
                x_{[i,i+1)}^2+\|h_i-w_i\|_p^2\lesssim\nu_i .
$$
若 $I=[s,t),\ J=[c,d)$，且 $g=c-t\ge g_0$，$g_0$ 为固定充分大整数，则
$$
     \boxed{\quad
      |S_p(X_I,X_J)|
         \lesssim\left[
                 V_*^{1/4}x_I+2^{-g/32}(x_I+\sqrt{\nu_t})
                  \right]\sqrt{\nu(J)} .
            \quad}                                                  \tag{3}
$$
事实上在[固定比例间隙 (1)](fixed.md#结论)取 $u=2^s$、外半径 $2^t$、镜距 $D=2^{c-4}$，用 $2D$ 附近的 $h_{c-3}$。该页只需 $h_D$ 覆盖距 $2D$ 轴点 $O(R)$ 的小盒，取 $R/D$ 充分小，用 $h_{c-3}$ 在半径 $[0.98,1.02]\cdot 2D$ 上有正下界即可。于是第三阶型至多为 $C x_I^2 V_*^{1/2}$，而 $(2^t/D)^{1/16}\lesssim2^{-g/16}$。六面界由[远面传播](../../continuity/prediction.md#结论)传到所有更远的整面，再用[球壳通量比较](flux.md#证明)及
$\langle Y\bar z_{X_J}\rangle=-2S_p(X_I,X_J)$，即得 (3)。

## 每一级使用自己的间隔

固定任意非空子段 $K$。令 $2^h$ 为不小于 $4(b-a)$ 的最小二次幂，取均匀整数 $U\in\{0,\ldots,2^h-1\}$。将
$$
              [U+k2^j,U+(k+1)2^j),\qquad k\in\mathbb Z ,
$$
与 $K$ 相交，非空部分组成 $\mathcal P_j$，$0\le j\le h$。所有级使用同一平移。令
$$
         A_j=\mathbb E_U\sum_{I\in\mathcal P_j}x_I^2,\qquad
                  B^2=m+\max_{0\le j\le h} A_j .
$$
$A_0\lesssim m$，末层至多两段，故 $x_K^2\le 2 A_h$。

从 $j$ 到 $j+1$，每对相邻且都非空、即将合并的子段 $I,J$，取 $I$ 的末 $g_j=g_0+j$ 项为 $G$，不够长则取全部。$I'=I\setminus G$ 若非空，令 $t$ 为其右端点。由 (3)，
$$
 \begin{aligned}
   |S_p(X_I,X_J)|
     &\lesssim
        \left[(V_*^{1/4}+2^{-g_j/32})(x_I+x_G)
                       +2^{-g_j/32}\sqrt{\nu_t}\right]\sqrt{\nu(J)}
                        +x_G x_J .
 \end{aligned}                                                       \tag{4}
$$
$I'$ 空时只需最后一项。每一层的各个 $t$ 互异，所以该层 $\sum_t\nu_t\le m$。同时
$$
        \mathbb E_U\sum_G x_G^2
            \lesssim g_j\,\mathbb E_U\sum_G\nu(G)
            \lesssim g_j^2\, 2^{-j}m .                             \tag{5}
$$
第一步只用相邻项的半范数三角及 Cauchy。第二步因为对每个位置，进入 $G$ 要求在随后 $g_j$ 步内有一个长度 $2^j$ 的网格切点，其概率至多 $g_j2^{-j}$。在最初几层该上界可以大于一，不影响按 $j$ 求和。

对 (4) 在配对和 $U$ 上 Cauchy，用 (5) 与 $V_*\lesssim1$，得
$$
          A_{j+1}-A_j
              \lesssim B\sqrt m
                   \left(V_*^{1/4}+2^{-g_j/32}+g_j\,2^{-j/2}\right).
$$
后两列可和，按 $j$ 相加到最大值所在层，
$$
                    B^2\lesssim m+B\sqrt m(1+l V_*^{1/4}).
$$
吸收一次项即得 (1)。若 $p$ 有所说高度界，按[四枚体积窗](../summable/average.md#两对变量的正性)有 $\|w_a\|_p^2\lesssim \nu_a$，用 (1) 及同层壳比较得
$V_*\lesssim m(1+l^2V_*^{1/2})$。再吸收一次即为 (2)。
