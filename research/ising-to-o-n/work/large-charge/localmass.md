# 局部二点可比时，削弱桥的一访保留全部远端质量

**研究稿，待复核。** 设 $z_x=e^{\mathrm i\theta_x}$，在三维零场最近邻铁磁 XY 取 $\beta=\beta_\chi$。下标为点，未加上标的矩是在全格取自由盒穷竭所得。写
$$
 G_{xy}=\langle z_x\bar z_y\rangle,\quad K_{xy}=\langle z_x^2\bar z_y^2\rangle,\quad
 H_{ab}(x)=\langle z_x^2\bar z_a\bar z_b\rangle,\quad
 g(r)=G_{0,re_1},\quad k(r)=K_{0,re_1}.
$$
用最大范数。固定 $0<\eta<1/2$，$\alpha=3/2+\eta$，定义
$$
 v_i=2^{3i/2}\sqrt{k(2^i)},\qquad V_i=\max_{0\le j\le i}2^{-\eta(i-j)}v_j,
 \qquad b(s)=s^{-3/2}V_{\lfloor\log_2 s\rfloor}\quad(s\ge1).
$$
由单调性，$1\le l\le s$ 时 $b(s)\lesssim b(l)\lesssim(s/l)^\alpha b(s)$，$b(1)>0$。

## 命题

在包含非空有限集 $E$ 和点 $w\notin E$ 的有限自由图上，允许随机的边强 $0\le J_e\le\beta_\chi$，缺边按零计。$\mathbb E$ 只对图和耦合积分，也允许总质量至多一的测度。设存在固定 $\rho>0$ 使几乎处处有
$$
             G^J_{xy}\ge\rho G_{xy}\qquad(x,y\in E).
                                                                         \tag{1}
$$
设 $M=\max_{u\in E}\mathbb E G^J_{uw}$。对任一 $t\in E$ 及任一边长 $s\ge1$ 的半开格盒 $F$，
$$
 \boxed{\qquad
       \mathbb E\sum_{x\in E\cap F} H^J_{tw}(x)
                         \le C M\,s^3 b(s) .
 \qquad}                                                                \tag{2}
$$
$C$ 只依赖 $\rho,\eta$ 及固定模型。无需在 $w$ 处或 $E$ 到 $w$ 之间保留下界，$t$ 也可以远在 $F$ 之外。若在每个样本上 $E$ 内所有二点都与全格一致可比，但 $G^J_{uw}$ 的均值只有全格界的 $u$ 倍，(2) 在右端保留整个 $u$。[浅层三标记估计 (5)](kernelgain.md)保留 $u^{2/3}$，[有限桥任意阶估计 (3)](finitebridge.md)和 Hölder 可保留 $u^{1-1/p}$，这两项均不要求 (1)。

## 保留唯一一根远腿

用 $C^J(S)$ 表示归一化 Fourier 矩，在荷表中点名表示单位正荷。若 $t,x,y,z\in E$，三个标记 $x,y,z$ 互距至少 $l\ge1$，与 $t$ 的距离都至少为三点直径的四倍，令
$$
 \kappa=k(\lfloor l/8\rfloor),\qquad
 D=\{t,x,y,z\},\qquad
 B_J=\sum_{u\in D}G^J_{uw},\qquad
 A_J=\sum_{q\in\{x,y,z\}}\sum_{p\in D\setminus\{q\}} H^J_{pw}(q).
$$
则
$$
            C^J(2x+2y-2z-t-w)\lesssim
                   \kappa\big(A_J+\sqrt\kappa B_J\big).                \tag{3}
$$
下文隐常数允许依赖 $\rho$。与[三标记 (7)](threemark.md)的区别是从不放大含 $w$ 的整项。具体地，从 $x$ 开始与 $x-z$ 交换，按[开迹交换 (3)](dipole.md)右边需控制三项
$$
 \frac{K^J_{xz}}{G^J_{xz}} C^J(x+2y-z-t-w),\quad
 \frac{H^J_{zw}(x)}{G^J_{xz}} C^J(2y-2z+x-t),\quad
 \frac{H^J_{zt}(x)}{G^J_{xz}} C^J(2y-2z+x-w).
$$
用 [逐腿反射 (1)、(2)、(7)、(9)](pointmirror.md) 于全格局部因子，削弱图上的上界来自 Ginibre。$t$ 到标记的全格二点不超过任意两个标记间的全格二点，由一范数和最大范数比较得到。

* 第一项的比值至多 $C\kappa/g(l)$，因 (1) 可将分母换为全格。抽出 $2y$ 的两个伙伴，余下各项分别为 $H^J_{tw}(y)G^J_{xz}$、$H^J_{tz}(y)G^J_{xw}$、$H^J_{zw}(y)G^J_{xt}$，和至多 $C g(l)(A_J+\sqrt\kappa B_J)$。
* 第二项中局部六点至多为 $C\kappa(G_{xt}+\sqrt{G_{yt}G_{zx}})\le C'\kappa G_{xz}$。
* 第三项中的六点用有限图的六点交换，再对四点配对，得
$$
 C^J(2y-2z+x-w)
   \le C\kappa B_J+
                 H^J_{zw}(y) H^J_{yx}(z)/G^J_{yz}.
$$
这里 $K^J_{yz}/G^J_{yz}\lesssim\kappa/g(l)$，四点中必有一对局部腿。由 (1) 和逐腿反射，
$$
 \frac{H^J_{zt}(x)}{G^J_{xz}}\lesssim\sqrt\kappa,\qquad
 \frac{H^J_{zt}(x) H^J_{yx}(z)}{G^J_{xz}G^J_{yz}}
      \lesssim\kappa\sqrt{G_{xt}/G_{yz}}\le\kappa\,C .
$$
这就证明 (3)。在含 $w$ 的六点里没有使用削弱图的反射正性。

## 一访的自洽估计

若 $M=0$，由 $H^J_{tw}(x)\le G^J_{tx}G^J_{wx}$ 直接得证。否则令 $Z$ 为一与 (2) 左边除以 $M s^3 b(s)$ 在所有 $t,F,s$ 上的上确界两者之大。因 $E$ 有限且 $s^3 b(s)\gtrsim s^{3-\alpha}$，$Z$ 有限。从 [单链接合 (3)](orderhit.md) 取端点 $t,w$、第一色外腿、除以真空配分的球面配对测度 $\mu^J_{tw}$。令 $\nu=\mathbb E\mu^J_{tw}$，质量至多 $M/2$，令 $P_x$ 为开链接合数除以二加该点总接合数的两倍。则
$$
 0\le P_x\le1/2,\qquad
 \int P_x\,d\nu=\tfrac18\mathbb E H^J_{tw}(x).
$$
只在 $x\ne t,w$ 用第二式。按[三标记切开 (10)](threemark.md)，依开链次序切三次交替换色，再将每个异色插入写作 $(z^2-\bar z^2)/(4\mathrm i)$，$\int P_xP_yP_z\,d\nu$ 至多为 (3) 左边的期望及其标记排列之和乘常数。

先设 $F$ 中各点到 $t$ 距离至少为 $4s$。在其中取边长 $d\le s$ 的子格 $B$，设 $l=d/L\ge1$，$L$ 为稍后固定的大二次幂。在 $E\cap B\cap F$ 内对互距至少 $l$ 的有序三元组求和。对 (3) 的 $A_J$，固定 $p$ 所在标签和另一个自由标记，再对 $q$ 求和。若 $p=t$，固定另外两个标记。两种情形中至多都只有 $d^6$ 种固定方式，余下的和由 $Z$ 定义至多 $Z M d^3 b(d)$。这里用的是同一集 $E$、同一图分布，但容许端点 $t$ 换成另一标记。$B_J$ 的总和至多 $4d^9 M$。因 $\sqrt\kappa\lesssim_L b(d)$，推出
$$
 \sum_{x,y,z\ {\rm 分离}}\int P_xP_yP_z\,d\nu
                    \lesssim_L Z M d^9 b(d)^3 .                      \tag{4}
$$

用 $d=L^j$ 的嵌套格，$1\le d\le s$，把每格与 $E\cap F$ 相交。令 $T_B$ 为交集上的 $P_x$ 之和，$U(d)=\sum_B\int T_B^3d\nu$。逐样本按 $P_x/T_B$ 独立抽三点，零总量跳过。若有至少一半概率某对距离小于 $d/L$，某一子格必占至少 $1/162$ 的质量，由并集界及每点至多涉及 $27$ 个子格可知。其余样本上 $T_B^3$ 至多为分离三元组权之和的两倍。用 (4) 及格数界得
$$
 U(d)\le C_1 U(d/L)+C_L Z M s^3 d^6 b(d)^3,\qquad U(1)\lesssim Ms^3 ,
$$
$C_1$ 与 $L$ 无关。交边格仍用其所在完整格计算 $Z$。取 $C_1<L^{6-3\alpha}$，从最大 $L$ 幂向下展开，因 $b(d)\lesssim(s/d)^\alpha b(s)$，几何和及底层合计至多 $C Z M s^9 b(s)^3$。最大格只有 $O_L(1)$ 个，用 Hölder 和总质量得到
$$
                  \mathbb E\sum_{x\in E\cap F}H^J_{tw}(x)
                         \lesssim Z^{1/3} M s^3 b(s).                 \tag{5}
$$

若 $t$ 到 $F$ 的距离小于 $4s$，按到 $t$ 的距离分二进壳，每个半径 $r\le 8s$ 的壳用有界个边长约 $r/16$ 的格盒覆盖，使每盒满足 (5) 的分离条件。有界距离直接用 $\mathbb E H^J_{tw}(x)\le M$。由 $3-\alpha>0$，各壳 $r^3 b(r)$ 之和至多 $C s^3 b(s)$。于是 $Z\le C Z^{1/3}$，证得 (2)。

命题本身只用自由态的逐腿反射、有限图交换和单链接合，在存在 (1) 时也适用于其它固定正逆温度。临界性将用于验证足够大的局部区域满足 (1)，以及给出远端质量 $M$ 的深度上界。仅由局部耦合未削弱不能直接断言 (1)。
