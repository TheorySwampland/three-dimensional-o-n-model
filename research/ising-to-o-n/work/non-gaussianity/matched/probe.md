# 任意逐点精度下的根闭迹与预测

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限整数 $N\ge3$。在偶周期磁化率端点 $\beta_*$ 先取该温度的周期热力学极限。假设 W，沿[分离磁链](../duplicate/mixed.md)的 $3/2<\rho<2$ 宽二荷纪录取共同子列。以下把[微小近场](../blocktilt/probe.md)推广至此列及含有强报告的资料。

## 任意精度的上界

取 $y_R/R\to y$，在确定格点集 $B_R$ 报告
$$
       O_i=\sqrt{t_i}\,s_i+Z_i,\qquad 0\le t_i<\infty ,
$$
$Z_i$ 为独立标准 $N$ 维高斯。允许另取 $t_i=\infty$ 表示精确给定 $s_i$。每个 $R$ 可先取 $B_R$ 有限。设在 $B_R/R$ 与根之间有固定坐标面且两边距面有固定正底。用 $\mathcal F_R$ 记所有报告，置
$$
 \begin{aligned}
    X_R(y_R)&=\sqrt{2/g_R}\,s_{y_R},&
    D_R(y_R)&=(s_{y_R}s_{y_R}^\top-I/N)/b_R,\\
    m&=\mathbb E[X_R(y_R)\mid\mathcal F_R],&
    D&=\mathbb E[D_R(y_R)\mid\mathcal F_R].
 \end{aligned}
$$
普通根闭迹按概率 $\mathbb P_{y_R y_R}$ 取样，$T_i$ 为该路在 $i$ 的实际时间，即[沿路半径](../../continuity/noisy-path.md#一条带削弱参数的路)的 $1-p_i^2$。记
$$
     P_R(t)=\mathbb E_{y_R y_R}
                      [1-\exp\{-\tfrac12\sum_{i\in B_R}t_i T_i\}],
                  \qquad \infty\cdot0=0 .
$$
任取一个固定实单位向量 $n$。有
$$
 \boxed{\quad
      P_R(t)/b_R
       \le N\mathbb E\,\lambda_{\min}
           \left(\left.[\tfrac\alpha2 mm^\top-D]\right|_{n^\perp}\right)
               +o(1)
       \le \tfrac{N\alpha}2\mathbb E (m^1)^2+o(1).
       \quad}                                                       \tag{1}
$$
下标 $\min$ 取二次型在指定子空间上的最小特征值。上界中的 $o(1)$ 先取周期体积上极限，再在纪录上趋零。这里 $t_i$ 可随格距任意改变。第二个不等号直接在 $n^\perp$ 取一条确定方向。没有要求 $G^2$ 局部可积，亦没有假设 $b_R/g_R$ 的正下界。

## 近场平移

取真面 $\Pi_0$ 分隔根与报告，根在正侧。沿朝面的法向把 $y$ 平移 $3\delta$，在新中心的 $\delta$ 球内取一个非负光滑窗 $f$，使得
$$
         G(y,f)=1,\qquad G(f,f)=O(\delta^{2-\rho}) .
$$
用固定光滑概率密度缩放，由 $G(4\delta)\gtrsim1/\delta$ 及 $G(r)\lesssim r^{-\rho}$ 即得。令 $h>0$ 固定，$W_R=e^{h n\cdot X_R(f)}$，窗求和带 $R^{-3}$。按体积、格距、$\delta\downarrow0$ 的顺序，有
$$
 \begin{aligned}
     M&=\mathbb E[W_R X_R(y_R)\mid\mathcal F_R]
            =m+hn+o_{L^1}(1),\\
     A&=\mathbb E[W_R D_R(y_R)\mid\mathcal F_R]\\
      &=D+\tfrac\alpha2
                 [h(nm^\top+mn^\top)+h^2nn^\top]_0+o_{L^1}(1).
 \end{aligned}                                                       \tag{2}
$$
下标零表示去迹。说明如何在宽纪录上证明第二行。先给定零面，再收缩到报告。另放一张真面 $\Pi_s$ 隔开根和 $f$，$f$ 位于 $(0,s)$ 带内。记
$$
    p_a=\Pi_a X_R(y_R),\qquad
    C_a=\Pi_a D_R(y_R),\qquad
    Y_R=C_s-\tfrac\alpha2[p_sp_s^\top]_0 .
$$
$Y_R$ 对各固定 $\delta$ 有全部固定阶有界矩。在 $\Pi_0(W_R D_R(y_R))$ 内可用 $C_s$ 代替点张量。按[余张量的反射式 (3)](../frame/predict.md#所需的反射内积)及[带内磁创新 (3)](../frame/strip.md#命题)，
$$
      \Pi_0(W_R Y_R)=L\left(C_0-\tfrac\alpha2[p_0p_0^\top]_0\right)
                          +o_{L^1}(1),\qquad
      L=e^{h n\cdot\Pi_0 X_R(f)+h^2(G(f,f)-G(f,f^\theta))/2},
$$
$\theta$ 为零面反射。确实先用固定多项式，再用磁窗、磁预测的指数矩及 $Y_R$ 的二阶矩逼近指数。

对 $p_s$ 用[有序真面增量](../positive/mirror.md#有序平面之间的增量)。给定零面后，与 $X_R(f)$ 同取的磁增量在极限联合高斯，各分量用同一协方差。两增量的交叉协方差为
$d I$，$d=G(y,f)-G(y,f^\theta)$，因 $f$ 位于第二面以前。可先由固定平滑端取联合极限，再用跨第二面的反射二点去平滑，以高矩插值。于是
$$
 \begin{aligned}
    \Pi_0(W_R p_s)&=L(p_0+h d n)+o_{L^1}(1),\\
    \Pi_0(W_R[p_sp_s^\top]_0)
             &=L[(p_0+h d n)(p_0+h d n)^\top]_0+o_{L^1}(1) .
 \end{aligned}
$$
以上先固定 $\delta$，再用 $d\to1$ 和 $L\to1$ 于任意固定阶，后者由磁高斯极限、磁指数矩及 $G(f,f)\to0$ 给出。因 $p_0,C_0$ 在固定的零面上有一致高矩，得到 (2)。从有限周期到真面预测的取限同[点预测](../positive/gain.md#一点的两种预测)，面在周期图上并入相对的一面。证明只在固定两面上用投影和反射，最后到报告的收缩与精度无关。

## 留在报告外的路

记 $\mathbb E_h$ 为乘 $W_R$ 后的归一概率期望，报告通道保持原样。用 $K_h^\circ$ 和 $K_{h,\mathcal F_R}^\circ$ 分别表示倾斜后、再给定报告后不接场腿的单分量根路径质量。对任意单位向量 $a\perp n$，
$$
       K_h^\circ=\mathbb E_h(a\cdot s_{y_R})^2,\qquad
       N\,\mathbb E W_R\,
           (K_h^\circ-\mathbb E_h K_{h,\mathcal F_R}^\circ)
                                                \ge P_R(t) .         \tag{3}
$$
前式为[实场的空轴](../../continuity/real-wick.md#被标记的一条路)。后式按[报告积分 (2)](../../continuity/noisy-path.md#一条带削弱参数的路)逐条抽路。两个未归一的积分都用原路权乘同一余图外场因子，第二个另乘 $\exp\{-\sum_i t_iT_i/2\}$，其中精确报告删去一切触及它的路。余图因子是在由该路给出的半径 $p_i$ 下取近场指数均值，因余图翻号对称至少为一，故得 (3)。

取任意报告可测单位向量 $v\perp n$，置
$$
          u=\frac{(n\cdot M)v-(v\cdot M)n}
                       {\sqrt{(n\cdot M)^2+(v\cdot M)^2}}
$$
并在分母为零时取 $v$。因为 $u\perp M$，给定报告后的倾斜根均值在此方向为零，故 $K_{h,\mathcal F_R}^\circ$ 至少为这个分量的条件二次矩。代入 (3) 消去单位阵项，得到
$$
 \begin{aligned}
       P_R(t)/b_R
        &\le N\mathbb E\big(a^\top A a-u^\top A u\big)\\
        &\le N\mathbb E\big(\tfrac\alpha2(u\cdot m)^2-u^\top D u\big)
                                      +o(1).
 \end{aligned}
$$
第二步用 (2)、$\mathbb E D=0$ 和 $[u\cdot(m+hn)]^2\ge0$。最后才令 $h\to\infty$，由 (2) 和 $m$ 的一致紧性，$u-v$ 依概率趋零。由零面预测的高矩和条件 Jensen，$|m|^2,\|D\|$ 一致可积。可将 $u$ 换成 $v$。取最小特征方向得 (1)。

## 还缺什么

取 $t_i=2j v(i/R)/(R^3 b_R)$。按[分离多圈](../blocktilt/cluster.md)和[反射复制](../blocktilt/replicate.md)，若能在分层小盒的这些精度上把 (1) 最右边的预测代价压到近等势容量，就可去掉核辨认中的正比值假设。有限磁精度下[反侧预测](remote.md)已经给出线性回归，这里所需的磁精度却可能随 $g_R/b_R$ 发散。尤其把报告改为精确给定整张分面只得 $G(y-\theta y)$，没有小盒容量因子。
