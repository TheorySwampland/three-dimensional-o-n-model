# 有指定均值的周期块与压强误差

研究推导，待复核。四分量最近邻，$0<\kappa\le\gamma$ 在固定正紧段。按[有向流记号](label.md)积分被动配分及半径，只在活动边保留两向非负整数 $n^\pm$，净流 $I=n^+-n^-$，每向原系数 $\gamma/2$。用 $v\in\mathbb R^3$ 作平移不变偏移。长方周期盒 $D$ 各边长在 $[\ell,2\ell]$，$\ell\ge4$。$V=|D|$，$p_D(v)=V^{-1}\log Z_D(v)$，$p$ 是[体极限](strict.md#极限的说明)，$\sigma=p^*$。记 $H(v)=2+e^{|v|_\infty}$。

## 切开一个周期

有
$$
   p(v)-C H(v)\log(\ell H(v))/\ell
              \le p_D(v)\le p(v)+C \log H(v)/\ell .                 \tag{1}
$$
先说明两条共同的估计。

* 对任一周期，$\sum_e E[n_e\log(2+n_e)]\le C V H\log H$，$e$ 扫两向箭。实际上把所有箭乘 $e$（自然对数底），去掉约束和活动半径，用 $Z_D(v)\ge1$，即得 $E\sum n_e\le C V H$。再把权乘 $\prod_e\exp[\tfrac12 n_e\log(2+n_e)-n_e\log H]$，同法用阶乘求和得所需估计。平移不变性给逐边同阶界。
* 在全周期各点加 $h(z+\bar z)$，则
$$
                     0\le\log Z_D(v;h)-\log Z_D(v)\le2h V .
$$
由[两荷源不等式](label.md#两张对置的源表)，两个对数导数之积至多一。平移不变和两种荷总量相同使它们相等。对 $h$ 积分即可。给自由盒 $D$ 规定净出表 $d$ 和额外幂 $\prod r_x^{l_x}$，$l_x\ge|d_x|$，则
$$
       Z_{D,d,l}^{\rm free}(v)\le
         Z_D(v)\,e^{2hV}\prod_x |d_x|!\,h^{-|d_x|}.                \tag{2}
$$
确实先补入周期边，只保留原有箭，被动跨缝项可取常数项。再在各点取恰好抵消各荷的场腿，额外幂降为 $|d_x|$ 只会增加权。被动项的常数项下界在给定半径后展开被动圆周即得。以下也会使用对称反向比较，每删一条被动边，给定活动箭后权的变化在 $e^{\pm C}$ 内，由实被动作用有界。

在一个各向为 $D$ 整数倍的大周期按 $D$ 平铺，给定穿块的全部活动箭，用计数熵加平均对数权写大周期的对数配分。每条穿块箭的熵至多 $C\log H$，由给定均值时的几何分布熵上界。穿块的对数边权上界每条 $C H$，被动跨块作用可删。其余每块的条件权和由 (2) 上估，$h=\ell^{-1}$，所得每点误差至多 $C(H\log H+H\log\ell)/\ell$。取大周期极限即得 (1) 的左边。

反过来，小周期先给定所有穿缝活动箭，称为缝表 $\omega$。逐向全部净流的和由缝表确定，恰等于该方向的穿缝净流之和乘对应边长，由逐截面守恒。按缝表分拆的熵至多 $C V\log H/\ell$。故至少有一种缝表的对数配分不小于全配分对数减去该熵。以同一缝表铺满大周期，内部各自独立，缝表改接相邻复制盒，所有点的活动幂不变，被动跨缝作用只付 $C V/\ell$。取极限给 (1) 的右边。

## 每种均值只需四份缝表

固定充分小的 $\epsilon>0$，以 $r\to\infty$ 作尺度。以下取
$$
  \ell=2\lceil r^{1/20}\rceil,\qquad L=r^{20\epsilon},\qquad
  \epsilon\le 10^{-6}.
$$
对边长 $\ell$ 的活动周期立方体，给定缝表后，只留全体活动箭总数不超过 $L\ell^3$ 的部分。对有正权的每份表，记
$$
         j_\omega=\ell^{-3}\sum I,\qquad
         c_\omega=-\ell^{-3}\log Z_{\ell,\omega}^{\le L}(0)
$$
为净流均值及不带偏移的代价，表集记作 $\mathcal W$。于是 $|j_\omega|\le L$ 且 $|c_\omega|\le C L\log r$。后一界的上侧在任取一份允许箭表后将半径限制在固定正底区间即得。

对任意 $|j|\le r^{8\epsilon}$，存在 $m\le4$、$\omega_i\in\mathcal W$ 和非负权 $\alpha_i$ 满足
$$
 \boxed{\qquad \sum\alpha_i=1,\quad
       \sum\alpha_i j_{\omega_i}=j,\quad
       \sum\alpha_i c_{\omega_i}\le\sigma(j)+r^{-1/30}.
                \qquad}                                          \tag{3}
$$
事实上记 $P(v)=\max_{\mathcal W}(j_\omega\cdot v-c_\omega)$。当 $|v|_\infty\le 12\epsilon\log r$ 时，总箭数过大的权由给全部箭乘 $e$ 至多为 $\exp(-L\ell^3/2)$。表数至多 $\exp(C\ell^2\log r)$，由 (1) 得
$$
                        P(v)\ge p(v)-r^{-1/30}.
$$
此处 $P(0)\le C$，而在 $|v|_\infty=12\epsilon\log r$ 时 $P(v)\ge c r^{12\epsilon}$，故对给定 $j$，$j\cdot v-P(v)$ 的极大点在此盒内部。极大点的活动仿射片斜率中，$j$ 属于其凸包，否则分离方向可改善极大值。选不超过四项的凸组合，所得平均代价等于 $P^*(j)\le\sigma(j)+r^{-1/30}$。这一步没有假设压强可微。
