# 单点横向回归和分隔点扭转

本页在有限铁磁 XY 图上证明一个逆向二次估计。固定实纵场 $h\ge0$，写 $X_i=\cos\theta_i$、$Y_i=\sin\theta_i$，
$$
 K(i,j)=\langle Y_iY_j\rangle_h,\qquad
 A_i(\theta)=\mathbb E_h[Y_i\mid \theta_x=\theta]
$$
其中 $x$ 是指定的一点。给定角取有限积分定义的连续版本。允许平行边，求和时将其耦合相加。下列结论没有三维假设。

## 结论

对所有 $i,j$，包括重复点，
$$
 \frac{K(i,x)K(x,j)}{K(x,x)}
 \le \left\langle A_i(\theta_x)A_j(\theta_x)\right\rangle_h
 \le 2\,\frac{K(i,x)K(x,j)}{K(x,x)}.                              \tag{1}
$$
若 $i,j\ne x$ 且删去 $x$ 后二者位于不同的正耦合分量，则中项就是 $K(i,j)$，上界常数可以改为 $5/4$。

因此若 $x$ 分隔两组非负源 $u,v$，且不在两源的支撑内，便有
$$
 \boxed{\quad
 \frac{(Ku)_x(Kv)_x}{K(x,x)}
 \le u^{\mathsf T}K v
 \le\frac54\frac{(Ku)_x(Kv)_x}{K(x,x)} .
 \quad}                                                         \tag{2}
$$
特别在 $h=u+v$ 时，右端至多为 $5m_x(h)^2/(16K(x,x))$，用的是 $K h=m(h)$。因单点纵向方差不大于横向方差，$2K(x,x)\ge1-m_x(h)^2$，进而
$$
 T(u,v)\le\frac58\,\frac{m_x(h)^2}{1-m_x(h)^2}.                  \tag{3}
$$
纵横方差比较可用[正场矩阵方向比较](../../embedding/magnetic.md)。

另有一个单点钉扎结论。记 $K^{x,+}$ 为固定 $\theta_x=0$ 后余图的横向核，对 $i\ne x$ 写
$$
 c_i=\sum_{y\sim x}J_{xy}K^{x,+}(i,y).
$$
固定 $x$ 以外的场时
$$
 \boxed{\quad
 c_i\le\frac{K(i,x)}{K(x,x)}\le 2c_i,\qquad
 h_x\longmapsto\frac{K(i,x)}{K(x,x)}
 \text{ 不增，极限为 }c_i .
 \quad}                                                         \tag{4}
$$
(1)、(4) 对 $i$ 或 $j$ 的非负线性组合逐项成立。(1) 上界不能直接理解成对带符号测试的矩阵序。

## 单点条件角的正分式

将所有纵场改为通向角度零的外部标签的边。角度为 $\theta$ 的点 $x$ 也作未积分的标签。令 $F(t)$ 为给定 $\theta_x=\theta$ 时的未归一化配分函数，$t=\cos\theta$。对 $i\ne x$ 有
$$
 A_i(\theta)=\sin\theta\,g_i(t),\qquad
 g_i(t)\ge0,\qquad g_i(t)\text{ 随 }t\text{ 不增}.                 \tag{5}
$$
以下证明一个更细的逼近。有限逼近中，略去正的常数，
$$
 F_n(t)=\prod_\ell(a_\ell+t),\quad
 g_{i,n}(t)=\sum_\ell\frac{b_{i\ell}}{a_\ell+t},
 \qquad a_\ell>1,\quad b_{i\ell}\ge0.                           \tag{6}
$$
只有在 $F_n$ 中出现的因子才需要用作分母。$g_x=1$ 另行处理。$F_n$ 经适当常数归一化后收敛至 $F$，$g_{i,n}\to g_i$ 在 $[-1,1]$ 上一致。

**多变量稳定性。** 先设每个 $i\ne x$ 的 $h_i>0$，这些场分别接到可独立转动的标签。取 $z_j=e^{\mathrm i\theta_j}$，每条普通边和标签边用
$$
 \left(1+\frac{J}{2n}\frac{z_i}{z_j}\right)^n
 \left(1+\frac{J}{2n}\frac{z_j}{z_i}\right)^n
$$
近似原指数。$n$ 取足够大使所有 $J/(2n)<1$。清去分母后是正线性形式之积，所有变量在上半平面时无零点。积分掉内部角等于在分子中对相应变量提取指定系数，仍保上半平面无零性。确实，偏导保此性质可用单变量 Gauss–Lucas 及取极限，代入实常数则由 Hurwitz；中间步骤若恒零会导致最终结果恒零，而所有角为零的标签给出严格正值。把未积分变量的单项式分母除回对无零性无影响。

其余标签全取 $1$ 后，所得关于 $z=z_x$ 的 Laurent 多项式为实系数、在 $z\mapsto z^{-1}$ 下不变，有限非零根皆在负实轴。单位圆上它严格为正，故非零根成 $-r,-r^{-1}$ 对，$r>0$、$r\ne1$。清掉相应单项式得到 (6) 第一式，$a_\ell=(r+r^{-1})/2$。

**标签导数。** 在把第 $i$ 个场标签的变量 $w$ 设为 $1$ 之前，取 $w\partial_w$ 的对数导数，结果记作 $D_i(z)$。若 $\operatorname{Im}z>0$，把分子视为 $w$ 的多项式，根 $\zeta$ 的虚部皆非正。各项 $1/(1-\zeta)$ 的虚部非正，单项式分母只贡献实常数。因此 $D_i$ 是上半平面虚部非正的实有理函数，有限非零极点只能在前述实根上。由局部 Laurent 展开，每个极点至多一阶、留数非负。这里在 $0$ 和无穷远均有界，因为求导前后关于 $z$ 的次数区间至多缩小，在其余标签取 $1$ 时分母的非负系数不会抵消。故
$$
 D_i(z)=d+\sum_r \frac{\gamma_r}{z+r},\qquad \gamma_r\ge0 .
$$
在单位圆转动第 $i$ 个标签，对数导数为 $\mathrm i D_i(z)$ 且为实数。取其实部并除以 $h_i$ 得
$$
 -\frac{1}{h_i}\operatorname{Im}D_i(e^{\mathrm i\theta})
 =\sin\theta\sum_r \frac{\gamma_r}{2r h_i}\frac{1}{(r+r^{-1})/2+t}.
$$
这正是 (6) 的第二式。有限逼近中标签角导数除以 $h_i$ 等于 $\sin\theta\,g_{i,n}(t)$。在真实指数边，标签角导数除以 $h_i$ 是 $A_i(\theta)$。

有限图上边逼近及任意固定阶角导数一致收敛，条件积分分母一致离零。上述奇函数在 $\theta=0,\pi$ 都为零，故除以 $\sin\theta$ 后仍一致收敛，可在两端分别用一阶导数控制。若有 $h_i=0$，先加正小场再送至零，条件均值和一阶角导数连续，取对角列即可。有限分式的分母可以不随 $i$ 改变。此论证与[两源角的实零点分解](../../lee/phase/angle.md)兼容，这里还用到了每个标签分开的导数留数。

## 半圆律的两个估计

写 $d\omega(t)=2\sqrt{1-t^2}\,dt/\pi$，$-1<t<1$。若 $\eta$ 为 $\omega$ 乘以有限个 $a+t$、$a>1$ 后的归一化，记 $\mu=\mathbb E_\eta t$。则
$$
 \mu\ge0,\qquad
 \operatorname{Var}_\eta t\le\tfrac14,\qquad
 (a+\mu)\,\mathbb E_\eta[(a+t)^{-1}]\le 2\quad(a>1).             \tag{7}
$$
为证此，取 $\lambda\ge0$ 使指数倾斜 $d\eta_\lambda\propto e^{\lambda t}d\omega$ 的均值同为 $\mu$。这样的参数存在，因为原倾斜递增，指数均值从零严格增至一。比值 $d\eta/d\eta_\lambda$ 的对数凹，因同质量同均值，$\eta$ 对每个凸函数的积分均不超过 $\eta_\lambda$。具体地，比值超过一的集合是区间，若非相同分布，区间两侧都须有亏损；用连接两端函数值的直线减去凸函数即可。取凸函数 $t^2$ 与 $(a+t)^{-1}$ 即可转到指数情形。

半圆律矩母函数为 $\sum_{k\ge0}(\lambda^2/4)^k/(k!(k+1)!)$，由 Beta 积分可得。其对数导数 $\mu(\lambda)$ 除以 $\lambda$ 是按这些级数项归一后对 $1/(2(k+2))$ 的期望，随 $\lambda$ 不增，原点极限为 $1/4$。故 $\operatorname{Var}_{\eta_\lambda}t=\mu'(\lambda)\le1/4$。

最后 $(a+\mu)\mathbb E[(a+t)^{-1}]$ 随 $a$ 不增，因为其导数为 $\operatorname{Cov}(t,(a+t)^{-2})\le0$。在 $a=1$，对 $(1-t)\sqrt{1-t^2}e^{\lambda t}$ 和 $(1-t^2)^{3/2}e^{\lambda t}$ 各作一次分部积分，
$$
 \mathbb E_{\eta_\lambda}\frac1{1+t}=2-\lambda(1-\mu),
 \qquad
 \lambda(1-\mathbb E_{\eta_\lambda}t^2)=3\mu .
$$
从而 $(1+\mu)[2-\lambda(1-\mu)]\le2-\mu\le2$，证明 (7)。

## 积分和回归

令 $d\nu(t)\propto F(t)d\omega(t)$。圆周角的边缘是 $F(t)$ 乘反正弦律，另乘 $\sin^2\theta$ 恰给半圆律。因此
$$
 \frac{K(i,x)}{K(x,x)}=\mathbb E_\nu g_i,\qquad
 \frac{\langle A_i A_j\rangle_h}{K(x,x)}=\mathbb E_\nu[g_i g_j].
                                                                    \tag{8}
$$
下界来自两个不增函数的正相关。上界先对有限逼近证明，再用一致收敛。分式中的每一对项分以下两种情形。

* 分母来自两个不同的因子，允许数值相等。将这两个因子从 $F_n$ 除掉后所得的半圆倾斜记为 $\eta$。若相应参数为 $a,b$，则
  $$
  \frac{\mathbb E_{\nu_n}[(a+t)^{-1}(b+t)^{-1}]}
       {\mathbb E_{\nu_n}[(a+t)^{-1}]\mathbb E_{\nu_n}[(b+t)^{-1}]}
  =1+\frac{\operatorname{Var}_\eta t}{(a+\mu)(b+\mu)}\le\frac54.
  $$
* 若二者取同一个因子而该因子只有一份，除去这一份后记为 $\eta$，上式左端等于 $(a+\mu)\mathbb E_\eta[(a+t)^{-1}]\le2$。

正系数求和即得 (1)。若 $x$ 分隔 $i,j$，给定 $\theta_x$ 后两侧独立，$F_n$ 是各侧因子之积。$g_{i,n}$ 和 $g_{j,n}$ 的分母分别只需各自一侧的因子，故只用第一种情形。这证明 (2)。常数 $5/4$ 对上述正分式乘积类可由两侧各一个趋于 $1+t$ 的因子达到极限；没有断言实际 XY 网络达到此值。

对于每一项 $(a+t)^{-1}$，去掉其因子后的均值 $\mu\ge0$，故它在 $\nu_n$ 下的均值与 $t=1$ 处的值之比为 $(a+1)/(a+\mu)\in[1,2]$。经正组合与极限即得
$g_i(1)\le\mathbb E_\nu g_i\le2g_i(1)$。增加 $h_x$ 只使 $\nu$ 多一个递增指数倾斜，$g_i$ 本身不变，故均值随 $h_x$ 不增且趋于 $g_i(1)$。最后在给定 $\theta_x$ 的条件系综对 $\theta_x$ 于零处求导，
$$
 g_i(1)=A_i'(0)=\sum_y J_{xy}\langle Y_iY_y\rangle_{x,+}=c_i,
$$
从而 (4) 得证。

## 单点屏蔽

在 (2) 的分隔情形再加场 $s e_x$，令 $T(s)=u^{\mathsf T}K_{h+s e_x}v$，$k(s)=K_{h+s e_x}(x,x)$。给定 $\theta_x$ 的两侧响应与 $s$ 无关。由 (8)，$T(s)/k(s)$ 是两个非负不增函数乘积在递增倾斜下的均值，故
$$
 T(s)\le\frac{k(s)}{k(0)}T(0)\le\frac{T(0)}{s\,k(0)}\qquad(s>0).   \tag{9}
$$
后一界是 $s k(s)\le m_x(h+s e_x)\le1$。(9) 以有限场达到固定比例衰减，例如 $s=2/k(0)$。它对将整片自旋预先接线成一个自由圆周自旋的图也成立。对普通格点平面，给定一个点不足以使左右独立，不能将 (2) 或 (9) 逐点相加代替多点分隔面估计。
