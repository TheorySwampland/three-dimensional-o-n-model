# 通过横移一个镜像点隔离任意固定荷

取三维最近邻铁磁 XY 的零场自由态，固定 $\beta>0$。记
$$
    c(P)=\langle e^{{\rm i}P\cdot\theta}\rangle,\qquad
    K_m(x)=c(mo-mx),\qquad k_m(r)=K_m(re_1),\qquad g=k_1,
$$
其中 $o$ 表示原点，荷表中的点名表示单位正荷。$K_0=1$。轴向的 $k_m$ 非负、不增且对数凸。对任意整数 $m$ 及任意点 $x$ 还有 $K_m(x)\le k_m(|x|)$，这里 $|x|=|x|_\infty$。取最大坐标的中垂面作反射 Cauchy–Schwarz 即得，用的是[自由态的坐标反射正性](../../infrared/scale.md#自由态与两个方向的反射)。

## 结论

固定 $m\ge2$。在一列尺度 $R\to\infty$ 上假设每个固定 $0<a<b<\infty$ 均有
$$
         k_l(r)\asymp_{a,b} k_l(R)
                \quad (a R\le r\le b R,\ 1\le l<m).                 \tag{1}
$$
则任给固定正整数 $p$、$d>0$ 和 $\epsilon_j\in\{-1,1\}$，有
$$
 \boxed{\quad
 c\left(mo+\sum_{j=1}^p\epsilon_j x_j\right)
       \le C\sqrt{k_m(\lfloor c_*R\rfloor)}\,g(R)^{p/2},
 \qquad
 \begin{cases}
       |x_j|\ge dR,\\
       |x_i-x_j|\ge dR &(\epsilon_i\epsilon_j=-1).
 \end{cases}
 \quad}                                                            \tag{2}
$$
$c_*>0$ 只需依赖 $d,p$。相同符号的普通标签可重合，最远点无上限。$C$ 允许依赖模型、$m,p,d$ 和 (1) 的常数。式 (1) 不含 $k_m$ 的假设。

特别在[荷二合格尺度](../../xy-threshold/dormant/residence.md#结论)取 $m=3$，任意 $u,v,z$ 离原点至少 $dR$ 就有
$$
          c(3o-u-v-z)\le C\sqrt{k_3(\lfloor c_*R\rfloor)g(R)^3}.     \tag{3}
$$
即使 $o$ 位于三点围成的三角形内部也成立。相比[直接由一个平面隔离三荷](third-peak.md#在窄带以外隔离三荷)，这里需要低荷的 (1)，免去了平面位置的限制。

## 背景下的配对

对任意中性背景 $P$ 定义
$$
                 D^P_{xy}=c(P+x-y)/c(P).
$$
任给带标签的正负普通端 $x_i,y_i$，有
$$
    \frac{c(P+\sum_{i=1}^b (x_i-y_i))}{c(P)}
                  \le \sum_{\pi\in \mathfrak S_b}
                                   \prod_{i=1}^b D^P_{x_i y_{\pi(i)}} .  \tag{4}
$$
在[定向恒等式](../../switch/identity.md#定向数)中用两份荷表 $P+\sum_i(x_i-y_i)$ 及 $P$。差方向只有所列普通端。在差方向将半边局部配对，反向从第一个正端到某个负端的迹，和方向不动。给定对应的负端编号时这个操作可逆，放宽像集再对该编号求和，便得到
$$
    c(P+\sum_i(x_i-y_i))\,c(P)
       \le\sum_j c(P+x_1-y_j)
                      c(P+\sum_i(x_i-y_i)-x_1+y_j).
$$
配对时所有端都保留标签，反向前后局部配对的阶乘相同。归纳得 (4)。可在有限自由图证明，对固定标签再取极限。下文也将用 $b=2$ 的这一式。

## 反射后多放一个标签

先取任一坐标或面对角线反射 $\vartheta$，记 $v=\vartheta o,\ z'=\vartheta z$，其中 $z$ 与 $o$ 在同侧。令 $B_l=l(o-v)$，
$$
              L_l^\pm(z)=c(B_l\pm(z-z'))/c(B_l).
$$
对所有 $l\ge0$ 有
$$
                        L_l^+(z)\le 2^l G(z-z'),\qquad G=K_1.        \tag{5}
$$
事实上对 $l\ge1$，在背景 $B_{l-1}$ 对新增的 $o-v,z-z'$ 用 (4) 得
$$
    L_l^+(z)
       \le L_{l-1}^+(z)+
                \frac{c(lo-(l-1)v-z')^2}{c(B_l)c(B_{l-1})}.
$$
分子由同一平面隔开 $lo$ 与 $(l-1)v+z'$，至多 $c(B_l)c(B_{l-1})L_{l-1}^+(z)$，得 (5)。

接下来取坐标面 $x_1=h$，$h$ 为正整数，$v=2h e_1$。假设
$$
              a R\le h\le b R,\qquad z_1\le h/2,\qquad |z|\ge10h,    \tag{6}
$$
其中 $0<a<b$ 固定。下证
$$
                       L_l^-(z)\le C g(R)\qquad(0\le l\le m).         \tag{7}
$$
记
$$
       Q_l(z)=\frac{c(lo-(l-1)v-z)}
                        {\sqrt{k_l(2h)k_{l-1}(2h)}}.
$$
由反射 Cauchy–Schwarz 及 (4) 应用于 $o-v,z'-z$，
$$
                  Q_l(z)^2\le L_l^-(z)
                               \le Q_l(z)^2+ L_{l-1}^-(z).          \tag{8}
$$
第一个不等式是把 $lo-z$ 和 $(l-1)v$ 隔开。$l=0$ 的 (7) 由反射距离成立。$l=1$ 时 $Q_1^2=G(z)^2/g(2h)\lesssim g(R)$，故 (7) 也成立。设 $2\le l\le m$，且 (7) 已在 $l-1$ 成立。

## 横移和解析性

若沿一列 (6) 的构形有 $L_l^-(z)/g(R)\to\infty$，则 (8) 给
$$
                        Q_l(z)/\sqrt{L_l^-(z)}\longrightarrow 1 .    \tag{9}
$$
在原反射的 Hilbert 空间中取两个单位向量，分别由同侧的荷表 $lo-z$ 与 $(l-1)o$ 产生，其内积就是 (9) 左侧。写
$$
       f_h(k/h)=\frac{c(lo-(l-1)(v+k e_j)-z)}
                 {\sqrt{k_l(2h)L_l^-(z)\,k_{l-1}(2h)}} ,
                         \qquad j\in\{2,3\},\quad k\in\mathbb Z .
$$
这是将第二个向量沿第 $j$ 轴平移 $k$ 格再作内积。它在固定宽度的水平复带内有一致有界的解析延拓。为说明这一点，记时间正转移 $A=e^{-H}$，横向平移 $e^{\mathrm iP_j}$。把第二个向量由表面向内的 $h$ 步写成 $A^h$，将其中 $\lfloor h/2\rfloor$ 步与 $e^{\mathrm i h\zeta P_j}$ 合并。由[联合谱锥 (1)](../../ward/flux/cone.md#联合谱的下界)，当 $|\Im\zeta|\le c$ 且 $c>0$ 足够小时这个算子为收缩。余下向量的范数相对原范数至多
$$
            \sqrt{k_{l-1}(2\lceil h/2\rceil)/k_{l-1}(2h)}\lesssim1
$$
由 (1) 成立。在零转移谱上取正步数乘子为零。第一向量保持单位范数，故得到所述解析延拓。也可直接由 (9) 知两个单位向量之差的范数趋零，仅对第二向量的自配对作上述延拓。

现在找一个方向，使 $k/h$ 在 $[20,21]$ 或 $[-21,-20]$ 上时，$o$ 可被另一平面单独隔开。若某个横坐标 $|z_j|\ge10 h$，取法向 $e=-\operatorname{sgn}(z_j)e_j$。否则由 (6) 有 $z_1\le-10h$，取 $j=2$ 和 $e=e_1\pm e_2$，使 $e\cdot z\le -10h$。两种情形都选择 $k$ 的号使 $e\cdot k e_j=-|k|$。于是 $u=v+k e_j$ 满足 $e\cdot u\le-18h$。过 $e\cdot x=-2h$ 作反射 $\theta$，则
$$
     c(lo-(l-1)u-z)^2
         \le K_l(o-\theta o)\ c((l-1)(u-\theta u)+z-\theta z)
         \le 2^{l-1} k_l(2h)\, k_{l-1}(2h)\,g(2h).
$$
后一步用 (5) 把 $u$ 当作该不等式的根，及三个反射距离的最大坐标均不小于 $2h$。从而这段实区间中所有格点上的 $f_h$ 一致趋零。沿子列固定方向与符号，在复带内取局部一致的解析极限。因格点变稠，极限在整段上为零，故在零点也为零，与 (9) 矛盾。这就证得 (7)。

在 $l=3$ 且低荷的轴向和非轴向固定倍率比较都已知时，还可以不用复带。两个单位向量之差趋零，故 $f_h(k/h)$ 与第二个向量的横向自配对 $K_2(v+k e_j)/k_2(2h)$ 相差 $o(1)$，后者在所选区间上有一致正下界。

## 任意固定个普通标签

仍用坐标面 $x_1=h$。取任意个满足 (6) 的 $z_i$，并指定符号 $\epsilon_i$，异号点间距至少 $dR$。则
$$
          c\left(B_m+\sum_{i=1}^b\epsilon_i(z_i-z_i')\right)
                   \le C_b\, k_m(2h)g(R)^b .                        \tag{10}
$$
在 (4) 的背景 $B_m$ 下，先考虑配到异侧的两标签。对应核由反射 Cauchy–Schwarz 以上界
$\sqrt{L_m^+(z_i)L_m^+(z_j)}$ 或 $\sqrt{L_m^-(z_i)L_m^-(z_j)}$ 控制，均至多 $C g(R)$。若配到同侧，则两标签异号，由反射及全体共轭可设它们在左。再用一次 (4)，
$$
 D^{B_l}_{z_i z_j}\le D^{B_{l-1}}_{z_i z_j}+
 \frac{c(lo-(l-1)v-z_j)\ c(lo-(l-1)v-z_i')}
           {k_l(2h)k_{l-1}(2h)} .
$$
分子的第一项除以分母的平方根就是 $Q_l(z_j)$，第二项用 (5) 以前的反射上界，同样归一后至多 $\sqrt{L_{l-1}^+(z_i)}$。由 (5) 和 (7)，相加项至多 $C g(R)$。从 $l=0$ 时两标签相距至少 $dR$ 开始，逐次应用即可。代入 (4) 得 (10)。

最后选坐标轴及方向，使 (2) 里有一个 $x_j$ 的第一坐标至少为 $dR$。取一个整格高度 $h\asymp_{d,p} R$，使 $10h\le dR$ 且无任何标签在高度 $(h/2,2h)$ 中。比如在 $dR/20$ 以下取 $p+1$ 个按八倍数分隔的候选高度，各自向下取整，充分大时对应开区间不交。过 $h$ 切开。在 $o$ 一侧用 (10) 估计反射范数的平方。另一侧只含普通标签，反射后的异号距离全部有固定倍 $R$ 的下界，故按 (4) 取背景零，反射范数平方至多为 $C g(R)$ 的相应幂。两边再作 Cauchy–Schwarz 即得 (2)。这一步只使用 $k_m$ 轴向不增来统一不同的候选高度。
