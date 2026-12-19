# 电荷曲率很小时同一扇区必有慢模

沿用[两个落点的谱矩阵](lorentz.md)的 $A_x,B_x,O_{xy}$。固定有限连通截面，一切估计先取柱长极限。时间边的耦合下界是固定正数，题设自由侧壁无须改动。写 $M=|B|$，$q\ge1$，
$$
 d_x=A_x B_x,\quad \gamma=\gamma_q=E_{q+1}+E_{q-1}-2E_q,\quad
 P=(K/\lambda_q)|_q,\quad
 f_x=z_x\psi_{q-1},\quad g_x=\bar z_x\psi_{q+1},\quad
 r_h(x)=\langle g_x,P^h f_x\rangle .
$$
$P$ 为正紧收缩，扇区谱隙记为 $\Delta_q=-\log\|P|_{\psi_q^\perp}\|$，零范数给 $+\infty$。对 $0<\rho<1$ 记 $P_\rho$ 为其本征投影。称一个本征值在点 $x$ 可见，指 $\langle g_x,P_\rho f_x\rangle\ne0$。

## 两个时间的三角比较

对所有格点 $x$ 及整数 $h\ge1$ 有
$$
 \boxed{\quad \sqrt{r_h(x)}
   \le \frac{1-e^{-h\gamma/2}}{1-e^{-\gamma/2}}\sqrt{r_1(x)}
   \le C h\sqrt{O_{xx}}.\quad}                                           \tag{1}
$$
此外有 $\sum_x d_x\ge1$。从而存在 $d_x\ge1/M$ 的点。对任何这样的点，若 $M O_{xx}$ 足够小，必有一个可见本征值 $\rho$ 满足
$$
 \boxed{\qquad
  \gamma/2\le -\log\rho\le C\sqrt{M O_{xx}}\log(2M).\qquad}                \tag{2}
$$
出现的慢模直接与两次相邻荷插入耦合。由此对自由柱可得
$$
 \boxed{\qquad
 \gamma_q\ge
 \frac{c\,\min(1,\gamma_{q-1})\,\alpha^4}
      {M^2\log^4(2M)\log(2M/\alpha)},\qquad
 \alpha=\min(1,\Delta_q).
 \qquad}                                                                \tag{3}
$$
$C,c$ 与 $q$ 和 $M$ 无关。若只知道一个可见谱的下界，(3) 的 $\Delta_q$ 也可换成所选 $x$ 的可见本征值上 $-\log\rho$ 的下确界，空集取 $+\infty$。

## 时间层归一化

在[谱矩阵的有限柱证明](lorentz.md)中同时保留相对中层时间 $j=0,1,\ldots,h$ 的点 $(j,x)$，此处固定 $h$ 再让柱长趋于无穷。置
$$
 \delta_-=E_q-E_{q-1},\qquad \delta_+=E_{q+1}-E_q .
$$
除原先的行列缩放外，把时间 $j$ 的行列分别再乘 $\exp[j(\delta_-+\delta_+)/2]$。首投影后，有两个端点列及落点子矩阵
$$
 \mathcal A_j=A_x e^{j\gamma/2},\qquad
 \mathcal B_j=B_x e^{-j\gamma/2},\qquad
 \mathcal O_{jk}=e^{(k-j)\gamma/2} r_{k-j}(x)\quad(j\le k).
$$
事实上靠左端在第 $q+1$ 扇区，首个插入以后为 $q$，第二个插入以后为 $q-1$。对 $j\le k$，额外缩放前的因子为
$\lambda_{q+1}^j\lambda_q^{k-j}\lambda_{q-1}^{-k}$。两个端点列分别用 $q,q-1$ 和 $q+1,q$ 扇区得到。缩放不改变正特征值个数。

对 $\sqrt{\mathcal O_{jk}/(\mathcal A_j\mathcal A_k)}$ 用[三角式 (2)](lorentz.md)，从零到 $h$ 按相邻层相加。首尾的值为 $\sqrt{r_h(x)}/A_x$，第 $j$ 步的值为 $e^{-j\gamma/2}\sqrt{r_1(x)}/A_x$。由此得到 (1) 的第一个不等式。对相邻层的两点用[落点的 Ginibre 比较 (3)](landing.md)，其证明在任意两层都相同，行列缩放在两边相消。于是
$$
 e^{\gamma/2} r_1(x) G_B((0,x),(1,x))\le
 \sqrt{\mathcal O_{00}\mathcal O_{11}}=O_{xx}.
$$
保留一条时间边给 $G_B$ 一致的正常数下界，证明 (1)。

## 单条末段

在[两个末段的切换](landing.md)中只取指定的一条右外腿。沿差方向逆溯到首次抵达中层，假设落在 $w=(0,x)$。在 $w$ 不配对，反转这段和指定右腿的差方向，保留原方向。左、右端分别记 $u,v$。两色的源由 $(q+1)(u-v),(q-1)(u-v)$ 变成
$$
 (q+1)u-qv-w,\qquad (q-1)u-qv+w .
$$
右端一入一出，反向时指定右腿唯一，不需选择两种标签。若把外腿配对全部求和，指定任一种外腿方向与只固定净源的总权相同。输出仍可从指定右腿唯一恢复反转段。故每个候选 $w$ 的概率至多是切换后的两积分乘积除以原两积分乘积。在中层取两端首投影得到上界 $A_xB_x$。单条末段必落在某处，故 $\sum_x d_x\ge1$。

## 可见谱与曲率

谱矩阵的半正定余项在两个时间上的对角元同为 $2d_x-O_{xx}$，因此
$$
 \left|e^{-h\gamma/2} d_x-e^{h\gamma/2}(r_h(x)-d_x)\right|
 \le 2 d_x .
$$
特别是 $|r_h(x)-d_x|\le 3d_x e^{-h\gamma/2}$。谱展开中 $r_h(x)-d_x$ 的系数绝对值总和至多一，这是两单位向量在正交本征空间投影的 Cauchy–Schwarz 界。若有可见本征值大于 $e^{-\gamma/2}$，取其中最大者，除以其 $h$ 次幂并送 $h\to\infty$ 即得矛盾。这里用算子紧性和正性。

反过来，若全部可见谱都满足 $-\log\rho\ge\Delta$，则 $r_h(x)\ge d_x-e^{-h\Delta}$。取
$h=\lceil\log(2M)/\min(1,\Delta)\rceil$。在 $d_x\ge1/M$ 时由 (1) 得
$$
 O_{xx}\ge \frac{c\,\min(1,\Delta)^2}{M\log^2(2M)}.                    \tag{4}
$$
要得 (2) 的精确小量条件，可先取 $h=\lfloor c_0/\sqrt{M O_{xx}}\rfloor$，$c_0$ 充分小。若 $M O_{xx}$ 足够小，$h\ge c_0/(2\sqrt{M O_{xx}})\ge1$，由 (1) 得 $r_h(x)\le1/(2M)$。故可见谱非空，最大可见值满足 $\rho^h\ge1/(2M)$。这证明 (2)。

最后，[分隔取样 (5)](landing.md) 对任何 $b\le O_{xx}^2$ 给
$$
 \gamma_q\ge \frac{c b}{\log(1+16/b)}\min(1,\gamma_{q-1}).
$$
取 (4) 右侧的平方为 $b$，即得 (3)。特别地，若第 $q-1$ 个离散二阶差分有幂次下界，则第 $q$ 个离散二阶差分比任何逆幂都小时，必有第 $q$ 扇区内可见的比任何逆幂都小的能级间距。这里没有证明这样的谱异常不可能。全部比较在任意固定正温度也适用，仍需要临界几何或谱信息来排除该情形。
