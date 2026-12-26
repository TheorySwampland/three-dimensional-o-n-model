# 在有限磁窗内加场与撤场

研究推导，待复核。有限铁磁单位球面图，固定 $N\ge3$。取三根正交轴 $X,Y,Z$，写 $\zeta=Y+\mathrm i Z$。令 $b,f,g$ 为非负实窗，给定 $b$ 后在零场参考态上按 $e^{t X_b}$ 加权，$t\in\mathbb R$。记
$$
       K_k(t)=\langle\zeta_f^k\bar\zeta_g^k\rangle_t,
   \quad T_t(f,g)=\langle Y_fY_g\rangle_t,\quad
       A_f=T_0(f,b),\quad A_g=T_0(g,b),\qquad D=T_0(b,b).
$$
下式的常数与图、窗无关。对三维零场周期极限及有限支撑的窗，全部式子仍然成立。

## 正交场的两侧界

任取整数 $k\ge1$、$p>1$，
$$
 \boxed{\begin{aligned}
     K_k(t)&\ge e^{-t^2 D/2}\,K_k(0),\\
     K_k(t)&\le e^{p t^2D/2}
             K_k(0)^{1-1/p}
             \left[ 2^k k!\,
                       \big(\sqrt{T_0(f,g)}+p|t|\sqrt{A_f A_g/2}\big)^{2k}
                    \right]^{1/p} .
    \end{aligned}}                                                  \tag{1}
$$
例如 $t^2D=O(1)$ 且 $t^2 A_f A_g=O(T_0(f,g))$ 时，一旦有场的 $k$ 荷达到 $T_0(f,g)^k$ 的固定比例，则撤场后仍达到固定比例。这里不要求正交补的半径律有格条件。

给定平面外所有坐标，插入物的条件均值 $W$ 是条件圆周图的零场荷矩，与 $t$ 无关且非负。最后一个性质按角 Fourier 展开立即得到，也允许 $f,g$ 重叠。因此
$$
    K_k(t)e^{P(t)}=\langle W e^{t X_b}\rangle_0,\qquad
                            P(t)=\log\langle e^{tX_b}\rangle_0 .
$$
右边是偶函数，由非负测度给出，故在零处最小，且在 $0,pt$ 间可用 Hölder。实窗 Lee–Yang 乘积给 $0\le P(t)\le t^2D/2$。可得下界和
$$
 K_k(t)\le K_k(0)^{1-1/p} K_k(pt)^{1/p}
                                       e^{P(pt)/p-P(t)} .
$$
按[两窗乘积](speed.md#结论)，$K_k(v)\le k!(2T_v(f,g))^k$。同页 (2) 及整体转动给
$$
 \left|\frac{d}{dv}\sqrt{2T_v(f,g)}\right|
   \le \sqrt{T_v(f,b)T_v(g,b)}\le\sqrt{A_f A_g}.
$$
第一步对速度和用 Cauchy。第二步对 $v>0$ 用
$T_v(f,b)=\langle X_f\rangle_v/v$ 随 $v$ 不增。这由沿实场表的锥对数导数得到，具体地 $\langle X_f\rangle_v$ 是右半面实部非负的奇函数。先用[锥稳定多项式](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)，它的有理逼近去掉成对虚轴极点后只余非负倍的一次项，故除以 $v$ 后是 $v^2$ 的 Stieltjes 函数加非负常数。原点不为极点，取极限即得。代入给出 (1)。

## 方差归一时的四次亏损

若 $D=1$，记 $d=1-\langle X_b^4\rangle_0/3$。有
$$
  \tfrac23\le P'(1)\le1,\qquad
    \tfrac49 d\le P'(1)-P''(1)\le d .                               \tag{2}
$$
事实上写 $e^{P(t)}=\prod_j(1+p_j t^2/2)$，有 $\sum p_j=1$、$d=\sum p_j^2$。代入得到
$$
       P'(1)=\sum_j \frac{p_j}{1+p_j/2},\qquad
       P'(1)-P''(1)=\sum_j\frac{p_j^2}{(1+p_j/2)^2}.
$$
若在有限体积上方差只趋于一，可按各自的方差重新归一再通过极限。
