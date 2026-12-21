# 厚壳平均在所有固定阶矩下的小梯度

取[较弱精度的厚壳](../speed/curvature.md)的三维临界 XY 自由态、正时间固定磁窗 $U=Z_R(w)$，$P$ 为给定过去真自旋的条件期望。取 $\Gamma_R=A_R^4\log^{3/2}(2+R)$，$H/\Gamma_R\to\infty$，$H\le R$，按其构造取一个固定宏观过去薄盒 $D$。记
$$
      Z_H=\sqrt{H/X_R}\,s_D+Z,\qquad
                            n_*=(H/\Gamma_R)^{2/3}
$$
其中 $Z$ 是独立标准实高斯。以下导数均对标准化的报告坐标取。

对固定 $\eta>0$ 和任意固定 $p\ge1$，有有界光滑的复读数 $h=h_R$ 使
$$
 \begin{gathered}
     \|h(Z_H)-PU\|_2\le\eta,\qquad
     h(e^{\mathrm i\theta}x)=e^{\mathrm i\theta}h(x),\\
   \boxed{\qquad
      \big\|\|D^k h(Z_H)\|_{\rm HS}\big\|_{2p}
                           \le C_p\sqrt{k!}/n_*
                         \qquad(k\ge1).
        \qquad}                                                     \tag{1}
 \end{gathered}
$$
复导数范数按实、虚平方求和。厚壳宽度的常数可先按 $p$ 选定。原来的[二阶矩小梯度](../transport/cost.md#从真自旋的读数到报告的梯度)只需望远镜求和，这里利用整组预测差是同一条鞅的增量。

## 交错增加报告与真自旋

对精度 $H/2$ 使用[厚壳构造](../speed/curvature.md#更弱精度的厚壳)，沿用该文 $D_i,M_i,T_i,T_i'$，基本壳宽改记为 $l$，壳数 $n=\lfloor L/l\rfloor\gtrsim n_*$。每次先给 $D_{i+l}\setminus D_i$ 的报告，再给这一壳的真自旋。已有的全部噪声在给定其信号后不再提供额外信息，所以依次得到的 $U$ 的条件期望为
$$
                 M_i,\quad T_i',\quad M_{i+l},\quad
                 T_{i+l}',\quad M_{i+2l},\ \ldots .
$$
因此
$$
                 \left\|\sum_i |T_i'-M_i|^2\right\|_p\le C_p .        \tag{2}
$$
这里只需离散鞅的平方函数估计。给出直接证明。对全体鞅增量 $d_i$ 置 $B_j=\sum_{i\le j}|d_i|^2$。对任意停止时刻 $\tau$ 有
$\mathbb E[B_{\rm end}-B_\tau\mid\mathcal F_\tau]\le\mathbb E[|U|^2\mid\mathcal F_\tau]$
由条件正交性。若 $p>1$，可将
$B_{\rm end}^p\le C_p\sum_j(B_{j-1}^{p-1}|d_j|^2+|d_j|^{2p})$
取期望。第一项按 $B_{j-1}^{p-1}$ 作离散分部求和，写成此前每次非负增量乘其后的平方和，用上述条件界便至多是
$\mathbb E[B_{\rm end}^{p-1}|U|^2]$。第二项至多为
$\mathbb E[B_{\rm end}(\max_j |d_j|)^{2p-2}]$，鞅极大不等式给 $\|\max_j|d_j|\|_{2p}\le C_p\|U\|_{2p}$。Hölder 吸收即得 (2)，因 $U$ 的固定阶矩由[复 Wick 界](../../sector/matching.md)一致控制。$p=1$ 直接用正交性。

由[带噪分隔](../speed/repeat.md#带噪分隔)，厚度常数取大后，$\|T_i'-T_i\|_2\le R^{-K}$，其中 $K$ 可取任意固定大数。再由条件 Jensen，$\|T_i'-T_i\|_{4p}\le C_p$。插值并对至多 $R$ 层求和，可在 (2) 中将 $T_i'$ 换成 $T_i$。

## 平滑并保留平方和

以 $\pi_B$ 表示投影到固定大圆盘，取独立于全部变量的标准高斯 $Z'$。报告 $Z_H$ 各坐标同时加 $Z'$ 再除以 $\sqrt2$，得到精度 $H/2$ 的报告。取
$$
          h(x)=\frac1n\sum_i
          \mathbb E_{Z'}\pi_B T_i\big((x+Z')/\sqrt2\big).
$$
每个 $T_i$ 只用本壳坐标。旋转等变性由联合旋转不变及投影等变给出。用 (2)、各 $M_i$ 对 $PU$ 的一致逼近及 $U$ 四阶矩，按[圆盘截断步骤](../posterior/shell.md#消去独立观测噪声)得到 (1) 的逼近。无须保留同一 $B$ 对所有 $\eta$ 可用。

对每个固定真自旋及 $x$，按[高斯平移的 Hermite 估计](../mirror/gradient.md#高斯平滑与各阶导数)，各个导数的第 $k$ 阶平方和可用 $k!$ 乘关于 $Z'$ 的条件方差控制。这里信号变量与噪声进入的系数相同，故链式法则不引入额外幂。用 $\pi_B M_i$ 作比较常数，且 $k\ge1$ 时不同壳的导数张量正交，得
$$
      \|D^k h(x)\|_{\rm HS}^2
       \le \frac{k!}{n^2}
          \mathbb E_{Z'}\sum_i
             \left|T_i((x+Z')/\sqrt2)-M_i\right|^2 .
$$
代入 $x=Z_H$，由条件 Jensen 和 (2) 得结论。

## 只留一段

对[薄壳检验](threshold.md)的 $v=H^{-\alpha}$，若只需 $p=1$，可选同一厚度 $\asymp vR$ 的壳段并改用 $H/2$ 的基本精度。令 $m=\lfloor v n\rfloor$，从完整的连续 $m$ 壳段中选一段使该段 $\mathbb E\sum_i|T_i-M_i|^2\le C v$。在定义 $h$ 时只平均本段的 $m$ 项。仍有 $\|h(Z_H)-PU\|_2\le\eta$，以及
$$
                \mathbb E\|D^k h(Z_H)\|_{\rm HS}^2
                               \le C k!/(v n_*^2).
                                                                    \tag{3}
$$
对固定 $p>1$ 可选同一段同时有 (2) 中平方和的 $p$ 次矩至多 $C_p v$，因为各段的 $p$ 次幂之和不超过总和的 $p$ 次幂。于是 (3) 中的 $L^1$ 界换成 $L^p$ 界时右端多付 $v^{1/p-1}$。
