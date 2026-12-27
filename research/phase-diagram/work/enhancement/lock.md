# 锚点的两种角读数及消去终点边缘响应

研究推导，待复核。沿[钉住一端](moor.md#三分量及两块大小)，取 $N=k+l$，$k,l\in\{1,2\}$，有限连通零场普通指数图。钉住 $s_a$ 为第一块的第一根轴，记 $r_i$ 为第一块长度平方，$\nu$ 为 $a$ 之外的半径表律。$P_{ij},U_{ij}$ 是带半径的两张条件角图点积。$P_i=P_{ai}$，$P_a=1$。以下固定 $b\ne a$，记
$$
   G=\langle C_{ab}\rangle,\qquad
   H_b=\frac1l\sum_{i\sim a}J_{ai}U_{bi},\qquad
   V_{bi}=\frac2l P_i U_{bi}\quad(i\ne a).
$$
$P_b$ 是所有表坐标的不减函数，$H_b$ 不增。两者和每个 $V_{bi}$ 都非负，且给定表后对每一根真边强度不减，包括试加边。

## 结论

可以选出仅依赖终点 $r_b$ 的两份非负权 $p(r_b),h(r_b)$，使
$$
       W=p(r_b)P_b+h(r_b)H_b,\qquad
          \boxed{\qquad E_\nu[W\mid r_b]=G.\qquad}                  \tag{1}
$$
更特别的是，**固定这两份权不变，在任一其它非负强度表 $J'$ 下**仍有
$$
                     G'=\nu'[p P_b'+h H_b'] ,                        \tag{2}
$$
其中撇号表示改键后的图。因此 $J'\ge J$ 时
$$
        G'-G\ge\nu'[W-G].
$$
对单边方向 $e$ 有
$$
  \operatorname{Cov}(C_{ab},C_e)
      =\nu[p\,\partial_{J_e}P_b+h\,\partial_{J_e}H_b]
             + E_\nu\big[\operatorname{Cov}_\nu(W,P_e+U_e\mid r_b)\big].
                                                                    \tag{3}
$$
第一项非负。第二项已无终点半径的边缘响应，仍要控制其它各点的条件响应。若固定该端后 $W$ 为常数，便给出所需符号。未证明一般情形。

## 逐表的旋转式

记第一块沿 $s_a$ 的坐标为 $X$，第二块一根轴为 $Y$。对 $a$ 之外全部自旋同时作 $\delta X_i=Y_i,\ \delta Y_i=-X_i$。内部边不变，接触 $a$ 的边产生 $\sum J_{ai}Y_i$。在 $Y_b\varphi(r)$ 上分部，给定表后两块独立，得到
$$
             \nu[(P_b-H_b)\varphi]=\nu\sum_{i\ne a}V_{bi}\partial_i\varphi .
                                                                    \tag{4}
$$
于是 $\nu P_b=\nu H_b=G$，且对任意表函数 $\varphi$，
$$
     W_\varphi=(1-\varphi)P_b+\varphi H_b
                              +\sum_{i\ne a} V_{bi}\partial_i\varphi
$$
在任意强度表下按对应角核与半径律算出的均值都是该图的 $G$。只要 $\varphi\in[0,1]$ 且逐坐标不减，$W_\varphi$ 在每张固定表上随真键不减。因 $U_{bb}=1-r_b$，还可放宽对终点的条件。对 $\varphi=h(r_b)$，只要
$$
         h\ge0,\qquad p=1-h+(2/l)(1-r_b)h'\ge0                      \tag{5}
$$
即可。此处 $h'$ 表示普通导数。此时 $W_\varphi=p P_b+h H_b$。

## 一维选择

记 $x=r_b$，设其概率密度为 $m(x)$，写
$$
   P(x)=E_\nu[P_b\mid x],\quad H(x)=E_\nu[H_b\mid x],\quad
   V(x)=(2/l)(1-x)P(x).
$$
由[半径格条件](../../../ising-to-o-n/work/phase-diagram/tilt.md#二倾斜场轴)，固定 $r_a=1$ 后条件均值 $P(x)$ 不减，$H(x)$ 不增。$P(x)>0$ 于开区间，沿从 $a$ 到 $b$ 的正边路应用角图的共端点下界即可。$m$ 是 $\operatorname{Beta}(k/2,l/2)$ 密度乘严格正的光滑函数，$P,H$ 也光滑至边界。$P(x)$ 在零处有一阶零点，由角积分的正幂级数或沿路下界均可验证。由 (4)
$$
                 (mV)'=m(H-P),\qquad
                    (mV)(0)=(mV)(1)=0.
$$
取
$$
        h(x)=\frac{\int_0^x [G-P(s)]m(s)\,ds}{m(x)V(x)} .
$$
分子非负，因为 $P$ 不减且均值为 $G$。用 $H$ 不增及同一均值，类似得到
$$
     1-h(x)=\frac{\int_0^x[H(s)-G]m(s)\,ds}{m(x)V(x)}\ge0 .
$$
两个端点均可消去相同的正幂因子，故 $h$ 延拓为光滑函数。微分得
$$
                 [1-h+(2/l)(1-x)h']P+h H=G .
$$
因而 (1) 成立。还要验证 (5) 中的 $p\ge0$。当 $H(x)\le G$ 时由 $h\le1$ 足够。若 $H(x)>G$，则
$$
  m(x)V(x)[G-h(x)H(x)]
   =\int_0^x
      \{G[H(s)-H(x)]+P(s)[H(x)-G]\} m(s)\,ds\ge0 .
$$
故 $p\ge0$ 也成立。最后固定所得 $h,p$，用 (4) 即得 (2)。求导时，$\nu$ 的对数密度导数是 $P_e+U_e$ 的居中量。由 (1) 对 $r_b$ 作条件分解，便得 (3)。
