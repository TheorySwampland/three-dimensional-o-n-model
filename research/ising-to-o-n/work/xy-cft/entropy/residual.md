# 盒内任意有界单点读数只留常数、磁腿与异副本双腿

三维最近邻零场自由 XY，$\beta_\chi$。设 $G(x)=\mathbb E z_0\bar z_x$，$z_i=e^{\mathrm i\theta_i}$，$X_L=\sum_{Q_L}G$，$u_L=X_L/L^3$。取边长 $O(L)$ 的点表 $I$。只要求在所用尺度上有
$$
       u_s\le C (L/s)^p u_L\qquad (1\le s\le L),
                      \qquad 1<p<3/2 .                              \tag{1}
$$
[非零全格距极限](../normalization.md)下因[严格端点](../endpoint/strict.md)，$p$ 可取 $2\Delta$ 与 $3/2$ 之间的任一数。此外由[盒和的严格上极限 (2)](../drift/power.md)，可以不设全列而取 $X_L/L^{3-p}$ 的向前纪录，$p$ 充分接近 $3/2$。此处不要求标准柱曲率有界。

给定固定 $k$ 份独立样本。各点任选 Borel 函数 $|f_i|\le1$，读这 $k$ 份样本在该点的角度。令 $f_i^0$ 为在 $k$ 圆乘积 Haar 下的 Fourier 投影，保留

* 常数；
* 任一份样本的单个 $\pm1$ 频率；
* 两份不同样本各一个 $\pm1$ 频率。

同一份样本上的 $\pm2$ 项不保留。则存在 $\epsilon>0$ 使所有实数 $n\ge1$ 有
$$
    \boxed{\qquad
       \left\|\frac1{X_L}\sum_{i\in I}(f_i-f_i^0)\right\|_n
                            \le C L^{-\epsilon} n^{1-\epsilon}.
             \qquad}                                                \tag{2}
$$
每个函数都允许依赖格距。特别地只用一份样本时，所有高角谐波的总和在磁化率单位上按幂消失，并有严格的阶乘增益。两份不同样本的磁腿乘积在此单位通常不能删除。

## 单行和的精确单位

记 $d_{ij}=1+|x_i-x_j|_\infty$，$g_q(i,j)=u_L(L/d_{ij})^q$，$R_i(q)=\sum_{j\ne i}g_q(i,j)$。在 $n$ 个独立均匀位置的盒积分中，对 $0<q<3/2$ 有
$$
            \mathbb E_{\rm pos}\prod_{i=1}^n R_i(q)
                                \le (C_q n u_L)^n .                  \tag{3}
$$
这里没有对数损失。用[早邻居计数 (5)](order.md)取 $q/3<\vartheta<1/2$。把每行分成二进距离 $r$，其半径 $r$ 中的其它槽数按二次幂 $j\le n$ 分档。先把乘积展开，每槽直接对各档求和，概率用该计数估计。每行需支付的量至多
$$
 C u_L\sum_{r\le C L} (L/r)^q
       \sum_{j\le n} j\min\left(1,\frac{C n r^3}{j L^3}\right)^\vartheta
    \le C' n u_L\sum_{r\le C L}(r/L)^{3\vartheta-q}.
$$
两个和都只取二进档。末式有界于 $C_q n u_L$。对落在同格点的不同槽也适用，因为最小距离档为一。

## 一枚真二荷必须同时抽出两条路

在一份样本上给位置表带整数荷 $m_i$，$2\le|m_i|\le M$。反号允许随槽改变。选定某个正槽 $i$ 的两枚正腿。用[两腿一起抽取的复配对](../../non-gaussianity/saturation/newton/moment.md#算一枚二荷时保留三点)，每种指定的两个负伙伴 $j,k$ 至多收取
$$
                   H_{x_j x_k}(x_i)
                   =\mathbb E z_{x_i}^2\bar z_{x_j}\bar z_{x_k}
$$
乘抽掉这四枚标签后的原矩。伙伴须是不同标签，允许位置相同。具体地，在原系数与真空叠加后的定向展开中，在一份定向上为全部带标签开迹配对，同时反转这两枚正腿出发的开迹。指定伙伴后可逆，点的配对分母不变。放开逆向匹配限制，得到上面两个因子的乘积。余下原矩还可继续使用同一不等式。

对所有正槽各取两腿依次抽取，伙伴只从初始负槽中取。由[全方向相对幂降 (1)](../drift/cone.md)，取 $\alpha>0$ 足够小使 $p+\alpha<3/2$。由 (1) 及[轴向盒和界](../../infrared/scale.md)，
$$
 H_{x_j x_k}(x_i)
     \le C\min(d_{ij},d_{ik})^{-\alpha}G(x_i-x_j)G(x_i-x_k)
     \le C L^{-\alpha}
           \left[g_{p+\alpha}(i,j)g_p(i,k)+
                   g_p(i,j)g_{p+\alpha}(i,k)\right].
$$
每个负槽至多提供 $M$ 枚标签。因此每个正槽付 $C M^2 L^{-\alpha}R_i(p)R_i(p+\alpha)$，最终余矩只取模上界一。交换荷的符号再证一次，取几何平均，即
$$
      \left|\mathbb E\prod_i z_{x_i}^{m_i}\right|
       \le (C M L^{-\alpha/2})^n
                   \prod_i [R_i(p)R_i(p+\alpha)]^{1/2}.              \tag{4}
$$
对位置用 Cauchy 和 (3)。取偶数阶展开模矩再向上取整，得到 $2\le |m|\le M$、$|c_i|\le1$ 时
$$
           \left\|X_L^{-1}\sum_{i\in I} c_i z_i^m\right\|_n
                     \le C M L^{-\alpha/2} n .                       \tag{5}
$$
(4) 也允许用不同的 $m_i$。在固定多副本的单谐波项中，只要有一个分量的荷绝对值至少二，便可在这一份样本用 (4)，其余各份只取模上界一。因此 (5) 对该多副本谐波同样成立。

## 三份以上的单腿

另有一类谐波只有单腿，非零分量数 $h\ge3$。选 $1<\gamma<\min(h/2,3/(2p))$。按[随机排序 (3)](order.md)同样给每行收取 $\min(1,C R_i(p))^{h/2}$。由 (3) 的证明，把每行 $R_i(p)$ 改成 $R_i(p)^\gamma$，仍得到
$$
          \mathbb E_{\rm pos}\prod_i R_i(p)^\gamma
                                  \le (C n u_L)^{n\gamma}.
$$
例如取 $p\gamma<q<3/2$。将 $R_i(p)$ 按距离档拆开，对 $r$ 档使用总和有界的权 $(r/L)^{(q-p\gamma)/(\gamma-1)}$ 作 Jensen，取 $\gamma$ 次幂后支付距离因子 $(L/r)^q$。再按占数分档，(3) 中的 $j$ 换成 $j^\gamma$ 即可。由此 $\|F/L^3\|_n\le C(n u_L)^\gamma$，$F$ 记该谐波的加权和。

由 (1) 有 $u_L^{-1}\le C L^p$。对 $n\le u_L^{-1}L^{-\delta}$，以上已给 $\|F/X_L\|_n\le C n L^{-\delta(\gamma-1)}$。其余阶数可不使用全列一臂。事实上，同一估计对任意先验独立的三份或更多份样本，在较高阶还可借每层的局部中心化。在此给出只使用 (1) 的办法。

因为 $\mathcal T_s=O(s)$，由[正场 Ward 估计](../../large-charge/arm.md#优化外场与临界意义)，外边界全固定的磁化 $W_{5s}$ 至多 $C\sqrt{u_s(1+\mathcal T_s)}$。该估计用内盒常向正场和无场协方差的二次上界，不用标度律。由[磁化的严格上幂](../../large-charge/magneticpower.md)，$u_s\le C s^{-1-\xi}$，故 $W_s\le C s^{-\xi/2}$。单腿跨 $h$ 份样本的乘积给定各样本半径 $s$ 盒外时，预测模至多 $C s^{-h\xi/2}$。据[排序高阶证明 (7)](order.md#向较高阶接力)，
$$
              \|F/L^3\|_n
                  \le C L^{-h\xi/8}+C\sqrt n\, L^{-9/8}.
$$
对 $u_L^{-1}L^{-\delta}\le n\le u_L^{-1}L^\delta$ 取 $\delta$ 充分小，上界至多 $C L^{-2\delta}$。更高阶直接用 $\|F\|_\infty\le C L^3$。由此三份以上的单腿也有 (5) 型界，常数可随固定副本数变化。

## 全部频率和可测函数

按奇偶类拆分点表。给定互补类后，每点的 $(f_i-f_i^0)$ 减去其条件均值是独立有界中心化变量，故这部分的和除以 $X_L$ 后 $n$ 阶范数至多
$$
                C_k\sqrt n\, L^{p-3/2}.
$$
条件均值的 Fourier 展开对每份样本使用局部 von Mises 密度。因场长至多 $6\beta_\chi$，该密度的第 $j$ 个系数模至多 $C^{|j|}/|j|!$。给定多指标 $m$，原函数的各点 Fourier 系数模至多一。其对应的条件和先用 (5) 及上一节的估计，再用条件 Jensen，有
$$
        \|F_m/X_L\|_n\le C_k(1+|m|_1)n L^{-\delta_0}
$$
某 $\delta_0>0$ 一致于 $m$。另一方面有确定上界 $C_k L^p C^{|m|_1}/\prod_j |m_j|!$。取前者 $1-\epsilon$ 次幂，后者 $\epsilon$ 次幂，选 $\epsilon$ 充分小使 $-\delta_0(1-\epsilon)+p\epsilon\le-\epsilon$。所得级数对全部多指标可求和，证明 (2)。这里不需要原来的 $f_i$ 有任何 Fourier 绝对收敛性。

本页也给出匹配原角的另一种估计。以两份独立样本的局部条件密度作为输入，[全部高谐波重叠](joint.md#以有限荷和局部余项替代强一臂)正是同一式先按奇偶类再给定互补类的条件投影，亦可逐谐波按 (5) 求和。它除以 $X_L$ 后可用 (2)，从而 (3) 的线性矩阶因子还可降到严格小于一的幂。
