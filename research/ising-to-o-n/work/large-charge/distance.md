# 大压强时的源端距离和割面净荷

沿用[谱二阶矩](speed.md)的自由侧壁柱、$F_N,D_N,P_N$。设 $\beta=\beta_\chi$，
$$
 G=g(\mu),\qquad T=G/\mu^3\ge4,\qquad
 h M(h)=\mu^3,\qquad H M(H)=G,\qquad \epsilon=h/H\le T^{-1/2}.
$$
取 $0<\mu\le1$，先固定 $\mu$，时间方向穷竭后再扩大自由截面。下文第一组结论没有纪录性条件。

## 单份净流需要的轴向长度

对 $h>0$，取时间自由的有限柱，纵场接到固定外端，化学势 $v$ 加在时间键上。将每个源端和每条普通键按内积展开，在每点对半边配对。按[倾斜磁化 (4)](detachment.md)，可使每条开放路径按两种定向的正权相加，权中含两端时间差 $d$ 所给的 $\cosh(vd)$。给定配对，净时间流总和的条件均值为各条开放路径的 $|d|\tanh(v|d|)$ 之和，闭圈不贡献。每点的源端数均值按体积平均趋于 $p_v=h\partial_h F_N(v,h)$，净时间流均值按体积平均趋于 $j(v)=\partial_v F_N(v,h)$。两式均在固定截面取无限时间，正场保证自由端的非零首投影及一阶导数收敛。

对所有充分大的自由截面和每个 $\mu\le v\le2\mu$，
$$
 \boxed{\quad p_v\le C\epsilon\,\mu j(v).\quad}                         \tag{1}
$$
因此对任一 $s>0$，轴向两端相距至多 $s/(\epsilon\mu)$ 的开路所承载的平均净流比例，其时间极限上界至多 $Cs$。特别地，至少一半净流由两端相距
$$
 |d|\ge c/(\epsilon\mu)\ge c\sqrt T/\mu
$$
的开路承担。这是对净流的加权结论，没有要求半数路径如此长。

事实上 $D_N(\mu,h)\ge G/2$ 在充分大截面成立，故 $j(v)\ge G/(2\mu)$。由[支撑平面估计](speed.md)，
$$
 p_v\le\frac{h}{H-h}\left[P_N(H)+v j(v)\right]
 \le 2\epsilon\left[G+2\mu j(v)\right]\le 8\epsilon\mu j(v).
$$
在有限柱先把所选短开路每条的贡献放大到 $s/(\epsilon\mu)$，条数至多为源端数的一半，再取时间极限，即得所述比例。这比仅从无偏移的二阶矩作指数截断所获的对数距离长，但所用的场是 $h$，并非 $H$。

## 多数偏移的净荷方差

再要求 $g(8\mu)\le C_0 G$，例如 $T$ 为 $[\mu,1]$ 上的纪录且 $8\mu\le1$。此时常数可依赖 $C_0$。对所有充分大的截面，在 $[\mu,2\mu]$ 内至少一半长度的 $v$ 上，时间割面净荷 $q$ 在无限时间平稳态下满足
$$
 \boxed{\qquad
 \frac{\operatorname{Var}_{v,h} q}{\mathbb E_{v,h}q}
       \le C\sqrt{\epsilon}\le C T^{-1/4},\qquad
 cNG/\mu\le\mathbb E_{v,h}q\le CNG/\mu .
 \qquad}                                                              \tag{2}
$$
该组偏移可依赖截面。事实上 $F_N(4\mu,h)\le [g(8\mu)+P(2h)]/2\le C G$ 由联合凸性，故 $j(2\mu)\le C G/\mu$。选取 $j'(v)\le C'G/\mu^2$ 的部分，由 $j'$ 非负及其积分上界可达所需长度。由[谱表示 (4)](growth.md)及[精确 Ward 谱矩](speed.md)，对 $V(v)=\operatorname{Var}_{v,h}q/N$ 有
$$
 V(v)^2=\left(\int d\nu_v\right)^2
 \le j'(v)\int\tanh(E/2)\,d\nu_v(E)
 \le \tfrac14 j'(v) p_v .
$$
末步用了 $\tanh(E/2)\le\sinh^2(E/2)\coth(E/2)$。代入 (1) 及均荷估计即得 (2)。

令 $A=NG/\mu$。当 $T$ 充分大时，同组偏移还有
$$
 \Pr_{v,h}\{q\le\tfrac12\mathbb E_{v,h}q\}
  +\Pr_{0,h}\{q\ge\tfrac12\mathbb E_{v,h}q\}
 \le 2e^{-c A\log T}.
$$
由[无偏移方差 (7)](growth.md)有 $\operatorname{Var}_{0,h}q\le C A/\sqrt T$，因 $D_N(\mu,h)\le C G$。两种荷律分别用[实根指数矩 (3)](interface.md)，取参数 $-(\log T)/8$ 和 $(\log T)/8$，二阶余项至多 $C A T^{-1/8}$，线性项至少 $c A\log T$，故得此界。

这里单份流的源端距离与[谱二阶矩](speed.md)读出的双份差流能量分属不同展开，不能互相取倒数。尚缺利用临界性给单份净流的长距离贡献作上界，或给双份的慢谱作上界。
