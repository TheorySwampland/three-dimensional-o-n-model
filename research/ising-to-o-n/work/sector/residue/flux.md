# 净流量与同分量四阶累积量的切面下界

设零场铁磁 XY 模型在有限无向图上，所有耦合非负。记 $z_x=e^{i\theta_x}$，$X_x=\Re z_x$。取非负测试 $f,g$，分别支撑在切面的两侧。切面有 $m\ge1$ 条正耦合跨边，各耦合不超过 $b_*$，不限制其他边权、顶点度数或两侧的几何。记

$$
G=\langle z_f\bar z_g\rangle,\qquad
D=-\kappa_4(X_f,X_f,X_g,X_g).
$$

则有绝对常数 $c>0$ 使

$$
\boxed{D\ge\frac{c}{(1+b_*)^2m^2}\,G^2.}
\tag{1}
$$

这比[全跨边数相配](cut.md)减少了对切面大小的代价，左边用三个荷扇区合成的实同分量亏损。文末另给出单独 $J(ff;gg)$ 的同样下界。对最近邻三维立方盒的整面切割，(1) 的系数仍随尺度趋零。

## 单边的带权估计

若 $G=0$，结论由亏损非负成立。以下以 $G>0$ 的双源展开归一。取有向整数流，一份的源分别由 $f$ 与 $g$ 加权选择，每个方向每条边的次数 $n$ 权为 $(b_e/2)^n/n!$，以 $ZG$ 归一化。约定源从 $f$ 到 $g$，跨边的正向为从 $f$ 侧到 $g$ 侧。记 $I_e$ 为该边有向净流，$j_e=\mathbb E I_e$。逐次流守恒给出

$$
\sum_{e\text{ 跨面}} j_e=1 .
\tag{2}
$$

取两份独立样本。以 $M$ 记合并后的无向重数，$M_e$ 为某条边的重数。按[双副本定向数](../../switch/identity.md)把每个边副本的方向转成两层 $\eta$ 与 $\alpha$，分别对应有向流之和与差。四条带标签外腿依次为 $a,b,c,d$，其中 $a,c$ 取 $f$，$b,d$ 取 $g$。故 $\eta$ 的正端为 $a,c$，$\alpha$ 的正端为 $a,d$。记

$$
P=ab\mid cd,\qquad Q=ad\mid cb,\qquad R=ac\mid bd .
$$

对固定 $M$，两层在各点均匀配对，各自有闭圈独立取两个方向的权。以 $W_P,W_Q,W_R$ 表示无向配对质量，闭圈权 $2$，分母为各点总半边数之半的阶乘之积。$\eta$ 可取 $P,Q$，$\alpha$ 可取 $P,R$。总权为 $(W_P+W_Q)(W_P+W_R)$。下文用方括号表示对 $M$ 的公共权 $Z^{-2}\prod_e(b_e/2)^{M_e}/M_e!$ 及外端点的 $f_a g_b f_c g_d$ 同时求和。令

$$
d_M=\tfrac12(W_PW_Q+W_PW_R+W_QW_R).
$$

这里 $d_M$ 也依赖四个外腿标签。由定向数恒等式，有 $D=[d_M]$ 且 $G^2=[W_P^2+2d_M]$。因此定义在 $M$ 上的正测度 $\nu(A)=[2d_M\mathbf1_A]/G^2$ 被独立两份源流下的总图概率 $\mathbb P$ 控制，$\nu(\Omega)=2D/G^2$。

**单边结论。** 每条边都有

$$
\boxed{ j_e^2\le\tfrac12\int M_e^2\,d\nu. }
\tag{3}
$$

证明取两份独立源流，$j_e^2=\frac14\mathbb E(\eta_e^2-\alpha_e^2)$，其中 $\eta_e,\alpha_e$ 为各层的净有向次数。固定 $M$ 与外腿并对两层配对分类。

* 配对不同时，总权为 $2d_M$，差的绝对值最多 $M_e^2$。
* 两层都为 $P$ 时，把两层整套配对交换，并将两层中 $c,d$ 之间的开放迹各自定向翻转。这样 $\eta,\alpha$ 的端点方向恢复正确，且是保权对合。若两层都没有发生同层两条开放迹共同经过边 $e$，对闭圈方向平均后，平方差在对合下相消。因为在给定层中，闭圈对开放迹的交叉项平均为零，至多一条开放迹用到 $e$ 时翻转不会改变该层开放迹净次数的平方。
* 同为 $P$ 的例外配置总权至多 $W_P(W_Q+W_R)\le2d_M$。例如 $\eta$ 的两条开放迹均经过 $e$ 就必均访问其一个预定端点 $x$。在 $x$ 暂不配对，两条迹都访问 $x$ 等价于四条外腿从 $x$ 外看都通到 $x$。若有外腿位于 $x$，用零长段接到该点。恢复配对时，交换同号的两条外腿通到 $x$ 后第一次接出的端口，把两种允许的终端配对等权交换。因此 $\eta$ 中 $P$ 且两迹均访问 $x$ 的权至多 $W_Q$。在 $\alpha$ 层相应至多 $W_R$。例外部分的平方差同样至多 $M_e^2$。

故 $j_e^2\le [M_e^2 d_M]/G^2$，即 (3)。此估计不要求切面上的平均净流逐边为正。

## 同时控制全部跨边

先证明有 $L=4(e-1)b_*+4$ 使任意跨边子集 $S$ 均有

$$
\mathbb E_{\mathbb P}\exp\left(\sum_{e\in S}M_e\right)\le e^{L|S|}.
\tag{4}
$$

一份有源展开的该指数矩等于把 $S$ 上耦合同时乘 $\exp(1)$ 后 $ZG$ 的比。对其中每条边权由 $u$ 变至 $e u$，由[有源尾界](cut.md)同样的三点比较和单边估计，第一个配分函数的对数导数至多 $1$，$\partial_u\log G\le 1+2/u$。故对数比至多 $2(e-1)b_*+2$，两份相乘即得 (4)。这里逐边改变时其他边保持非负。

将 $M_e$ 在全部 $m$ 条跨边上按降序排列为 $M_{(k)}$。由 (4) 和子集并集界，对 $s\ge0$，

$$
\mathbb P\{ M_{(k)}>L+\log(em/k)+s/k\}\le
\binom{m}{k}\exp[-k\log(em/k)-s]\le e^{-s}.
$$

令 $Q=\sum_{e\text{ 跨面}}M_e^2$。由 $\sum_{k=1}^m\log^2(em/k)\le m\int_0^1\log^2(e/x)\,dx=5m$ 与 $\sum_{k\ge1}k^{-2}<2$，除去质量至多 $m e^{-s}$ 的集合外，

$$
Q\le 3(L^2+5)m+6s^2.
$$

取 $s_0=20+5\log m$，$B=3(L^2+5)m+6s_0^2$。由尾积分，

$$
\int (Q-B)_+\,d\nu
\le \mathbb E_{\mathbb P}(Q-B)_+
\le 12m(s_0+1)e^{-s_0}\le 1/m .
$$

且 $B\le C(1+b_*)^2m$，其中 $C$ 绝对。最后 (2)、(3) 与 Cauchy–Schwarz 给出

$$
1\le m\sum_e j_e^2
\le \tfrac m2\int Q\,d\nu
\le m B D/G^2+\tfrac12 .
$$

整理即得 (1)。这一步用多边同时尾界。逐边独立选取截断高度会引入额外对数。

## 热力学极限

若某个固定有限切割在每个穷竭图中都分开 $f,g$ 的有限支撑，(1) 逐体积成立，常数统一。沿自由态的局部弱极限传递即得同一结论。该陈述允许外侧图无限、切面有限，不对无限截面的平移平均作任何假设。

## 单一荷扇区的加强

若保留两条入腿都是同一 $f$、两条出腿都是同一 $g$ 的假设，则还可得到

$$
\boxed{J(ff;gg)=G^2-\tfrac12\langle z_f^2\bar z_g^2\rangle
\ge\frac{c'}{(1+b_*)^2m^2}\,G^2.}
\tag{5}
$$

事实上 $J(ff;gg)=[(W_P+W_Q)W_R]$，故
$\nu_J(A)=[(W_P+W_Q)W_R\mathbf1_A]/G^2$ 也被 $\mathbb P$ 控制。下面证明

$$
j_e^2\le\int M_e^2\,d\nu_J.
\tag{6}
$$

当 $\alpha$ 层为 $P$ 时，$\eta$ 层可能为 $P$ 或 $Q$。交换两层，同时在两层里把含 $c$ 外腿的那条开放迹反向。如果原 $\eta$ 是 $Q$，再交换 $b,d$ 两个标签，包括它们的空间位置。原 $\alpha$ 的 $ab,cd$ 此时已经定向为 $a,c$ 皆正，正好给新的 $\eta$。原 $\eta$ 若是 $Q$，翻转 $cb$ 后两条正端是 $a,b$，此时交换标签产生新 $\alpha$ 的两个正端 $a,d$，且端点配对为 $P$。原 $\eta$ 若是 $P$ 则不必交换标签。该操作是保权对合，外腿权相同是保权的关键。对不存在同层两条开放迹共同经过 $e$ 的配置，平均闭圈方向后平方差相消。

其余项逐类估计。

* $\alpha$ 为 $R$ 的权恰为 $(W_P+W_Q)W_R$。
* $\alpha$ 为 $P$ 且自身两条迹同过 $e$，权至多 $(W_P+W_Q)W_R$，同 (3)。
* $\alpha$ 为 $P$ 而 $\eta$ 两迹同过 $e$，权至多 $2W_P W_R$。确实，在 $e$ 一个端点处暂不配对，四条外腿都通到该点时，将外端定向从 $\eta$ 换成 $\alpha$ 不改变总权。此时两种允许的 $\alpha$ 配对等权，所以 $\eta$ 两迹都访问该点的总权至多 $2W_R$。这个[拆点计数](../../switch/identity.md)允许同位的带标签外腿。

平方差的绝对值至多 $M_e^2$，合计权至多 $4(W_P+W_Q)W_R$，与前因子 $1/4$ 抵消。得到 (6)。应用同一多边尾界，将 $s_0$ 取为 $21+5\log m$ 以令尾积分至多 $1/(2m)$，即证 (5)。

## 按切面总强度改进

还能将切面大小与总耦合 $K=\sum_e b_e$ 分开。常数只依赖单边上界 $b_*$，有

$$
\boxed{J(ff;gg)\ge c(b_*)\frac{G^2}{m(1+K)}.}
\tag{7}
$$

同分量 $D$ 也有同样界，因为 $2D\ge J(ff;gg)$。当 $K$ 一致有界时，(7) 的 $1/m$ 量级对于任意内部图不能提高。例如 $m$ 条独立同权桥，$f,g$ 各自在一岸全取一。若单桥二点函数为 $u$，二阶谐波为 $v$，则 $G=mu$，独立性给 $J=m(u^2-v/2)\le m u^2$。可取 $b_e=1/m$。

### 强度变形与微分不等式

在 $0<t\le1$ 把所有跨边耦合乘 $t$，其余边不动。设

$$
A(t)=Z(t)G(t),\qquad N(t)=Z(t)^2J_t(ff;gg).
$$

两者均有非负幂级数，因而递增。记 $\nu_t$ 为 (6) 中对应的亏损测度，$\mathbb P_t$ 为双源总图概率。则

$$
\nu_t\le\mathbb P_t,\quad
\nu_t(\Omega)=N(t)/A(t)^2,\qquad
\int\sum_e M_e\,d\nu_t=tN'(t)/A(t)^2.
\tag{8}
$$

导数等式用每个总图权关于 $t$ 的幂次恰为所有跨边重数之和。下文只在 $G(1)>0$ 情形讨论，此时 $A(t)>0$。

设 $S(t)=\sum_e|j_e(t)|$。一份有源流在跨边 $e=vw$ 的两个有向次数均值分别为

$$
\frac{tb_e}{2G(t)} F_{fv;gw}(t),\qquad
\frac{tb_e}{2G(t)} F_{fw;gv}(t),
$$

顺序视方向约定而定。这两个均值中较小者至多为 $tb_e$。确实，分别去掉非负缺损后，两项的四点函数都至多为 $G G_{vw}$ 加上 $G_{fv}G_{gw}$ 或 $G_{fw}G_{gv}$ 之一。两个交叉乘积的积为 $(G_{fv}G_{gv})(G_{fw}G_{gw})\le G^2$，沿用[三点比较](cut.md)。两个均值之差为净流。因此

$$
1\le S(t),\qquad tA'(t)/A(t)\le S(t)+2tK.
\tag{9}
$$

以下证明有统一常数 $C=C(b_*)$ 使

$$
\boxed{S(t)A(t)\le C\sqrt{m\big(tN'(t)+(1+K)N(t)\big)} .}
\tag{10}
$$

其中关键是避免对所有 $m$ 条边各付一个固定截尾代价。

### 高重数的联合尾界

设 $a_e=t b_e$，$c_e=\min(1,a_e)$。对任意跨边子集 $I$，将其中每个耦合放大 $\exp(1)/c_e$ 倍。由 (4) 的逐边对数导数证明，得到

$$
\mathbb E_{\mathbb P_t}\prod_{e\in I}(\exp(1)/c_e)^{M_e}
\le \prod_{e\in I} C_0 c_e^{-4}.
$$

因放大后的耦合不超过 $e\max(1,b_*)$，常数 $C_0$ 与 $t,m,K$ 无关。于是对每个整数 $n\ge5$，

$$
\mathbb P_t(\forall e\in I:M_e\ge n)
\le \prod_{e\in I} C_0 c_e^{n-4}e^{-n}.
\tag{11}
$$

令 $Y_e=(M_e-7)_+$、$Q=\sum Y_e^2$。单边尾和给 $\mathbb E_{\mathbb P_t}Y_e^4\le C_1 c_e^4$。对 $Y_e$ 的第 $k$ 大值 $Y_{(k)}$，由 (11) 及 $\sum c_e\le K$ 得

$$
\mathbb P_t(Y_{(k)}\ge n)
\le\frac{(C_0 K e^{-n})^k}{k!}
\le\left(\frac{e C_0 K}{k}\right)^k e^{-kn},
\qquad n\ge1.
$$

写 $R=e C_0(1+K)\ge1$。对 $s\ge1$，除去至多 $e^{-s}$ 的概率，所有 $k$ 同时满足

$$
Y_{(k)}\le \max(0,\log(R/k))+(s+2\log(k+1))/k .
$$

这是因为违反第 $k$ 个上界的概率至多 $e^{-s}/(k+1)^2$。右侧的平方和至多 $C_2(1+K+s^2)$，由 $\sum_{k\le R}\log^2(R/k)\le2R$ 和 $\sum_k\log^2(k+1)/k^2<\infty$ 即得。

取 $s=s_*+8\log(1+K)$，$s_*$ 为只依赖 $b_*$ 的充分大常数。于是有事件 $B$ 满足 $\mathbb P_t(B)\le e^{-s}$，且在 $B^c$ 上 $Q\le C_3(1+K)$。对 $B$ 内的贡献分边估计，得到

$$
\sum_e\left(\int_B Y_e^2\,d\nu_t\right)^{1/2}
\le C_1^{1/4}\sum_e c_e\,e^{-s/4}\le\tfrac12.
$$

这一步保留了小耦合因子，因而不需要把尾概率选为 $m$ 的负幂。对其余部分用 $M_e\le\sqrt{7M_e}+Y_e$ 及 (6)、(8)，

$$
\begin{aligned}
S(t)
&\le \sqrt{7m\int\sum_e M_e\,d\nu_t}
+\sqrt{m\int_{B^c}Q\,d\nu_t}+\tfrac12\\
&\le \frac{\sqrt{7m tN'(t)}+\sqrt{C_3m(1+K)N(t)}}{A(t)}
+\tfrac12 .
\end{aligned}
$$

因 $S(t)\ge1$，吸收 $1/2$ 即得 (10)。

### 短区间积分

取 $\delta=1/(2+K)$。由 $N$ 递增，可在 $[1-\delta,1]$ 中取 $s$ 使 $N'(s)\le N(1)/\delta$。在此处 (9)、(10) 给出

$$
A(s)\le C_4\sqrt{m(1+K)N(1)} .
$$

再在 $s\le t\le1$ 使用 (9)、(10)，因 $t\ge1/2$，

$$
A'(t)\le 2K A(t)+C_5\sqrt{m}\big(\sqrt{N'(t)}+\sqrt{(1+K)N(t)}\big).
$$

积分因子至多为 $e^{2K\delta}\le e^2$，且 $\int_s^1\sqrt{N'}\le\sqrt{\delta N(1)}$。故 $A(1)\le C_6\sqrt{m(1+K)N(1)}$。除以配分函数即得 (7)。

## 非均匀桥权

同一论证可以保留强弱边各自的代价，得到绝对常数 $c>0$ 下的

$$
\boxed{J(ff;gg)\ge
\frac{c\,G^2}{m+\left(\sum_e\sqrt{b_e}\right)^2+K^2}.}
\tag{12}
$$

这里不需要预先指定单边上界。当大量极弱桥只承担少量总耦合时，分母可以小于 $m(1+K)$。

记 $d_e=1+b_e$、$c_e=b_e/d_e$。引入逐边权 $0<w_e\le1$，令

$$
L_w=\sum_e d_e^2/w_e,\qquad K_w=\sum_e w_e c_e.
$$

跨边耦合改为 $b_e(t)=b_e t^{w_e/d_e}$。仍用未归一化 $A,N$，在 $t>0$ 逐项可导且递增。此时

$$
tN'/A^2=\int\sum_e w_e H_e\,d\nu_t,
\quad H_e=M_e/d_e,\qquad
1\le S(t),\quad tA'/A\le S(t)+2K_w .
$$

净流 $S(t)$ 仍为不加权的绝对值之和。只需把 (10) 换成

$$
S(t)A(t)\le C\sqrt{L_w\big(t N'(t)+(1+K_w)N(t)\big)}.\tag{13}
$$

然后短区间取 $\delta=1/(2+K_w)$ 即证 $A(1)^2\le C' L_w(1+K_w) N(1)$。

为证 (13)，对任意 $I$ 将 $b_e(t)$ 乘 $e/c_e$，新值至多 $e d_e$。由逐边有源对数导数上界可取绝对常数 $C_7$，使

$$
\mathbb E_{\mathbb P_t}\prod_{e\in I}(e/c_e)^{M_e}
\le\prod_{e\in I} e^{C_7 d_e} c_e^{-4}.
$$

取绝对常数 $r_0\ge C_7+10$，令 $Y_e=(H_e-r_0)_+$。对所有 $u\ge0$ 得

$$
\mathbb P_t(\forall e\in I:Y_e>u)
\le\prod_{e\in I} c_e^4 e^{-d_e(1+u)},\qquad
\mathbb E_{\mathbb P_t}Y_e^4\le C_8 c_e^4 d_e^{-4}.
$$

对每个整数 $l\ge0$ 将 $2^{-l-1}<w_e\le2^{-l}$ 的边放进 $I_l$。记 $K_l=\sum_{e\in I_l}c_e$。在每组内做 (11) 后的降序估计，得到坏事件 $B_l$，概率不超过 $e^{-s_l}$，在其外有 $\sum_{e\in I_l}Y_e^2\le C_9(1+K_l+s_l^2)$。这一处 $Y_e$ 可以是实数，直接对 $Y_{(k)}>u$ 应用上面的联合尾界即可。取 $s_l=s_*+8\log(1+K_l)+8l$，则

$$
\sum_l\sum_{e\in I_l}d_e\left(\int_{B_l}Y_e^2\,d\nu_t\right)^{1/2}
\le C_8^{1/4}\sum_l K_l e^{-s_l/4}\le1/2.
$$

另有

$$
\sum_l\sum_{e\in I_l}w_eY_e^2\mathbf1_{B_l^c}
\le C_{10}\sum_l 2^{-l}(1+K_l+s_l^2)\le C_{11}(1+K_w).
$$

这是因为 $\sum 2^{-l}(1+l^2)<\infty$，$\log^2(1+x)\le C x$，而 $\sum 2^{-l}K_l\le2K_w$。将 $H_e\le\sqrt{r_0 H_e}+Y_e$ 代入 (6)，对好部分按 $d_e/\sqrt{w_e}$ 与 $\sqrt{w_e}$ 用 Cauchy–Schwarz，坏部分由 $1\le S(t)$ 吸收。即得 (13)。

最后令 $L_0=\sum_e d_e^2$，$P=\sum_e d_e\sqrt{c_e}$，取

$$
w_e=\min\{1,d_e/\sqrt{L_0 c_e}\}.
$$

于是 $L_w\le L_0+\sqrt{L_0}P$，$K_w\le P/\sqrt{L_0}$，故 $L_w(1+K_w)\le(\sqrt{L_0}+P)^2$。由 $\sqrt{L_0}\le\sqrt m+K$ 与 $P\le\sum_e\sqrt{b_e}+K$ 得 (12)。
