# 纯虚扭角的体压强

沿用[横截面传递谱](spectrum.md)的自由横截面 $B_R$、电荷能量 $E_q(R)$ 与固定端曲率 $\mathcal T_R$。本页取任意固定 $0<\beta<\infty$。在所有顺时间方向的键上加相同纯虚偏移 $-\mathrm i\mu$。在角度 Fourier 展开中，正向净流 $I_e$ 对应因子 $e^{\mu I_e}$，故 $\mu\in\mathbb R$ 是总流的化学势。先令周期时间长度无穷大，再令横向自由截面增长。记单位体积的对数配分函数相对 $\mu=0$ 的增量为 $g_\beta(\mu)$。

**定理。** 以上极限存在，且

$$
g_\beta(\mu)
=\lim_{R\to\infty}\frac1{|B_R|}\sup_{q\in\mathbb Z}(\mu q-E_q(R))
=\sup_{R\ge1}\frac1{|B_R|}\sup_{q\in\mathbb Z}(\mu q-E_q(R)).
\tag{1}
$$

下列三项等价。

* 全尺度 $\sup_R\mathcal T_R<\infty$。
* $\mu\to0$ 时 $g_\beta(\mu)=O(|\mu|^3)$。
* $\limsup_{q\to\infty}\liminf_{R\to\infty}R E_q(R)/q=\infty$。

第二项实际上推出对每个固定正整数 $q$ 有 $\liminf_{R\to\infty}R E_q(R)\ge c q^{3/2}$，其中 $c>0$ 与 $q$ 无关。结果把所需的扭转上界改写为一个热力学量的三次上界。本文未在三维临界点证明三者中的任何一项。

## 纯虚偏移的单调性

有限图用任意定向角差 $D_e\theta$，记

$$
Z_J(-\mathrm i A)=\int\exp\left(\sum_e J_e\cos(D_e\theta-\mathrm i A_e)\right)d\theta,\qquad J_e\ge0,\ A_e\in\mathbb R.
$$

角度 Fourier 展开给出正实数，因为每组守恒整数流都有非负权。与[实相位比较](phase/rayleigh.md)反向，有

$$
\partial_{J_e}\log Z_J(-\mathrm i A)\ \ge\
\partial_{J_e}\log Z_J(0).\tag{2}
$$

证明取两份独立变量 $\theta=u+v,\theta'=u-v$，第一份有偏移，第二份无偏移。总指数为

$$
2\sum_f J_f\cos(D_f u-\mathrm i A_f/2)\cos(D_f v-\mathrm i A_f/2).
$$

第一份的边插入减去第二份的边插入，等于 $-2\sin(D_eu-\mathrm i A_e/2)\sin(D_ev-\mathrm i A_e/2)$。把指数逐边展开，每项为非负系数乘上负二，再乘

$$
\left[\int \sin(D_eu-\mathrm i A_e/2)
   \prod_f\cos(D_fu-\mathrm i A_f/2)^{n_f}\,du\right]^2 .
$$

方括号中的积分是纯虚数，共轭后令 $u\mapsto-u$ 即见。故每项非负。有限图和有限偏移保证绝对收敛。注意这一步是利用平方项的符号，不能将实相位不等式本身直接作解析延拓。

## 无限柱和横向平铺

固定有限截面 $B_R$，周期时间长度为 $N\ge3$。时间传递核 $K$ 改为 $K_\mu$ 后，其在第 $q$ 扇区上恰为 $e^{\mu q} K$，因为每条时间键的 Fourier 指标之和为 $q$，层内乘算子保持总荷。取相反方向只会交换 $q$ 与 $-q$。算子紧且正，平方可迹，最大特征值为 $\sup_q e^{\mu q}\lambda_q$。故以 $\operatorname{Tr}K_\mu^N/\operatorname{Tr}K^N$ 算压强并令 $N\to\infty$，得到 (1) 中的有限截面公式，记为 $g_{\beta,R}$。逐条时间键取模即给

$$
0\le g_{\beta,R}(\mu)\le\beta(\cosh\mu-1).\tag{3}
$$

把许多固定截面的柱体并排平铺进更宽的柱体，余下位置先断开各边。对相同的固定时间周期，用 (2) 加回所有缺失键，配分函数的比值只会增大。先令时间长度趋于无穷，再令大截面趋于无穷。所铺固定柱的面积比例趋于一，故下极限不小于每个固定柱的 $g_{\beta,R}$。结合 (3) 证明 (1)。

## 切成接线层

固定整数 $L\ge16$，在时间长 $N=kL$ 的周期柱中，每隔 $L$ 层，把对应整层内部增添无偏移铁磁边并将其强度趋于正无穷。每一层仅在层内全部接线，不同层的共同角度仍各自积分。由 (2) 可得增压的上界。取无限强耦合时，先将新增边选成每层的一棵树，用对应归一化角核的集中性即可。新增边的常数因子在比值中抵消。

设 $Z_L^{(R)}(\varphi)$ 为原截面横向自由、两端全固定为 $0,\varphi$ 的长 $L$ 层配分，端层内部各计一半能量。则接线后为一维角链，单步核为 $Z_L^{(R)}(\varphi-\mathrm i\mu L)$。实偏移时只需逐层改变量，纯虚偏移时由解析延拓或 Fourier 展开即得。其特征值为 $b_q(L)e^{\mu Lq}$，所有 $b_q(L)$ 非负，且 $b_0(L)=\max_q b_q(L)>0$。因此令 $k\to\infty$ 后有

$$
g_{\beta,R}(\mu)\le
\frac{1}{L|B_R|}\log\frac{\max_q b_q(L)e^{\mu L q}}{b_0(L)}
\le \frac{1}{L|B_R|}\left[
\log\frac{Z_L^{(R)}(-\mathrm i\mu L)}{Z_L^{(R)}(0)}
+\log\frac{Z_L^{(R)}(0)}{b_0(L)}
\right]. \tag{4}
$$

这里不能直接把第二个分母 $b_0(L)$ 改成对齐配分函数。令 $t=t_L^{(R)}$ 为对齐相对角的曲率。由[角度零点表示](phase/angle.md)，第一项至多 $t(\cosh(\mu L)-1)$。第二项至多 $C+\tfrac12\log(1+t)$。确实，每个因子为 $1-p(1-\cos\varphi)$、$0\le p\le1/2$，在 $|\varphi|\le1/\sqrt{1+t}$ 上，其乘积至少为正的绝对常数，积分即得。使用有限逼近后取极限，角配分在复紧集上一致收敛。对固定 $L$，直接将全部偏移放在一层边上有 $t\le\beta |B_R|$，故 (4) 中第二项除以横截面积后消失。

取 $r=\lfloor L/8\rfloor$。当 $R\ge L$，第一端面可分为 $O(|B_R|/L^2)$ 个半径 $r$ 的贴片，每片至第二端面的距离大于 $4r$。按[较短柱体的拆分](spectrum.md#较短柱体与纪录半径)，横向核随外场减小，再用实角曲率单调性补全环带，得到

$$
t_L^{(R)}\le C\frac{|B_R|}{L^2}\mathcal T_r.
$$

令 $R\to\infty$，推出

$$
\boxed{\quad g_\beta(\mu)\le
\frac{C\mathcal T_{\lfloor L/8\rfloor}}{L^3}
\big(\cosh(\mu L)-1\big).\quad}\tag{5}
$$

若 $\mathcal T_R$ 一致有界，取 $L=\lceil1/|\mu|\rceil$ 即得三次上界。反过来若 $g_\beta(\mu)\le A|\mu|^3$ 在零附近成立，则由 (1)，对固定 $q>0$ 和 $s>0$，

$$
R E_q(R)\ge s q-A\frac{|B_R|}{R^2}s^3
$$

对所有充分大 $R$ 成立。取下极限，再优化 $s$ 得 $c q^{3/2}$。最后由[传递谱的纪录半径论证](spectrum.md)知第三项推出第一项，等价性完整。

## 零压区与一个温度判据

以自由态点积 $G_\beta(t)=\langle s_0\cdot s_{te_1}\rangle_\beta$ 定义轴向逆相关长度

$$
m_{\rm ax}(\beta)=\inf_{t\ge1}-t^{-1}\log G_\beta(t).
$$

则

$$
g_\beta(\mu)=0\quad\Longleftrightarrow\quad|\mu|\le m_{\rm ax}(\beta). \tag{6}
$$

事实上由 [整数荷凸性](spectrum.md#傅里叶系数与凸性)，只需 $\inf_R E_1(R)=m_{\rm ax}(\beta)$。无限长自由柱内中心轴二点是 $e^{\mathrm i\theta_0}\psi_0$ 对 $K/\lambda_0$ 的谱矩，该向量在最大一荷特征空间的投影非零。为此注意基态 Fourier 系数可取非负，且截面连通给每个扇区内 $K$ 的 Fourier 矩阵元严格正。层内整数流可实现任一总荷为零的差，故最大特征向量也有严格正系数。于是该二点的负对数除以距离的下确界恰为 $E_1(R)$。对固定距离先把截面增大，Ginibre 保证二点趋向全空间值且不减。交换两个下确界即证。

写 $p(\beta)$ 为零偏移热力学极限每格点对数配分函数。对 $\tau>0$，若 $2|\mu|\le m_{\rm ax}(\beta e^{-\tau})$，则

$$
g_\beta(\mu)\le
\tfrac12\left[p(\beta e^{-\tau})+p(\beta e^\tau)-2p(\beta)\right].\tag{7}
$$

对有限周期柱用有向流展开，固定每条键的正反向次数，权中与参数有关的部分为 $\beta^{n}e^{\mu I}$，其中 $n$ 是总次数，$I$ 为所有时间键的总净流。对参数 $(\beta e^{-\tau},2\mu)$ 与 $(\beta e^\tau,0)$ 用 Cauchy–Schwarz 即得。零偏移压强的迭代极限等于通常的体压强，因切分立方块时每条新增键至多改变对数配分函数 $\beta$，界面占比可任意小。取极限并用 (6) 即证 (7)。

因此若在 $\beta=\beta_\chi$、$\tau\downarrow0$ 时有 $m_{\rm ax}(\beta e^{-\tau})\ge c\tau^\nu$ 且 (7) 的方括号为 $O(\tau^\alpha)$，其中 $\alpha\ge 3\nu>0$，则三次上界成立。这个充分条件包含对**总压强**的控制，不能用去掉解析背景后的奇异部分代替。该条件并未经证实。
