# 从同阶环带到整个外部的平均似然

以下给出一个适用于一般平移不变场的引理。先用它处理三维 XY 的经典联合律，再给出只用相对熵的平面量子版本。记 $Q_n=[-n,n]^d\cap\mathbb Z^d$，内外区域均以最大范数定义。

## 联合律的单侧二阶量

对两个标准 Borel 空间上的随机变量 $X,Y$，以 $p,p_X,p_Y$ 表示联合律和边缘。写
$$
 L(X\mid Y)=\int
 \left\|\frac{dp_{X\mid Y=y}}{dp_X}-1\right\|_{L^2(p_X)}\,dp_Y(y).
$$
不满足绝对连续性时将相应范数视为无穷大。根号在对 $Y$ 平均**之前**取。若有任意两个概率 $q_X,q_Y$ 满足
$$
 p\le K q_X\otimes q_Y ,
$$
则
$$
 \boxed{\quad L(X\mid Y)\le \sqrt{K-1}.\quad}                           \tag{1}
$$
事实上写 $h=dp/d(q_X\otimes q_Y)$，$u=dp_X/dq_X$，$v=dp_Y/dq_Y$，则
$$
 L(X\mid Y)=\int\left(\int\frac{(h-uv)^2}{u}\,dq_X\right)^{1/2}dq_Y
 \le \left(\iint\frac{h^2}{u}\,dq_Xdq_Y-\int v^2dq_Y\right)^{1/2}.
$$
在 $u=0$ 上分式取零。用 $h^2\le Kh$ 及 $\int h\,dq_Y=u$ 即得。特别地，$q_X,q_Y$ 不必是真实边缘。

$L$ 的对偶是对所有可测的实函数 $f(x,y)$ 取
$$
 \sup\left|\int f\,d(p-p_X\otimes p_Y)\right|,
 \qquad \sup_y\|f(\cdot,y)\|_{L^2(p_X)}\le1.                            \tag{2}
$$
在有联合密度时直接逐个 $y$ 取最优测试即可。也可只取有界测试，由可数生成分割的条件密度和单调收敛得到一般式。特别地，缩小任一记录都不增加 $L$。这个量同时控制总变差和通常的互信息，
$$
 \|p-p_X\otimes p_Y\|_{\rm TV}\le L(X\mid Y)/2,
 \qquad I(X:Y)\le 2L(X\mid Y).                                         \tag{3}
$$
总变差取事件差上确界。互信息的证明是逐个 $y$ 对密度的对数用 Jensen，再用 $\log(1+t^2)\le2t$。

## 平移平均

取 $d\ge2$ 的平移不变场，以 $X_A$ 表示区域 $A$ 上的全部自旋。设对两个半径 $r$ 的方块中的任意中心化实函数 $f,g$ 有
$$
 |\mathbb E fg|\le C_0\min(1,(1+r)/|z|_\infty)\|f\|_2\|g\|_2,         \tag{4}
$$
$z$ 为中心之差。在 $z=0$ 时因子取一。则任意 $b\ge1$、$m\ge 2(1+r)$ 满足
$$
 \boxed{\quad L(X_{Q_r}\mid X_{Q_{\lceil(b+1)m\rceil}^c})
 \le C_d\sqrt{C_0(1+r)/m}\ L(X_{Q_m}\mid X_{Q_{\lceil bm\rceil}^c}).
 \quad}                                                               \tag{5}
$$
右端记录的方向与左端相同。更一般地，若 (4) 中距离比的幂为 $0<\eta<d$，则 (5) 中幂可取 $\eta/2$。

取 (2) 的小块与外部测试，令其对每个外部自变量在小块真实边缘上均值为零。将整个测试同时平移 $w\in Q_{\lfloor m/2\rfloor}$。由平移不变，每个测试的期望相同。它们均可视作 $A=X_{Q_m}$ 与 $B=X_{Q_{\lceil bm\rceil}^c}$ 的函数。固定**同一个**外部实参 $B=y$ 后，得到一组小块函数 $f_{w,y}$。各自使用平移后的外部子记录，不要求这些函数相同。它们在真实 $p_A$ 下仍中心化且二阶范数至多一。令 $k$ 为平移数，则
$$
 \left\|k^{-1}\sum_w f_{w,y}\right\|_{L^2(p_A)}^2
 \le \frac{C_0}{k^2}\sum_{w,w'}\min\{1,(1+r)/|w-w'|_\infty\}
 \le C_d C_0(1+r)/m .
$$
这对每个 $y$ 成立。把平均函数代入大块的 (2) 即得 (5)。这一证明在对外部积分前完成平移平均，因而也适用于依赖两个参数的联合检验，且没有要求为许多平移分别构造受控的参考律。

## 三维 XY

取混合的三维最近邻 XY 自由态，例如自由磁化率阈值或磁化阈值的自由态。由[任意块最大相关](../continuity/maximal.md)，(4) 成立。以 $\mathcal T_m$ 表示[标准自由侧面柱曲率](../os/vector/twist.md#把三维环带压到一个标准柱体)。有绝对常数 $C$，使得
$$
 L(X_{Q_m}\mid X_{Q_{32m}^c})\le
 \sqrt{\exp\{C(\mathcal T_m+\mathcal T_{4m+2})\}-1}.                  \tag{6}
$$
在包含 $Q_{32m+1}$ 的任意大自由盒中，取 $P=Q_{4m+1}$，$Q$ 为其在盒中的补集。在 $P$ 中指定内端 $Q_m$ 及外端 $\partial Q_{4m+1}$。在 $Q$ 中指定内端 $\partial Q_{4m+2}$ 及外端 $Q_{32m}^c$ 在盒中的部分。此处 $\partial Q_j=Q_j\setminus Q_{j-1}$。应用[自由子图乘积支配](annulus/twist.md)式 (1)。两个扭角代价由[实相位界](../walsh/finite/opposite.md)至多为相应零角曲率乘 $\pi^2/8$。第一个曲率至多 $6\mathcal T_m$。第二个把内端补满至 $Q_{4m+2}$，外端向内增至 $Q_{4(4m+2)}^c$，只会增大曲率，见[相位 Rayleigh 单调性](../lee/phase/rayleigh.md)。因 $4(4m+2)\le32m$，第二个上界是 $6\mathcal T_{4m+2}$。固定区域可先投影再取自由极限，乘积参考的外部边缘按紧性取子列，测度支配在连续测试下保持。也可同时取全部外部坐标的弱极限。由 (1) 得 (6)。

因此若 $\sup_m\mathcal T_m<\infty$，则对 $R\ge 100(1+r)$ 有
$$
 \boxed{\quad
 L(X_{Q_r}\mid X_{Q_R^c})+I(X_{Q_r}:X_{Q_R^c})
 \le C'\sqrt{(1+r)/R}.
 \quad}                                                               \tag{7}
$$
取 $m=\lfloor R/33\rfloor$ 即可。若只有 $\mathcal T_m=o(\log m)$，则 (7) 右侧多一个 $R^{o(1)}$，仍可覆盖固定正幂的尺度分离。对平面记录，或带私有独立随机数的局部观测，直接按缩小记录使用。临界 XY 的曲率条件尚未证明，等价的周期判据见[环绕与热迹](../continuity/winding.md)。

还有一个可直接用于预测的条件版本。设 $Y$ 是 $Q_R^c$ 内的记录，$C$ 为 $Q_r$ 内任一记录，$F$ 支在 $Q_r$ 且 $|F|\le1$。则
$$
 \mathbb E\left|\mathbb E[F\mid C,Y]-\mathbb E[F\mid C]\right|
 \le L(X_{Q_r}\mid Y).
$$
在 (2) 中将 $F-\mathbb E[F\mid C]$ 乘左端差的符号，按 $(C,Y)$ 取这个符号的可测版本即可。固定 $Y=y$ 时该函数在小块边缘上的二阶范数至多一且均值为零。这里条件记录与小块一起置于内盒。**没有**处理沿中间环带一直伸至 $Y$ 的共同条件。

## 有号替换

令 $A,H,B$ 是依次由一张完整格点壳 $H$ 分离的内、壳、外记录，给定 $H$ 后 $A$ 与 $B$ 独立。此节不要求内外尺度比很大。设
$$
 p_{HB}\le K q_H\otimes q_B,
 \qquad |f(a,b)|\le1,
 \qquad \sup_b\mathbb E\left|\mathbb E[f(A,b)\mid H]\right|\le\epsilon.
$$
则
$$
 |\mathbb E f(A,B)|\le\sqrt{K\epsilon}.                                \tag{8}
$$
对 $g_b(h)=\mathbb E[f(A,b)\mid H=h]$ 取同一个正则条件核。它在 $p_H$ 下二阶范数至多 $\sqrt\epsilon$。用 (1) 证明中的 $h$ 对应的联合密度，不作中心化，Cauchy 即得 (8)。若已知 $\sup_b\|g_b\|_{L^2(p_H)}\le\epsilon$，则右端可取 $\sqrt K\epsilon$。

这替代了 [Ising II 的联合替换](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Transfer/Replacement.lean)中的一类交比输入。连续自旋下也无需给任一单独的外部构形正概率。若已有尺度幂界，须计入 (8) 第一版的开方损失。

## 量子外部的相对熵版本

对平面平移不变量子态，假设自伴量的 (4) 成立，例如[平面平方根态](maximal.md)。令 $F$ 为 $Q_r$ 上的中心化自伴收缩，$H$ 是 $Q_{\lceil(b+1)m\rceil}^c$ 中任意有限支撑自伴收缩。这里 $Q$ 为二维方形。以 $I_m$ 记 $Q_m$ 与 $Q_{\lceil bm\rceil}^c$ 的量子互信息，对外部任意有限子集取上确界。对 $m\ge 2(1+r)$，
$$
 \boxed{\quad
 |\omega(FH)|\le \frac{I_m+C}{\log(m/(1+r))}.
 \quad}                                                               \tag{9}
$$
取上述 $k$ 个平移，令 $T=k^{-1}\sum_w F_w H_w$，其范数至多一，均值为 $\omega(FH)$。在真实内外边缘的乘积参考态下均值为零，二阶矩至多 $C(1+r)/m$。展开平方时每项内侧用 (4)，外侧用范数界，不需外侧各算子对易。测量 $T$ 并用普通相对熵变分式，对任意 $t>0$ 有
$$
 t|\omega(FH)|\le I_m+\log(1+C(e^t-1-t)(1+r)/m).
$$
这里用了 $|x|\le1$ 时 $e^{tx}\le1+tx+(e^t-1-t)x^2$，允许替换 $T$ 为 $-T$。选 $t=\log(m/(1+r))$ 即可。可分 Hilbert 空间上只需有限区域的有界算子谱测量，亦可先对谱作有限分割。

例如在[热迹条件](thermal.md)下，取 $b=4$ 和 $m=2^j$，由[整外部信息的尺度平均](rate.md)可知 $\sum_{j=2}^{n} I_{2^j}\le C n$。确实可把 $Q_m$ 放在边长 $4m$ 正方形中央，边缘留至少 $m/2$，该正方形包含于 $Q_{4m}$。于是对 $r=2^j$ 和 $R=5\cdot2^{j+l}$、$l\ge3$，(9) 左侧在各自允许的 $F,H$ 上取上确界后，关于 $1\le j\le n$ 的平均上极限至多 $C/l$。还有逐尺度版本，在 $R/(1+r)$ 充分大时，对 $m$ 在 $\sqrt{(1+r)R}$ 到 $R/5$ 之间的二进数中选一个 $I_m$ 最小者，得到
$$
 |\omega(FH)|\le C\left(
 \frac1{\log(R/(1+r))}+
 \frac{1+\log R}{\log^2(R/(1+r))}
 \right)
$$
其中 $H$ 可取 $Q_R^c$ 中的任意有限支撑自伴收缩。即使只有 (6) 的尺度一致界，也未在此把 (7) 的幂率延续至所有非对角量子算子。
