# 任意端距的增长盒及镜面根相遇

**研究稿，待复核。** 取三维最近邻铁磁 XY 在自由磁化率阈值 $\beta_\chi$ 的零场自由态。用[双端增长盒](endbox.md)和[实际根相遇](rootcollision.md)的记号。假定每个方差定标的磁场标度子列极限四点都满足 Wick 分解。每次先固定位置和半径，取自由盒穷竭。

## 取消合格远端条件

设 $n=|a-b|_\infty$，取一份物理源 $a-b$ 的有向流，在 $a,b$ 两端平移回原点，第二端反转箭头。记两端联合律为 $J_{a,b}$，第一边缘为 $\pi_{a,b}$。$q$ 是[任意方向单端极限](densityfree.md)。对任意固定 $0<\lambda<2/7$、$1\le H\le n^\lambda$，有
$$
 \boxed{\quad
        \|J_{a,b}-q\otimes q\|_{1,Q_H}
         \le C_\lambda(\log n)^{-1/2},\qquad n\ge 2 .
 \quad}                                                               \tag{1}
$$
常数不依赖端向或端点二点值。位置用最大范数，$Q_H$ 是半径 $H$ 的格点立方体，读数包括其内部边的全部有向重数。两盒若重叠则放大常数即可。与[双端增长盒 (1)](endbox.md)相比，这里把半径指数从 $1/5$ 提高至 $2/7$，并消去了 $G_{ab}\gtrsim A_n$。特别地，$q$ 的立方对称性允许第二端再作反射。

因此有以下加强。

* [真实镜面根条件命中 (1)–(2)](rootprefix.md)在任意镜面距离 $n$ 都成立，把其中 $r^{16}\le n$ 换成 $r^{30}\le n$ 即可。仍能取至少 $c\log\log n$ 个稀疏半径。
* [真实根与独立探针相遇 (2)](rootcollision.md)中放宽至 $r_+^{30}\le n$，同时去掉 $g(2n)\ge\kappa A_n$ 及探针的 $G(b)\ge\kappa A_{|b|}$。只需探针端距至少 $n$。故在每个足够大的镜面距离，单条实际触面根迹与独立的单荷加真空重配探针的共同访问点数依概率发散。若 $\limsup_{|x|\to\infty}K(x)/G(x)^2>0$，其中 $K$ 是荷二二点，则普通链同样适用。

## 选中间壳

记 $G(x)$ 为点积二点，$g(l)=G(le_1)$，$X_l=\sum_{Q_l}G$，$A_l=X_l/l^3$。由[行列式推论 (1)](conedrop.md)和[临界反射 (5)](../os/reflection.md)，对每个充分接近 $5/3$ 的 $p>5/3$，
$$
   c_p l^{2p/(2p-1)}\le X_l\le C_p l^p .
$$
固定参数
$$
       \lambda/(2-p)<\alpha<2/(2p-1),\qquad
       (2p-1)\alpha/2<\gamma<1 .
$$
这是可行的，因为 $2(2-p)/(2p-1)\to2/7$。按[选半径](endbox.md)同一证明，在 $[n^\alpha,n^\gamma]$ 有至少 $c\log n$ 个二进半径满足 $g(6r)\ge c_0 A_r$。确实 $X$ 从 $32 n^\alpha$ 到 $n^\gamma$ 增长了至少一个正幂因子。由固定倍增，有至少 $c\log n$ 步的外半壳质量占固定比例，再用位置比较并将该步半径除以十六即可。以下固定这些半径组成的 $I$，$m=\#I$。由[相对差分 (1)](relativegradient.md)，有
$$
 \sup_{|v|\le 10n^\gamma}
 \left|\frac{G(b-a+v)}{G(b-a)}-1\right|
       \le C n^{\gamma-1}\log^2(2+n)\le C n^{-\delta}             \tag{2}
$$
其中 $\delta>0$ 固定，以下可减小。

## 先取第一边缘

在原物理流旁加独立真空，用同向叠加的均匀配对开迹，$I_x$ 为访问 $x$ 的指标。置
$$
 V_r=\{y:r\le|y-a|<2r\},\quad w(y)=G_{by}/G_{ab},\quad
 N_r=\frac{\sum_{y\in V_r} I_y}{\sum_{y\in V_r}G_{ay}w(y)} .
$$
在有限盒中分母先用有限盒值。以下矩估计取自由盒上极限。由[一访及二访 (2)](endpointkernel.md)，$\mathbb E N_r=1$ 且
$$
 \mathbb E I_x I_y\le
  G_{xy}\left(\sqrt{G_{ax}w(y)}+\sqrt{G_{ay}w(x)}\right)^2.
$$
由 (2)、$\sum_{y\in V_r}G_{xy}\le X_{4r}$ 对 $x\in V_r$ 成立，及壳上 $G_{ay}\asymp A_r$，有 $\mathbb E N_r^2\le C$。当 $r,R\in I,\ R\ge8r$，两壳上 $G_{ay}/G_{ax}\lesssim A_R/A_r\lesssim r/R$，这里 $x\in V_r,y\in V_R$，用了[滑动红外界](../infrared/scale.md)。平移壳后边界代价至多 $C r R^2 A_R$，故
$$
   \sum_{y\in V_R}G_{xy}\le \sum_{y\in V_R}G_{ay}+C r R^2 A_R,\qquad
   \mathbb E N_r N_R\le 1+C\left(\sqrt{r/R}+n^{-\delta}\right).
$$
相邻壳用二矩。故以 $m^{-1}\sum_{r\in I}N_r$ 作密度，律的改变在质量绝对值和下至多 $C(m^{-1/2}+n^{-\delta/2})$。

对给定访问 $y\in V_r$ 的条件律，用[中间换向 (2)–(3)](endbox.md)。反向从 $y$ 到 $b$ 的终段，连同所有不经 $y$ 而碰右读数盒的闭圈，得独立物理源 $a-y,b-y$。在任一端 $u=a,b$，例外从 $x\in u+\partial Q_{H+1}$ 逆向追到 $z\in u+\partial Q_{\lfloor r/4\rfloor}$。单对切口的概率上界是
$$
  C\frac{C(a-y+x-z)\,C(b-y+x-z)}{G_{ay}G_{by}}\le C' A_r^2 ,
$$
其中 $C(P)$ 表荷矩。第一分子用复 Wick 上界的两项 $G_{ay}G_{xz}+G_{az}G_{xy}$，各腿均长至少 $cr$，故至多 $C A_r^2$。第二分子换 $a$ 为 $b$，每项有一腿的位移在正负 $b-a$ 之一的 $O(r)$ 邻域，故由 (2) 至多 $C G_{ab} A_r$。这与分母中的 $G_{by}\asymp G_{ab}$ 精确匹配，不要求 $G_{ab}\gtrsim A_n$。所有切口总代价至多
$$
   C (H+1)^2 r^2 A_r^2\le C n^{2\lambda-2(2-p)\alpha}.
$$

将偏置后的选点权 $G_{ay}G_{by}$ 用 (2) 换成正比于 $G_{ay}$，得到
$$
 \left\|J_{a,b}-
    \frac1m\sum_{r\in I}
       \frac{\sum_{y\in V_r}G_{ay}(\pi_{a,y}\otimes\pi_{b,y})}
            {\sum_{y\in V_r}G_{ay}}\right\|_{1,Q_H}
        \le C_\lambda(\log n)^{-1/2}.                              \tag{3}
$$
这里每次先固定 $n,H,I$，在有限盒换向后只对局部读数取极限。无需把第二份物理流上的外端从 $y$ 直接移到 $a$。

取 (3) 第一边缘。混合项与 $b$ 无关。保持 $n,H,I$ 不动，把实际端点换成任一更远的 $b'$，(2) 对原有位移范围仍有相同上界，全部证明仍适用。送 $|b'-a|\to\infty$，由单端唯一性，$q$ 和同一混合边缘也有此误差。三角不等式给出 $\pi_{a,b}$ 和 $q$ 的比较。该第一边缘结论对所有 $\lambda<2/7$ 已成立。因此取 $\lambda<\lambda'<2/7$，对 $|b-y|=n+O(n^\gamma)$ 及 $H\le |b-y|^{\lambda'}$，将 (3) 内 $\pi_{b,y}$ 一致换成 $q$。余下第一边缘的混合项刚已比较完毕。得到 (1)。

## 真实根与探针

把镜面根按单纯形份额偏置并切开标记后，根盒内全部读数可由物理源 $a-a'$ 的两端读数再施同一随机核得到，见[条件命中](rootprefix.md)。核包括同向配对、编号和单纯形权。半径 $r$ 时两分支的首次出盒前缀、其壳质量及允许的旧读数只需要半径 $r^8+2$。取 $8/30<\lambda<2/7$。如 $r^{30}\le n$，由 (1) 换为 $q\otimes q$ 的总误差至多 $C/\sqrt{\log n}$。

先固定 $r$，让原条件命中文的合格镜面距离 $n'$ 趋于无穷。这样的列由[反射纪录 (4)](../os/reflection.md)及该处的轴向比较给出。该文 (1) 因而适用于 $q\otimes q$ 再施上述核。现换成实际镜面距离 $n$，误差吸收入 $(\log r)^{-1/2}$，得所述条件命中。原文的鞅证明原样给多壳结论，稀疏选壳上限换成 $n^{1/30}$ 仍有 $c\log\log n$ 项。

同样，固定[相遇下尾 (2)](rootcollision.md)的整个有限指标集 $I$，先用合格 $n'\to\infty$ 及无穷远探针，保留该文只数首次出盒前共同访问的版本。其事件只读半径 $r_+^8+2$ 的两个根邻域和一个独立探针邻域。回到任意 $n\ge r_+^{30}$ 和任意距离至少 $n$ 的探针外端，根端用 (1)，探针用第一边缘估计。加独立真空、再配对或仅对单份流配对都是共同随机核。因此整件事的代价至多 $C/\sqrt{\log n}$，无需乘指标数，普通链版本仍须原来的荷二条件。所有有限盒结论按前缀读数先取上极限。没有给出两份未偏置真空的[最大重叠尾界](rootbubble.md)。
