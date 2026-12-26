# 两次换端把首入行和接到磁四阶的严格增长

**条件推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。采用[指定环](annular.md)的普通盒和 $X_R$、$a_R=X_R/R^3$、真二荷单位 $b_R$、比值 $d_R=b_R/a_R$ 及普通桥时间单位 $\Gamma_R=R^3 b_R$。另记
$$
 M_R=R^3 a_R^2,\quad S_R=\sum_{i\in Q_R}z_i,\quad
 D_R=1-\frac{\langle |S_R|^4\rangle}{2\langle |S_R|^2\rangle^2}.
$$
先假设[普通超一次历史](../pole/history.md)成立。以下只用原格点普通桥的首入及一次迟返，从两项近远行和比较推出非高斯格距上的严格限制。不假设 $M_R$ 与过去的平方泡图可比。

## 两项待证的格点比较

在有限自由盒中取普通复桥 $\mu_{ab}$，总质量为该盒的点积二点。在到达步停止，未读本次耗时或终止，记 $y$ 为位置，$q$ 为各点剩余时间。用[首越带](band.md)的余图行
$$
 H^q_{yz}=\sqrt{q_yq_z}\ G^{\sqrt q J\sqrt q}_{yz},\qquad
 U_r^q(y)=\sum_{z\in Q_r(y)}H^q_{yz},\qquad
 J_r^R=\frac{a_R U_r^q(y)}{X_r H^q_{yb}}.
$$
只在停到的样本上使用该比值。对到达前缀可判断的事件 $E$，包括停止要求，有
$$
 \int_E J_r^R\,d\mu_{ab}
   =\frac{a_R}{X_r}\sum_z\mu_{az}\{E,\ z\in Q_r(y)\}.              \tag{1}
$$
右侧仍用原来的前缀规则。这是[停后换端](../../non-gaussianity/competition/stop.md#连续时间与改换终点)，有限连通盒内每个实际到达的前缀对原终点的响应严格正。

取 $B=Q_r(o)$，$\delta R\le |b-o|\le C R$，$\delta,C>0$ 固定，$r\to\infty$、$R/r\to\infty$。下列比较均要求对充分大自由盒成立，阈值可依赖所用有限几何。每个固定 $\zeta>0$ 允许不同常数 $c(\delta,C,\zeta)>0$。

* **首入**。再取 $\delta R\le |a-o|\le C R$，停在首次进入 $B$。事件 $E$ 可取停到，也可在此以前另限
  $$
    \sum_{j=1}^n T_{\rm pre}(I_{s_j}(o))/\Gamma_{s_j}\le1 ,
                    \qquad I_s(o)=Q_s(o)\setminus Q_{\lfloor s/2\rfloor}(o).
  $$
  这里 $s_j/r$ 是预先固定的整数，均至少 $10$，$T_{\rm pre}$ 是停步以前的时间。要求
  $$
       \mu_{ab}(E)\ge \zeta\, a_R^2/a_r
          \quad\Longrightarrow\quad
          \int_E J_r^R\,d\mu_{ab}\ge c(\delta,C,\zeta)\,\mu_{ab}(E).
                                                                    \tag{2}
  $$
  阈值半径可依赖整张有限环表，正下界不依赖此表。
* **迟返**。取 $a\in Q_{2r}(o)$。先到 $Q_t(o)$ 外，之后首次进入 $B$，令 $E$ 为这一步存在。只要求 $t/r\ge10$ 为任意预先固定的整数。要求
  $$
       \mu_{ab}(E)\ge \zeta\, a_R
          \quad\Longrightarrow\quad
          \int_E J_r^R\,d\mu_{ab}\ge c(\delta,C,\zeta)\,\mu_{ab}(E).
                                                                    \tag{3}
  $$
  阈值半径可依赖 $t/r$，正下界不依赖它。

两项只读指定事件上的一次平均，不要求每份余图都满足下界。足以在自由盒穷竭后使用，即可在每个几何先对上式的有限组质量同时取极限；若用此版本，则每份这样的极限都应满足两项。后文的上界一律在自由盒穷竭上极限中读。还可只在二进 $r,R$ 上检验。

## 单次与两次换端

只用 (2) 及 (1) 即有
$$
                  \mu_{ab}\{\mathrm{hit}\ B\}\lesssim a_R^2/a_r
               \qquad (a,b\text{ 均在远处}).                      \tag{4}
$$
事实上取 $\zeta=1$，若需用到 (2) 右侧，则 (1) 中 $z\in Q_{2r}(o)$，每个新桥总量至多 $C' a_R$。

再给定任意 $\xi>0$。只要有[指定环 (2)](annular.md#结论)的半径对 $(s_j,\ell_j)$，其中 $n$ 充分大、$\epsilon$ 充分小、$s_n/r$ 充分大，各半径与 $r$ 的比预先固定，就有
$$
 \boxed{\quad
 \mu_{ab}\left\{\mathrm{hit}\ B,\
          \sum_j T_{\rm pre}(I_{s_j}(o))/\Gamma_{s_j}\le1\right\}
                    \le \xi a_R^2/a_r
               \qquad (a,b\text{ 均在远处}).\quad}                 \tag{5}
$$
其中指定环以 $o$ 为心，$x$ 可取 $Q_{2r}(o)$ 中任何点，$y$ 取远端 $a$。各参数只按 $\delta,C,\xi$ 、模型、普通历史和 (2)–(3) 常数选择，不依赖 $R,r$。

先取左侧事件为 $E$，用 (1) 换到 $z\in Q_{2r}(o)$。若新后段未到 $Q_t(o)$ 外，$10r\le t<s_n/2$，则整条新桥的所列环时间均已在停步前付完。用[端点的指定环估计 (3)](annular.md#结论)于反读的 $z\to a$，此项至多 $C' a_R(e^{-c_0 n}+\epsilon)$。若新后段到了外面，反读时从 $z$ 到外面以后必再到 $B$。此时用 (3) 及第二次 (1)，把远端 $a$ 再改到 $z'\in Q_{2r}(o)$。新桥两端都在小盒内且到过 $Q_t(o)$ 外，故由[六面截断](../../non-gaussianity/mirror/window.md#穿过窗口与绕开窗口)质量至多 $C' a_t$。于是迟返事件的 $J_r^R$ 积分至多
$$
                 C' a_R\,a_t/a_r\lesssim a_R r/t .
$$
对任意 $\zeta>0$，先按 (3) 取 $t/r$ 充分大即可使迟返原质量小于 $\zeta a_R$。故第一次换端所得的积分至多
$$
           C' (a_R^2/a_r)(e^{-c_0 n}+\epsilon+\zeta).
$$
用 (2) 中 $\zeta=\xi$ 对应的常数，另取上述迟返门槛充分小，再选 $t/r,n,\epsilon,s_n/r$，即得 (5)。这个次序是要避免把第一次换端以后的时间也记作首入以前的时间。

## 两桥的相遇

固定 $d_*>0$，只在 $D_R\ge d_*$ 时读这一节。取 $f=\mathbf1_{Q_R}/(R^3\sqrt{a_R})$ 和两条独立的 $\mu_{ff}$ 桥，总质量有统一上界。由[两路相遇](../kelvin/tree.md#两路的相遇)及[内交点取法](../virial/annulus.md#同时取所有内点)，存在固定 $c_*,C_*,p_*>0$，使有一个公共点在 $Q_{C_*R}$ 且离全部四端都至少 $c_* R$ 的质量至少 $p_*$。这里只用四阶亏损、六面截断和普通桥小盒命中界。具体地，独立两路交集非空的质量由四阶亏损下界；走出大盒用六面截断。在一端附近的交点会使另一条路进入该端小盒。该路端点若距该端小于 $\delta R$，用端点边缘密度 $O(R^{-3})$，其余情形用[块最大相关的小盒界](../../non-gaussianity/transport/box.md)，先取 $\delta$ 小，再取 $c_*$ 小。

以 $O((R/r)^3)$ 座半径 $r$ 的格盒覆盖大盒，对每座格盒都将端窗限于离盒心至少 $c_* R/2$。每个相关事件都保留。由 (4)，每条这样的桥命中该盒的质量至多 $C'a_R/a_r$，因而
$$
            p_*\lesssim (R/r)^3(a_R/a_r)^2=M_R/M_r .               \tag{6}
$$
这里和后文的 $C'$ 可依赖 $d_*$。

现在取 (5) 的各个环。指定盒命中且此前总读数不大于一的单路质量至多 $\xi a_R/a_r$。其余桥在某个环给出至少 $\Gamma_{s_j}/n$ 的实际时间。由[一个远端 (2)](../../large-charge/onefar.md#结论)，两枚端点距环都在 $R$ 量级，故全程在环上的一次矩至多 $C' s_j^3 b_R$。所以其余桥的质量至多 $C'n\sum_j b_R/b_{s_j}$。只在一条路用此分类，另一条路仍用 (4)，求和得
$$
 \boxed{\quad
        p_*\le C'\frac{M_R}{M_r}
                \left(\xi+n\sum_{j=1}^n
                      \frac{a_r}{a_{s_j}}\frac{d_R}{d_{s_j}}\right).
       \quad}                                                       \tag{7}
$$
外部常数独立于环表。特别，若 $M_R/M_r$ 有固定上界，先选 $\xi$ 使第一项可吸收，就不可能在 $r$ 以上固定倍率找到所需的环表同时使 $d_R/d_r\to0$。因为各 $s_j/r$ 已固定，[普通历史下的荷比 (2)](../pole/history.md#结论)保证 $d_r/d_{s_j}$ 一致有界。这里没有把一条实际桥的命中概率直接认作平均时间除以 $\Gamma_r$。
