# 折叠后的真二荷三点有逐点浅层增益

**研究推导，待复核。** 取[单份折叠](../../sector/fold.md)的坐标格点面 $P$、开内侧、反射 $\vartheta$、折叠参数 $T$，令 $L=\sqrt T J_*\sqrt T$，$J_*$ 为关于 $P$ 对称的原自由盒。以下先留在有限图，记
$$
       H_{xt}(y)=\langle z_y^2\bar z_x\bar z_t\rangle .
$$
无上标时取原图。与[两点差分](../../sector/fold.md#有限图的折叠参数)相比，这里在镜像差以外只留下一个辅助端的镜像项。

## 在远端反号

对开内侧的 $x,y,t$ 有
$$
 \boxed{\quad
   \mathbb E[T_y\sqrt{T_x T_t}\,H^L_{xt}(y)]
         \le H_{xt}(y)-H_{\vartheta x,t}(y)+H_{x,\vartheta t}(y).
 \quad}                                                           \tag{1}
$$
允许同址外腿，仍逐一标号。

按[折叠的两套方向](../../sector/fold.md)给红源 $2y-x-t$，只在内侧给 $\alpha$ 配对。记 $D$ 为四条外腿在开侧内全部直接配对、均不达面的质量。披露全部触面段，若披露造成 $\eta$ 余荷 $2q$，则与该文 (5) 相同，
$$
 D=\int T_y\sqrt{T_x T_t}\,
                 Z_L(q+2y-x-t)Z_L(q)\,d\rho .
$$
全部未披露外端都必须在开侧内相配。反转原荷符号所得同一读数与上式平均，Ginibre 即给 (1) 左边不超过 $D$。

只把 $x$ 移到镜侧后，$\eta$ 外荷不变，$\alpha$ 外荷变成 $2y+x-t$。在 $x$ 腿通面时反向整段，质量恰是原表中 $x$ 腿通面的部分。若不通面，$x$ 只能直连唯一反号的 $t$，反向此段就给 $2y-x+t$ 的 $\alpha$ 表，仍不改 $\eta$。这是 $H_{x,\vartheta t}(y)$ 的一部分。两种反向均可沿有标签的段恢复。故
$$
                 H_{\vartheta x,t}(y)
                     \le H_{xt}(y)-D+H_{x,\vartheta t}(y).
$$
这就证得 (1)。

## 两种位置的同一界

取三维最近邻临界自由 XY，$g(l)=G(le_1)$，$b=g(R)$，$r=128R$。令 $R$ 为充分大整数。固定一枚 $0<\alpha<1/4$，使[全格同号两腿 (1)](../drift/cone.md)中的相对增益可取为距离的 $-\alpha$ 次幂。取 $0<\eta<\alpha/40$。对 $R^{1/2-\eta}\le d\le r/16$，以下两种情形均可用，所有位置均按格点读取。

* $x$ 距面在 $[r/2,2r]$ 内，$y$ 距面在 $[d/2,3d]$ 内。
* $y$ 距面在 $[r/2,2r]$ 内，$x$ 距面在 $[d/2,3d]$ 内。

给定固定 $0<\theta<\alpha/100$，取整数 $s\asymp R^\theta$，记 $Q_s=[-s,s]^3\cap\mathbb Z^3$，$X_s=\sum_{u\in Q_s}G(u)$。有 $\gamma>0$，使
$$
 \boxed{\qquad
   \limsup_{\rm box}
       \sum_{t\in y+Q_s}
       \mathbb E[T_y\sqrt{T_x T_t}\,H^L_{xt}(y)]
       \ \lesssim\ R^{-\gamma}\, b\,\frac d r\, X_s .
 \qquad}                                                          \tag{2}
$$
先固定格点几何，再令辅助反射盒穷竭。

先估 (1) 末项。在两种情形，$x$ 和 $\vartheta t$ 距 $y$ 都至少为 $d/2$，且 $|x-y|_\infty\ge r/4$。由同号增益、位置比较及红外，
$$
          H_{x,\vartheta t}(y)\lesssim b\, d^{-1-\alpha}.
$$
求和后除以 $b(d/r) X_s$，因 $X_s\ge1$，至多为
$C R s^3/d^{2+\alpha}\lesssim R^{-\alpha/4}$。

对前两项必须先求和。固定 $y$、切向位置，令 $F(l)$ 表示 $\sum_{t\in y+Q_s}H_{zt}(y)$，其中 $z$ 与 $x$ 的切向位置相同，$z$ 的法向坐标比 $y$ 大 $l$。按过 $y$ 的平面反射，$F(-l)=F(l)$。所以 (1) 前两项的和是 $F(l_1)-F(l_2)$，两个非负距离为一远一近两种面深的差与和，均至少 $r/4$，而 $l_2-l_1\le 6d$。

对所有 $l\ge r/4$，
$$
             0\le F(l)\lesssim b\,s^{-\alpha/4} X_s .
$$
确实，$|t-y|_\infty\ge s^{1/4}$ 用同号增益，其余按普通乘积界求和付 $C b s^{1/2}$，用 $X_s\gtrsim s$ 即可。最后这个弱下界见[两尺度估计](../../infrared/scale.md)。取 $e=\theta\alpha/16$。有
$$
       |F(l+1)-F(l)|\lesssim R^{-1+e}\, b\,s^{-\alpha/4} X_s .
                                                                    \tag{3}
$$
为说明差分，不要求 $F$ 递减。用坐标轴的整面与半整面反射正性，在过小团外侧的整面上作平移正压缩 $T_0$。单点和小团词的反射范数分别至多为 $1$ 和 $|Q_s|$，由普通 Cauchy 不等式即可。故对某个 $\ell_0\le 2s+2$，$F(l)$ 可写成两个这样的向量间 $T_0^{l-\ell_0}$ 的矩阵元，见[平移正压缩的构造](../../continuity/maximal.md#从大盒方差到两块)。用谱乘子将 $l\ge r/4$ 延拓到实数，有 $|F^{(m)}(l)|\lesssim_m s^3R^{-m}$。

以 $n=\lfloor R^{1-e}\rfloor$，对实延拓用 $l,l+n,\ldots,l+(m-1)n$ 上的插值多项式求 $l+1$ 的值。扣去首节点后，各整数节点系数均为 $O_m(1/n)$，余项至多 $C_m s^3(n/R)^m$。固定充分大的 $m$，用 $b\gtrsim R^{-2}$ 吸收余项，即得 (3)。对不超过 $6d$ 步求和，得 (2)。
