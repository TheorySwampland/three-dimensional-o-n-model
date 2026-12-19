# 从圆自旋到二分图完美匹配

有限图上可精确完成三步。第一步用 Bessel 零点把圆自旋的源展开写为二分图匹配的极限。第二步把荷四点缺损写成一次交替路径事件。第三步给出从两洞到真空的交替路径的一访恒等式和双访上界。后一估计用到一个删路后的二阶矩恒等式，允许任意非负二分图权。文末列出由这些结果推出单泡下界还需的命中比较。

## 匹配表示

在有限无自环图上取 $z_v=e^{i\theta_v}$，边权 $J_{uv}\ge0$。令 $\mathcal Z(a,b)$ 为在 Gibbs 指数中再加 $\sum_v(a_v z_v+b_v\bar z_v)$ 的未归一化配分函数。把下式先按非负系数的幂级数理解。

$$
\mathcal Z(a,b)=
\exp\!\left(\sum_{(u,v)}\frac{J_{uv}}2\,\partial_{a_u}\partial_{b_v}\right)
\prod_v\left(\sum_{m\ge0}\frac{(a_v b_v)^m}{(m!)^2}\right).
\tag{1}
$$

求和遍历每条无向边的两个定向。每个导数对插入 $z_u\bar z_v$。单点括号由 Haar 积分给出。根据 [DLMF 10.21.15](https://dlmf.nist.gov/10.21.E15)，若 $j_{0,k}$ 是 $J_0$ 的第 $k$ 个正零点，则

$$
\sum_{m\ge0}\frac{s^m}{(m!)^2}=\prod_{k\ge1}(1+c_k s),
\qquad c_k=\frac4{j_{0,k}^2},\qquad \sum_k c_k=1.
\tag{2}
$$

把每处乘积截到 $k\le L$，得 $\mathcal Z_L$。构造二分图 $H_L$。格点 $v$ 的第 $k$ 对顶点为 $v_k^+,v_k^-$，称为一对克隆。其默认内边权 $w_k=1/c_k$。每个 $(u,v)$ 给出所有 $u_k^+\!-\!v_l^-$，权为 $J_{uv}/2$。不被匹配的 $v_k^+$、$v_k^-$ 各赋 $a_v$、$b_v$。

则 $\mathcal Z_L$ 等于此匹配模型的配分函数乘 $\prod_{v,k\le L}c_k$。无跨点边时，一对顶点给出 $c_k(w_k+a_v b_v)$。要选跨点边就对相应未匹配端点求导。一个端点不可被选两次，指数分母消去相同方向上插入的次序数，恰好穷尽所有匹配。严格说可先给每个克隆不同的外源，再把 $\partial_{a_v}$ 理解成对应克隆偏导之和。

对任意指定有限多源偏导，在零源取值有

$$
\partial^\alpha\mathcal Z_L(0,0)\uparrow
\partial^\alpha\mathcal Z(0,0).
$$

这是对边插入数和各点单点幂级数系数的单调收敛。有限图上右端有限。除以各自真空配分函数即可取关联极限，归一化后的单调性没有用到。零源只涉及完美匹配。插入一条 $z_v$ 腿表示删去一个 $v_k^+$ 并求和，一条 $\bar z_v$ 腿类似。重复同号外腿取有标签互异克隆的和。不同副本的克隆选择相互独立。

## 二洞与四洞

以下 $H$ 是任意平衡二分图，所有边权非负，完美匹配权和 $Z>0$。为避免混淆，$a,c,p,r$ 表示左顶点，$b,d,q,s$ 表示右顶点。用 $M_{ab}$ 表示缺掉 $a,b$ 的完美匹配，$M_\varnothing$ 表示整图完美匹配。写

$$
G_{ab}=Z(H\setminus\{a,b\})/Z,\qquad
F_{ac;bd}=Z(H\setminus\{a,c,b,d\})/Z,\qquad
J(ac;bd)=\tfrac12(G_{ab}G_{cd}+G_{ad}G_{cb}-F_{ac;bd}).
$$

同一副本的同一洞若重复，约定相应带洞配分函数为零。两份匹配叠加时各条边保留红蓝颜色。其总权统一除以 $Z^2$，称为质量。各分支是交替圈和洞间的交替路。两副本同洞时把公共洞视为连接两个洞标签的零长度路。交替路两端若缺同色匹配，二者分居左右两侧，若缺不同色，二者在同侧。翻转整条路的红蓝颜色保权。相关双匹配切换可参见 [Aizenman、Laínz Valcázar 与 Warzel，§3](https://arxiv.org/pdf/1609.02824#page=7)。这里不要求平面性。

在红 $M_{ab}$、蓝 $M_{cd}$ 中，端点只能按 $(ab)(cd)$ 或 $(ac)(bd)$ 配对。后一事件的质量恰为 $J(ac;bd)$。确实，交换 $b,d$ 两个标签所在副本由翻转 $bd$ 路实现，故两种初始分配的后一质量相同。前一事件中翻转 $cd$ 路，把所有洞置于红副本。以红 $M_{ad}$、蓝 $M_{cb}$ 开始的同一操作穷尽余下的四洞红、真空蓝情形。因此

$$
0\le J(ac;bd)\le \min(G_{ab}G_{cd},G_{ad}G_{cb}).
\tag{3}
$$

克隆求和后取极限得到原 XY 中同一公式，此时 $G_{ab}=\langle z_a\bar z_b\rangle$，$F_{ac;bd}=\langle z_a z_c\bar z_b\bar z_d\rangle$，$J$ 用同一定义。对实测试 $f\ge0$，记 $z_f=\sum f_v z_v$、$X_f=\Re z_f$。圆对称性给出

$$
-\kappa_4(X_f)=\frac38(2G_{ff}^2-F_{ff;ff})
=\frac34J(ff;ff).
\tag{4}
$$

## 删路后的二阶矩

红 $M_{ab}$、蓝 $M_\varnothing$ 间唯一的开路从 $a$ 到 $b$。对所有简单 $a$ 到 $b$ 路径 $\gamma$，写 $w_\gamma$ 为边权积，$H_\gamma$ 为删去整条路径上所有顶点后的图。引入计数测度实 Hilbert 空间中的向量

$$
U(\gamma)=\sqrt{w_\gamma}\frac{Z(H_\gamma)}Z,\qquad
V_{ps}(\gamma)=\sqrt{w_\gamma}\frac{Z(H_\gamma\setminus\{p,s\})}Z,\qquad
D_{ps}=G_{ps}U-V_{ps}.
$$

若 $p$ 或 $s$ 已在 $\gamma$ 上，令 $V_{ps}(\gamma)=0$。即使 $U(\gamma)=0$ 也保留此坐标，因稀疏图上 $V_{ps}(\gamma)$ 仍可能非零。路径质量是 $U^2$。

有三个精确内积

$$
\|U\|^2=G_{ab},\qquad
\langle U,V_{ps}\rangle=G_{ab}G_{ps}-J(ap;bs),\qquad
\|V_{ps}\|^2=G_{ps}F_{ap;bs}.
\tag{5}
$$

第一式来自删路后两份完美匹配。第二式为红 $M_{ab}$、蓝 $M_{ps}$ 中直接配对 $(ab)(ps)$ 的质量。第三式取红 $M_{ap;bs}$、蓝 $M_{ps}$。两个公共洞使 $a$ 必须与 $b$ 相连，删路后余两份相同的带洞匹配选择。若同一副本有重复洞，两边均为零。

将三式展开并用 $2J(ap;bs)=G_{ab}G_{ps}+G_{as}G_{pb}-F_{ap;bs}$，得到

$$
\boxed{\langle U,D_{ps}\rangle=J(ap;bs),\qquad
\|D_{ps}\|^2=G_{ps}G_{as}G_{pb}.}
\tag{6}
$$

等式没有用到任何关联单调性。特别是 $D_{ps}$ 的坐标未必同号。

## 一访与双访

令 $e=(p,q)$，$e'=(r,s)$。在上述从 $a$ 到 $b$ 的测度 $U^2$ 下，以 $L(e)$、$L(e,e')$ 记访问指定边或同时访问两条指定边的未条件化质量。则

$$
L(e)=w_e G_{aq}G_{pb}.
\tag{7}
$$

去掉 $\gamma$ 上的 $e$，把从 $a$ 到首次遇见 $e$ 端点的前缀整体换色。得到蓝洞 $a,q$ 及红洞 $p,b$。反向因 $a$ 不能连到 $b$，它必须连到 $p$ 或 $q$。故恰有一种恢复方式。零长度前缀或后缀按公共洞处理。

若 $e,e'$ 顶点不交，有

$$
\boxed{\frac{L(e,e')}{w_e w_{e'}}
=G_{ps}G_{aq}G_{rb}+G_{rq}G_{as}G_{pb}
-2\langle D_{ps},D_{rq}\rangle
\le 2(G_{ps}G_{aq}G_{rb}+G_{rq}G_{as}G_{pb}).}
\tag{8}
$$

式中边权为零时直接用未除形式。为证等式，先数按 $e,e'$ 次序访问的质量。切去两边，将三段分别按端点所需颜色交替着色，红洞为 $p,s$，蓝洞为 $a,r,b,q$。$a$ 可接 $p$ 或 $q$，$b$ 可接 $r$ 或 $s$，中段首尾在每种选择下均相容。反之，在这种红蓝洞配置里，只要 $a$ 不与 $b$ 配对，就必属这四种选择之一。若 $a=p$ 或 $b=s$，相应段允许为零长度。若 $a=r$ 或 $b=q$，该次序不可能，对应同副本重复洞。

除去 $a$ 接到 $b$ 的质量后，所求顺序质量除以 $w_e w_{e'}$ 为

$$
G_{ps} F_{ar;bq}-\langle V_{ps},V_{rq}\rangle .
$$

后一项由删去 $ab$ 路即得。反序为 $G_{rq}F_{ap;bs}-\langle V_{ps},V_{rq}\rangle$。相加，展开 $V$ 并用 (5) 得到 (8) 的等式。不等式由 (6) 和 Cauchy–Schwarz，

$$
2|\langle D_{ps},D_{rq}\rangle|
\le 2\sqrt{G_{ps}G_{as}G_{pb}\,G_{rq}G_{aq}G_{rb}}
\le G_{ps}G_{aq}G_{rb}+G_{rq}G_{as}G_{pb}.
$$

特别是当 $G_{ps}=G_{rq}$，(8) 的等式右边正是 $\|V_{ps}-V_{rq}\|^2$。这适用于对称 XY 克隆图上两个不同格点的同号编号默认边。

## 从克隆回到原格点

以下先固定自由边界有限图，最大次数 $d_0$，每条边耦合 $\beta>0$。原图两点函数写作 $g_{ax}$。在 $H_L$ 定义

$$
g^{(L)}_{ax}=\sum_{k,l\le L}G_{a_k^+,x_l^-},\qquad
b^{(L)}_{ax}=\sum_{k\le L}G_{a_k^+,x_1^-}.
$$

前者趋于 $g_{ax}$，后者也有极限 $b_{ax}$，因各自分子、分母乘以公共因子后均为单调有界列。存在只依赖于 $\beta,d_0$ 的 $\rho>0$ 使

$$
\rho\, g_{ax}\le b_{ax}\le g_{ax}.
\tag{9}
$$

为证下界，按 (1) 展开带 $a$ 正腿、$x$ 负腿的分子。每项由有向边次数 $n_{uv}$ 给出，在 $x$ 共出现 $m$ 条正腿和 $m$ 条负腿，均含外腿，故 $m\ge1$。给定 $m$，局部所用的克隆集合 $S$ 的权与 $\prod_{k\in S}c_k$ 成正比，正、负腿分别均匀双射到 $S$。这包括 $a=x$ 情形。记 $e_m$ 为初等对称多项式，则负外腿指定第一个克隆的比例是

$$
\frac{c_1 e_{m-1}(c_{\ne1})}{m e_m(c)}
\ge\frac{c_1}m.
$$

确实，$e_m(c_{\ne1})\le(1-c_1)e_{m-1}(c_{\ne1})/m$。这个论证可直接在收敛的无限级数上作出。因而当 $g_{ax}>0$，用带源展开归一化得到概率 $\mathbb P_{ax}$，有 $b_{ax}/g_{ax}\ge c_1/\mathbb E_{ax}m$。

下面给出统一均值界。以 $r_\beta=I_1(\beta)/I_0(\beta)>0$ 记单边关联，Ginibre 不等式给出每条边 $xy$ 上 $g_{xy}\ge r_\beta$。有限图的单调性也可直接由两个独立副本 $\theta=\phi+\psi,\theta'=\phi-\psi$ 得到。变换把双 Haar 推到双 Haar，复制权逐边展开 $\exp(2J\cos\Delta\phi\cos\Delta\psi)$，两条键的协方差由于副本差分解为两个正弦的乘积而成为非负平方和。

原图 $F_{ay;xy}=g_{ax}$，故 (3) 给出 $J(ay;xy)=g_{ay}g_{xy}/2\le g_{ax}$。又 $F_{ay;xx}\le2g_{ax}g_{yx}$。由取边导数，

$$
\mathbb E_{ax}(n_{xy}+n_{yx})
=\frac{\beta}{2g_{ax}}\bigl(g_{ay}+F_{ay;xx}\bigr)
\le\beta(r_\beta^{-1}+1).
$$

由 $m\le 1+\sum_{y\sim x}(n_{xy}+n_{yx})$ 可取 $\rho=c_1/(1+d_0\beta(r_\beta^{-1}+1))$。若 $g_{ax}=0$ 两侧均为零。该论证也适用于耦合处处有统一正下界和有限上界的非均匀边。

在每点只标记第一条默认边 $e_x$，$w=1/c_1$。把 (7)、(8) 对外腿的克隆求和并令 $L\to\infty$，得到原格点的路径访问质量 $\ell_{ab}$ 满足

$$
w\rho^2 g_{ax}g_{xb}\le\ell_{ab}(x)\le w g_{ax}g_{xb},
\tag{10}
$$

$$
\ell_{ab}(x,y)\le C\,g_{xy}
(g_{ax}g_{yb}+g_{ay}g_{xb}),\qquad C=2w^2.
\tag{11}
$$

不同格点时，(11) 用到 $G_{x_1^+,y_1^-}\le g^{(L)}_{xy}$ 以及克隆图的转置对称。相同格点时由 (10) 和 $g_{xx}=1$ 即得。这里的极限无需假定无限克隆图存在 Gibbs 测度。把路径推到有限原图各点第一默认边的访问指示向量，路径总质量有界，取共同收敛子列即可。所有 (10)、(11) 对任一这样的极限成立。

还有一个不依赖度数的版本。将单访在同格点的所有默认边求和时，

$$
\sum_{k} c_k^{-1}
\left(\sum_i G_{a_i^+,x_k^-}\right)
\left(\sum_j G_{x_k^+,b_j^-}\right)
\ \ge\ g_{ax}g_{xb},
$$

此处用无限克隆极限，并把同一条路访问不同克隆计多次。事实上两括号分别除以 $c_k$ 都随 $k$ 递增，按上面的局部展开这是 $e_{m-1}(c_{\ne k})$ 的单调性。对概率权 $c_k$ 用 Chebyshev 同序不等式即可。但这个版本不直接给出两路径命中同一条边的概率。

## 已得的一泡路径交集下界

独立取两条路径，端点分别是 $a,b$ 和 $c,d$。用上述有限测度，其总质量为 $g_{ab}g_{cd}$。记 $\mathcal H(ab,cd)$ 为存在一条共同访问的第一默认边的质量。对任意 $\lambda_x\ge0$，以 $\sum_x\lambda_x 1_{\{e_x\text{ 同访}\}}$ 做二阶矩估计，得到

$$
(w\rho^2)^4
\left(\sum_x\lambda_x\,g_{ax}g_{bx}g_{cx}g_{dx}\right)^2
\le
C^2\mathcal H(ab,cd)
\sum_{x,y}\lambda_x\lambda_y\,g_{xy}^2
(g_{ax}g_{by}+g_{ay}g_{bx})
(g_{cx}g_{dy}+g_{cy}g_{dx}).
\tag{12}
$$

若四条腿都用同一非负测试 $f$ 混合，可先混合路径再用二阶矩。取 $u_x=\sum_a f_a g_{ax}$，令 $\lambda_x=h_x/u_x^2$，在 $u_x=0$ 时取零。对每个 $h_x\ge0$ 有

$$
\boxed{\left(\sum_x h_x u_x^2\right)^2
\le\frac{4 C^2}{(w\rho^2)^4}\,\mathcal H(ff,ff)
\sum_{x,y}h_xh_y g_{xy}^2.}
\tag{13}
$$

特别是若 $\sum h_x u_x^2$ 与 $G_{ff}(\sum h_xh_y g_{xy}^2)^{1/2}$ 同阶，两随机路径有统一正比例的质量相交。

**缺口**在于把 $\mathcal H$ 的上界写成 $J$。两个独立的开路各用一份带洞匹配和一份真空匹配，合计四份。式 (3) 里的 $J$ 只使用两份带洞匹配。两者的比较需要新的切换或不等式。不能把前者等同于后者。即使完成同窗 $\mathcal H(ff,ff)\le C'J(ff;ff)$，要得全部尺度的结论还需独立的平方泡图和测试函数比较估计。

对照 Ising I 的 [有限图原式](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/FourPoint/Finite.lean)，其 $\mathrm{finite\_bubble}$ 已对任意有限图、有限访问窗、非负访问权成立。乘四个 $f$，Cauchy–Schwarz 后取同一 $\lambda$，三种配对各贡献 $4\sum_{x,y}h_xh_y g_{xy}^2$，得 $(\sum h_xu_x^2)^2\le18 J_{\rm Ising}(ff,ff)\sum h_xh_y g_{xy}^2$，其中 $J_{\rm Ising}=-\kappa_4/2$。上述 (12) 已把二值电流中一访与双访估计在圆自旋上分离实现，尚未实现它的联合命中代价。
