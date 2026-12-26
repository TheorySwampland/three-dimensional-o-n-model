# 一张接缝上的真实振幅与各距离的方和

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定整数 $N\ge2$，取 $\beta\in\mathcal D_N$ 且 $m_*=0$。记 $\Sigma(h)$ 为[两半盒各一种荷的表面增压](../rootwave/surface.md)，$\Gamma_\beta$ 为[相应根计数的面积极限](../rootwave/area.md)，$G$ 为零场周期极限点积，
$$
       P(R)=G(R e_1),\qquad X_R=\sum_{|x|_\infty\le R}G(x).
$$
以下 $h$ 为正数，$R$ 为充分大的整数。这里的 $P$ 不表示实场压强。

## 结论

全部有限分量有
$$
 \boxed{\quad
     \Sigma(h)\gtrsim
          R^{-2}\log(1+c h^2 R^6 P(R)).
       \quad}                                                       \tag{1}
$$
对 $N\ge3$，还有
$$
 \boxed{\quad
     \Sigma(h)\gtrsim R\min\{X_R^{-8/3},h^{16/11}\}.
       \quad}                                                       \tag{2}
$$
因而在 $X_R\asymp h^{-6/11}$ 处，两项同阶，(2) 给 $\Sigma(h)\gtrsim R h^{16/11}$。这个 $R$ 可以取首次达到该盒和的半径，因盒和发散且相邻比有界。这里没有假定盒和的相对幂次增长。

对于 XY，在整个 $\beta_\chi\le\beta\le\beta_c$ 存在固定 $\gamma<8/9$ 使
$$
 \boxed{\quad
       \Sigma(h)\gtrsim h^\gamma,\qquad
       \Gamma_\beta([0,t])\gtrsim t^{72/61-\epsilon}
       \quad}                                                       \tag{3}
$$
对某个 $\epsilon>0$ 及所有充分小的 $h,t>0$ 成立。端点的区分沿用[研究目标](../../ENTRY.md#研究目标)，未用它们相等。

## 只沿一个面铺盒

在一个接缝的正半侧把第一层记为零，另一侧的相邻层记为 $-1$。对任一半径 $L$，用 $U=Q_L$，边长 $l=2L+1$，在边长 $n=2^k l$ 的周期立方图上，沿该缝横向平铺 $(n/l)^2$ 个这样的盒。每盒在第一格轴两侧各取所需的若干位置，赋以不超过 $h$ 的同侧单荷源，即第一坐标非负时用 $z=X+\mathrm iY$，负时用 $\bar z$。假设各盒的源表沿两个横向中面反射不变。在零场真实平面半径 $r$ 上，记 $W_U(r)$ 为盒内自由角图加这两组源与不加源的配分比，源腿也带实际半径。则
$$
        l^2\Sigma(h)\ge\log\pi W_U\ge\pi\log W_U ,                   \tag{4}
$$
其中 $\pi$ 为零场周期极限。

事实上，给定全表，展开两种源，每项都是非负倍数乘一个无场角 Fourier 矩。该矩关于普通角键逐项不减，见[圆周 Ginibre](../../../ising-to-o-n/work/continuity/order.md#正边界的极端性与四单位电荷)。所以可同时删去多余源和盒间键，留下各盒 $W_U$ 的积。解开条件时正好按原零场半径律取平均。$W_U$ 是大图自旋的连续非负局部读数，在两个横向方向作[零场棋盘反射](../neutrality/tile.md#先作条件角比较再作零场棋盘)给出下界 $(\mathbb E_n W_U)^{(n/l)^2}$。先固定 $L$ 再送 $k\to\infty$ 即得 (4)。这一步对原来的复场配分没用横向反射正性。

取 $L=A R$，$A$ 为[内盒保留 (3)](screen.md#同一条开放配对路)中的固定大整数。在中心为 $\pm\lfloor R/4\rfloor e_1$、半径 $\lfloor R/32\rfloor$ 的两个小盒上各加允许的源 $h$。$W_U$ 保留常数及一正一负两枚腿的项。按该保留式和[普通二点的实空间旋转](../neutrality/transverse.md#结论)，每对点贡献至少 $c h^2 P(R)$，这里用 $P(R)\gtrsim R^{-2}$ 吸收旋转余量。故 (4) 给出 (1)。

## 跨距不限于场强对应的距离

以下取 $N\ge3$。在任一大整数 $S$ 上，取两个中心为 $\pm 3S e_1$、半径 $\lfloor S/4\rfloor$ 的窗，各窗权 $w_\pm$ 为指示函数除以 $\sqrt{S^3 X_S}$。令
$$
 B_S=\langle X_{w_+}X_{w_-}\rangle_0,\qquad
 \Delta_S=S^{-9/5} X_S^{8/5},\qquad
 t=a\min\{(B_S/\Delta_S)^{5/6},\, h\sqrt{S^3 X_S}\}.
$$
$a$ 是足够小的固定常数。在 $Q_{\lceil A S\rceil}$ 内的自由角图取两枚端子，以 $t w_\pm(i) r_i$ 接到各自窗，记同角曲率为 $\mathcal T$。用[同一化学势下的两窗论证 (3)](../contraction/recursion.md#每个距离给出一个递推项)中加偏移以前的部分，有
$$
       \pi\mathcal T\gtrsim t^2 B_S,\qquad
       X_{16S}-X_{8S}\lesssim X_S B_S .
$$
该步只需所取 $t\le a(B_S/\Delta_S)^{5/6}$，按真实零场半径计算。取相对虚角一，因 $e^{1/2}t\|w_\pm\|_\infty/2\le h$，[两端撤去反荷 (1)](release.md#两次添加的顺序)给 $\log W_U\ge\mathcal T/2$。因而
$$
 \Sigma(h)\gtrsim S^{-2} t^2 B_S
            \gtrsim S\min\{B_S^{8/3}X_S^{-8/3}, h^2 X_S B_S\}.
$$
这里 $\mathcal T$ 已含端场系数 $t^2$。记 $Z=\Sigma(h)$，以后不再改变场强。按最小值中的两种可能有
$$
      X_{16S}-X_{8S}\lesssim (Z/S)^{3/8}X_S^2+\frac Z{h^2 S}.          \tag{5}
$$

从 $S=R$ 开始将 $S$ 连续加倍。以 $C$ 取 (5) 的公共常数，置 $D=X_{8R}+2 C Z/(h^2 R)$。若 $(Z/R)^{3/8}D$ 足够小，则所有 $X_{8S}$ 均至多 $2D$。确实，在此前的盒和都至多 $2D$ 时，第一项求和至多 $4C (Z/R)^{3/8}D^2/(1-2^{-3/8})\le D$，第二项求和已计在 $D$ 中。与 $X_s\to\infty$ 矛盾。故
$$
         1\lesssim (Z/R)^{3/8}
                    \left(X_R+\frac Z{h^2R}\right),
$$
用到 $X_{8R}\lesssim X_R$。第一或第二项至少为正常数即得 (2)。

## 两分量的根计数

用[临界自由 XY 的逐点严格下幂](../../../ising-to-o-n/work/xy-cft/axis/strict.md)和 Ginibre，有 $P(R)\gtrsim R^{-3/2+\delta}$，$\delta>0$。在 (1) 中取 $R\asymp h^{-2/(9/2+\delta)}$，得 $\gamma=4/(9/2+\delta)<8/9$。另一方面有 $\Sigma(t)\lesssim t^b$，其中 $b=32/61$，见[表面谱近零的质量](release.md#表面谱近零的质量)。下述处理允许已知的是压强本身的下界。

令 $0<h<t$。在谱积分中，$(t,\infty)$ 的贡献至多 $2(h/t)^2\Sigma(t)$。取 $h=c_0 t^{(2-b)/(2-\gamma)}$，$c_0$ 充分小，使该项不超过 $h^\gamma$ 下界的一半。又 $\Gamma_\beta([0,v])\lesssim\sqrt v$，故 $(0,h^3)$ 的对数积分至多 $C h^{3/2}\log(2/h)$，可按二进区间逐段估计。剩余区间 $[h^3,t]$ 的核至多 $C\log(2/h)$。于是
$$
      \Gamma_\beta([0,t])\gtrsim
                  t^{\gamma(2-b)/(2-\gamma)}/\log(2/t).
$$
因 $\gamma(2-b)/(2-\gamma)<(4/5)(90/61)=72/61$，得 (3)。
