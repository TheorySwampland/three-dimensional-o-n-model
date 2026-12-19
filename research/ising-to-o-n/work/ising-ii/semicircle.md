# 半圆插值与任意实背景下的压强补偿

在任意有限铁磁 $O(N)$ 图中取 $N\ge4$。固定一个维数至多 $N-3$ 的子空间 $E$，在其正交补中选两个相互垂直的单位方向 $e,Z$。令 $H=(H_j)_j$ 为任意 $E$ 值场，$P(H)$ 为对数配分函数，$m_i(H)$ 为点 $i$ 的自旋均值。写
$$
 K_H(i,j)=\langle (Z\cdot s_i)(Z\cdot s_j)\rangle_H .
$$
这里不要求各点外场相同、共线或同号。记 $G$ 为另一组 $E$ 值向量，$v_j\ge |G_j|$，$|\cdot|$ 表示欧氏范数。则任意实数 $a,b$ 都满足
$$
 \boxed{\quad
 0\le P(H+aG+bve)-P(H)-a\sum_i G_i\cdot m_i(H)
          \le \tfrac12(a^2+b^2)\,v^{\mathsf T}K_H v .
 \quad}                                                               \tag{1}
$$
尤其可取 $b=0$、$v_j=|G_j|$。对于 $N=4$，$H,G$ 可在同一轴上任意变号。XY 对应式已由[二元稳定铅笔](../walsh/finite/pencil.md)证明，本页使用[余维二的协方差支配](lorentz.md)和一条实场插值，不需要四分量实稳定逼近。

## 均值的微分比较

给 $E\oplus\mathbb R e$ 中的一条实场曲线 $L_j(t)=X_j(t)+y_j(t)e$，$X_j(t)\in E$，各 $y_j>0$。置 $M_i=m_i(L)$，$Y_i=e\cdot M_i$。对 $e,Z$ 平面作整体旋转，Ward 等式给
$$
 Y_i=\sum_j K_L(i,j)y_j>0 .
$$
各项非负，因按投影给定其余分量后，包含 $Z$ 的未受场两坐标是零场铁磁 XY。对角严格正。微分磁化得到自旋协方差，故由[算子范数比较](lorentz.md#任意分量数的协方差支配)有
$$
 \frac{|M'_i|}{Y_i}
   \le\frac{\sum_j K_L(i,j)|L'_j|}{\sum_j K_L(i,j)y_j}
   \le \max_j \frac{|L'_j|}{y_j}.                                       \tag{2}
$$
这是上半空间双曲度量下，从乘积最大范数到单点的非扩张性。以下直接积分。

设 $u\in E$ 固定，
$$
 Q_i=\frac{|M_i-u|^2}{Y_i}.
$$
关于 $M_i$ 的梯度满足 $|\nabla\log Q_i|=1/Y_i$，只要展开
$2(M_i-u)/|M_i-u|^2-e/Y_i$ 的平方即可。因此 (2) 也给出 $|(\log Q_i)'|$ 的上界。

## 半圆上的最优常数

先取 $v_j>0$。对 $0<t<1$ 置 $s=\sqrt{t(1-t)}$，取
$$
 L_j(t)=H_j+tG_j+s v_j e .
$$
因 $|G_j|\le v_j$ 及 $\sqrt{1+(s')^2}=1/(2s)$，(2) 的上界为 $1/(2s^2)$。选 $u=m_i(H)$，$A_i=(K_H v)_i$。在 $t\downarrow0$ 时，$Y_i/s\to A_i$。而 $M_i$ 在 $E$ 中的分量与 $m_i(H)$ 只差 $O(t)$，因为这部分对 $e$ 方向的共同反号为偶，且有限图矩母函数在实场附近解析。因此 $Q_i/s\to A_i$。将 $1/[2t(1-t)]$ 积分，得到
$$
 Q_i\le A_i\sqrt{t/(1-t)}=A_i t/s.
$$
这是一个球约束，写 $M_i^E$ 为 $E$ 上投影，有
$$
 |M_i^E-m_i(H)|^2+
  \left(Y_i-\frac{t A_i}{2s}\right)^2
   \le\left(\frac{t A_i}{2s}\right)^2 .                                \tag{3}
$$
在此球上最大化切向线性泛函，得
$$
 \begin{aligned}
 \frac{d}{dt}P(L(t))-\sum_i G_i\cdot m_i(H)
 &=\sum_i\left[G_i\cdot(M_i^E-m_i(H))+s'v_iY_i\right]\\
 &\le\sum_i \frac{t A_i}{2s}
               \left(\sqrt{|G_i|^2+(s'v_i)^2}+s'v_i\right)\\
 &\le\sum_i \frac{t A_i v_i}{2s}\left(\frac1{2s}+s'\right)
   =\tfrac12 v^{\mathsf T}K_H v.
 \end{aligned}
$$
积分到 $t=1$ 即得 (1) 在 $a=1,b=0$ 时的上界。若 $a\ne0$，改用
$$
 t_* =a^2/(a^2+b^2),\qquad
 G'=(a/t_*)G,\qquad v'=(|a|/t_*)v
$$
并按需反转 $e$，将积分停在 $t_*$。因为 $s(t_*) v'=|b|v$ 且 $t_* (|a|/t_*)^2=a^2+b^2$，得到一般上界。$a=0$ 和允许 $v_j=0$ 时用连续性即可。下界来自 Jensen。

## 两个不同背景的点态比较

还有一个不经压强求和的结论。对任意 $H,H'$ 取值在同一个 $E$ 内，
$$
 \boxed{\quad
 |m_i(H')-m_i(H)|
 \le\sum_j |H'_j-H_j|\sqrt{K_H(i,j)K_{H'}(i,j)} .
 \quad}                                                               \tag{4}
$$
为证明，先以 $X_j+y_j e$ 为终点，$y_j>0$，$X_j\in E$，写 $d_j=X_j-H_j$，
$c_j=(|d_j|^2+y_j^2)/y_j$，$p_j=d_j/y_j$。用
$$
 L_j(r)=H_j+c_j\frac{r^2 p_j+r e}{1+r^2|p_j|^2},\qquad 0<r\le1 .
$$
直接微分有 $|L'_j|/(e\cdot L_j)=1/r$。对 $u=m_i(H)$，在 $r\downarrow0$ 时 $Q_i/r\to\sum_j K_H(i,j)c_j$，因横坐标变化仍是二阶。由 (2) 积分到 $r=1$ 得
$$
 \frac{|m_i(X+ye)-m_i(H)|^2}{e\cdot m_i(X+ye)}
 \le\sum_j K_H(i,j)\frac{|X_j-H_j|^2+y_j^2}{y_j}.                        \tag{5}
$$
取 $X=H'$，$y_j=\epsilon w_j$，$w_j>0$。两边乘以 $e\cdot m_i(H'+\epsilon we)$，送 $\epsilon\downarrow0$，得右侧为
$$
 \left(\sum_j K_{H'}(i,j)w_j\right)
 \left(\sum_j K_H(i,j)|H'_j-H_j|^2/w_j\right).
$$
对所有正 $w$ 取下确界，Cauchy 等号条件即给 (4)。零系数可先给两因子中的系数各加正小量，再取极限。原式也适用于沿有限图收敛的局部极限，只需各背景和改变量的支撑固定有限且相应矩收敛。

## 逐点停止给出任意向量扰动

事实上 (1) 可以同时允许**每个格点各自选择一个扰动方向**。保持 $H_i\in E$，$\dim E\le N-3$，现在令 $D_i\in\mathbb R^N$ 任意，$v_i=|D_i|$。则
$$
 \boxed{\quad
 P(H+D)-P(H)-\sum_i D_i\cdot m_i(H)
 \le\tfrac12\sum_{i,j}v_i K_H(i,j) v_j .
 \quad}                                                               \tag{6}
$$
这也给任意标量线性读数的中心化次高斯界。

先写 $D_i=G_i+D_i^\perp$，$G_i\in E$，$b_i=|D_i^\perp|$。固定全部自旋在 $E$ 上的投影，余下方向服从零场铁磁球面模型，耦合乘两端剩余半径。把 $D_i^\perp$ 都换成 $b_i e$ 只会增大配分函数。确实，将边和余下源的指数逐项展开，使用[球面偶矩的非负配对](../os/vector/cluster.md#振幅单调差与正链权)，每条开迹两端源方向的内积都至多为一；也可对没有源腿的闭迹先求和。原来的均值在 $E$ 中，所以一次项和 $v_i$ 不变。只需证明 $D_i=G_i+b_i e$，由连续性先假定每个 $b_i>0$。

对每点置 $p_i=G_i/v_i$，$T_i=v_i/b_i$。在 $0<t\le T_i$ 走曲线
$$
 L_i(t)=H_i+v_i\frac{t^2p_i+t e}{1+t^2|p_i|^2},
 \qquad y_i(t)=e\cdot L_i(t).
$$
到 $T_i$ 时恰到 $H_i+D_i$，此后停在该点直至所有点都到达。若 $G_i=0$，这段只是竖直线。由 (5) 在每一时刻的各点读数，
$$
 Q_i(t)=\frac{|m_i(L(t))-m_i(H)|^2}{e\cdot m_i(L(t))}
 \le\sum_j K_H(i,j) v_j\min(t,T_j)\le t A_i,
 \qquad A_i=(K_H v)_i.
$$
右端第一步用的是 $|L_j(t)-H_j|^2/y_j(t)=v_j\min(t,T_j)$。与 (3) 同样，在以 $m_i(H)+tA_i e/2$ 为中心、半径 $tA_i/2$ 的球内优化切向量，得到
$$
 \frac{d}{dt}P(L(t))-\sum_i m_i(H)\cdot L'_i(t)
    \le\tfrac12\sum_i t A_i\left(|L'_i(t)|+y'_i(t)\right).
$$
已停止的项为零。未停止时 $|L'_i(t)|=y_i(t)/t$，故该点括号乘 $t$ 正是 $(t y_i(t))'$。积分至 $T_i$ 给 $T_i b_i=v_i$。将全部点相加即得 (6)。此处若让各点以相同时间达到终点，会在不同方向之间多出纵横分量的比值，逐点停止消去了这一损失。

## 圆周和三分量的另一种微分证明

当 $N=2,3$ 时，本页的 (1)、(4)、(5)、(6) 在 $E$ 是一维、$H$ 为任意实同轴场时也成立。尤其 (6) 允许新增向量场在各个点取不同方向，且只使用每点模长。这里与[有符号背景下的中心化压强](../walsh/finite/pencil.md)重合的部分是共同角及纵向系数单独变号的情形。本段先给出一个在实际斜场处的矩阵比较，再用同一条实场曲线证明独立取向版本。

令外场为 $x_j X_j+y_j Y_j$，$x_j$ 任意实、$y_j>0$。在 $N=3$ 时还可在下式中保留任意固定实第三分量场。记 $m_i^Y=\langle Y_i\rangle$，$C_{ij}$ 为 $X,Y$ 两个平面分量在 $i,j$ 间的 $2\times2$ 协方差矩阵。则
$$
 \boxed{\qquad \sum_j y_j\|C_{ij}\|_{\rm op}\le m_i^Y .\qquad}          \tag{7}
$$

用 $z_j=X_j+\mathrm iY_j$，将场写成 $(p_j z_j+q_j\bar z_j)/2$。由 [XY 稳定逼近](../lee/response.md#单点谱表示)或[三分量荷变量稳定逼近](../continuity/heisenberg.md#配分函数的稳定逼近)，配分函数在 $\Im p_j<0,\Im q_j>0$ 的乘积上无零点。确实，同时将 $p$ 乘 $\mathrm i$、$q$ 乘 $-\mathrm i$，各变量实部严格正，且荷平衡保持多项式与极限值不变。对固定的其余变量，逼近多项式作为 $p_i$ 的多项式，其全部有限零点均在闭上半平面。故
$$
 \mathcal M_i(p,q)=2\partial_{p_i}\log Z(p,q)
$$
在上述乘积域上全纯，虚部非负。后一项来自对每个逼近取对数导数，再传入极限。在 $p=x-\mathrm i y,q=x+\mathrm i y$ 上它正好是 $m_i^X+\mathrm i m_i^Y$，其中 $m_i^Y>0$ 可由给定其他分量和 $|Y|$ 后的正场符号 Ising 得到。故整个域内虚部严格正。

把每个输入半平面和输出半平面分别用分式线性映射送到单位圆盘，令当前点都到原点。沿 $\zeta\mapsto(\lambda_1\zeta,\ldots,\lambda_{2|V|}\zeta)$ 用一元 Schwarz 引理，选各 $|\lambda_j|=1$ 使导数同相，得到各复偏导绝对值之和至多一。换回原坐标，在真实场处得到
$$
 \sum_j y_j\big(|\partial_{p_j}\mathcal M_i|
                    +|\partial_{q_j}\mathcal M_i|\big)\le m_i^Y .
$$
在第 $j$ 个物理平面上的实导数恰是
$w\mapsto(\partial_{p_j}\mathcal M_i)\bar w+(\partial_{q_j}\mathcal M_i)w$。
取单位 $w$ 时两个复数项可以同相，所以括号恰为 $\|C_{ij}\|_{\rm op}$，这证明了 (7)。

对 $N=2,3$ 且不带额外第三分量场，(7) 直接给 (2)。这里 $E$ 取 $X$ 轴，$e$ 取 $Y$ 轴，边界实场 $H$ 处的 $K_H$ 读作 $\langle Y_iY_j\rangle_H$。在 $N=2$ 时无需另有坐标 $Z$，只在逼近边界时用 $m_i^Y$ 对 $Y$ 场的一阶导数，给出相同的边界展开。于是 (3) 至 (6) 逐步成立。最后的逐点对齐在 $N=2$ 是条件 Ising 的符号比较，在 $N=3$ 是条件 XY 角配分比不超过一。故 (6) 对任意 $N\ge2$、任意实同轴背景、方向逐点任意的向量扰动成立。
