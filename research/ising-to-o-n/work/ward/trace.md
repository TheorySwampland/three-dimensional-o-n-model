# 临界 XY 的单缝角流方差必有对数增长

取三维最近邻零场临界 XY 自由态。记 $I$ 为无源整数流，$K$ 为其协方差，$j$ 为真实角流。这里切向坐标 $z\in\mathbb Z^2$，法向为时间。令
$$
 Q_R(\xi)=\sum_z\xi(z/R) I_0(0,z),\quad
 B_R(\xi)=\sum_z\xi(z/R) j_0(0,z),\quad
 F(q)=\sum_z K_{00}(0,z)e^{i q\cdot z}.
$$
对每个不恒零的实 $\xi\in C_c^\infty(\mathbb R^2)$，有
$$
 \boxed{\begin{aligned}
 F(q)&\ge c |q|^2\log(1/|q|) &&(0<|q|\ll1),\\
 \operatorname{Var}Q_R(\xi)&\ge c_\xi\log R &&(R\gg1),\\
 \|E[B_R(\xi)\mid\Pi_h]\|_2^2&\ge c_\xi\log R-C_\xi h &&(h\ge1).
 \end{aligned}}\tag{1}
$$
$\Pi_h$ 为时间 $h$ 的整层记录。若另有法向 $N(t)=K_{00}(t e_0)\le Ct^{-4}$，前两式还有同阶上界，第三式在固定 $h$ 也有同阶上界。下界没有该假设。这是方差的结果，尚未给出按 $\sqrt{\log R}$ 归一的分布极限。

## 同缝的正性

写 $U(z)=E[j_0(0,0) j_0(0,z)]$。在一张穿键面上，[折叠正性](../ising-iii/current.md#有限盒中的正性与总和)给 $U(z)\ge0$，取该文式 (1) 中 $F$ 为另一条穿面键即可。由[三次上界](step.md#从平面绝对和到各向点态上界)，$U(z)\le C(1+|z|)^{-3}$。又 $K_{00}(0,z)=-U(z)$ 对 $z\ne0$ 成立。在无散度式中对横坐标求和，差分望远镜得 $\sum_z K_{00}(t,z)$ 与 $t$ 无关，而相距 $t$ 的绝对和是 $O(t^{-1})$，故该和为零。由此
$$
 F(q)=\sum_z(1-\cos(q\cdot z))U(z),\qquad
 \operatorname{Var}Q_R(\xi)=\tfrac12\sum_{z,w}
 (\xi((w+z)/R)-\xi(w/R))^2 U(z).
 \tag{2}
$$

## 横轴的正下密度

下文用 $U(t)$ 简记 $U(t e_1)$。有 $c,\delta>0$，使所有充分大整数 $M$ 都满足
$$
 \#\{1\le j\le M:2^{4j}U(2^j)\ge c\}\ge\delta M .
 \tag{3}
$$
由[法向正下密度](density.md)式 (1)，只需将两个方向对换。具体地，对于充分大的 $t$，
$$
 N(t)\le\sqrt{N(\lfloor t/4\rfloor)U(\lfloor t/4\rfloor)} .
 \tag{4}
$$
取将两个法向相距 $t$ 的时间键分开的面对角面 $x_0+x_1=\lfloor(t+1)/2\rfloor$，各键与其镜像垂直，时间间距至少 $t/2-O(1)$。先在该面对角面、再对每个镜像配对在时间中面作 Cauchy–Schwarz，后者的两反射平方分别为法向与横向的轴读数，距离至少 $\lfloor t/4\rfloor$，单调性即给 (4)。

令 $a_j=2^{4j}N(2^j)$，$u_j=2^{4j}U(2^j)$。在 $a_j\ge c_0$ 的正下密度步中保留 $N(2^{j-2})/N(2^j)\le L$ 者，取固定 $L$ 充分大，仍有正下密度。事实上对 $M$ 以前的最后一个好步 $J$，
$$
 \sum_{2\le j\le J}\log\frac{N(2^{j-2})}{N(2^j)}
 \le 2\log\frac{N(1)}{N(2^J)}\le C(1+M),
$$
且各项非负。由 (4) 得 $u_{j-2}\ge c_0/(2^8 L)$，遂得 (3)。再将同一筛法用于 $U$，可在 (3) 中同时要求 $U(2^{j-1})\le L' U(2^j)$，缩小 $\delta$ 即可。

## 每个好壳的贡献

置 $t=2^j$，$j$ 为上节筛后的步。对两个切向轴 $e_i$，存在固定 $d\in(0,1/8)$ 与 $c'>0$，使
$$
 U(t e_i+y)\ge c't^{-4}\quad (|y|\le dt).
 \tag{5}
$$
确实沿 $e_i$ 读正转移，轴间距 $t$，保留两端共 $t/2$ 的空带，反射范数乘积为 $U(t/2)$。剩余的转移允许沿轴或垂直于轴的单位位移付出至多 $C/t$ 的算子代价，见[联合谱锥](flux/cone.md#联合谱的下界)。所以总误差至多 $Cd U(t/2)\le Cd L' U(t)$。取 $d$ 充分小即得。

给定 $q$，选 $|q_i|\ge |q|/\sqrt2$。在 (5) 的格点集合中，若 $t|q|\le1/4$ 则 $1-\cos(q\cdot z)\ge c t^2 |q|^2$。集合有至少 $ct^2$ 个点，且不同二进 $t$ 的集合互离。故由 (2) 和 (3) 得 $F(q)\ge c |q|^2\log(1/|q|)$。

同样，存在 $b_\xi>0$ 使当 $1\le |z|\le b_\xi R$ 时，
$$
 \sum_w(\xi((w+z)/R)-\xi(w/R))^2\ge c_\xi |z|^2.
$$
这是对差商作 Taylor 展开后用 Riemann 和。矩阵 $\int\nabla\xi\otimes\nabla\xi$ 正定，因为非零紧支函数不可能在某个方向恒定。于是每个 $2t\le b_\xi R$ 的好壳在方差中贡献至少一个正常数。故有第二条对数下界。

若 $N(t)\le Ct^{-4}$，由[横向的两次反射](step.md#从平面绝对和到各向点态上界)得 $U(t)\le C't^{-4}$，再对最大切向坐标反射得 $U(z)\le C''(1+|z|)^{-4}$。在 (2) 分别用 $C\min(1,|q|^2 |z|^2)$ 及 $C_\xi\min(R^2,|z|^2)$ 控制角因子及差分平方和，求和即给对应上界。

## 预测与相邻接缝

以 $Q_{R,n}$ 表示平移到时间 $n$ 的整数缝流。由[整层反射](current-bound.md#缝流的有隙范数)，
$$
 \|E[B_R(\xi)\mid\Pi_h]\|_2^2=E[Q_{R,0}Q_{R,2h-1}].
$$
而 $Q_{R,0}-Q_{R,n}$ 由整流守恒恰为 $n$ 层切向流与 $\xi$ 的单位格差分配对，系数的平方和至多 $C_\xi n$。协方差算子 $0\le K\le\beta I$，故
$$
 0\le \operatorname{Var}Q_R(\xi)-E[Q_{R,0}Q_{R,n}]
 =\tfrac12 E[(Q_{R,0}-Q_{R,n})^2]\le C_\xi n.
$$
这给出最后一式及相应上界。

## 幂次增长的预测距离

事实上存在 $\epsilon>0$，使所有 $1\le h\le R^\epsilon$ 同时满足
$$
 \boxed{\qquad \|E[B_R(\xi)\mid\Pi_h]\|_2^2\ge c_\xi\log R.\qquad}
 \tag{6}
$$
证明一个逐动量版本。记 $D_n(q)=\sum_z K_{00}(n,z)e^{i q\cdot z}$，故 $D_0=F$。对 $n\ge1$，反射正性给 $D_n(q)\ge0$，由切向绝对可和性对每个 $q$ 都成立。存在 $\epsilon_0>0$，使
$$
 D_n(q)\ge c |q|^2\log(1/|q|)
 \qquad(0<|q|\ll1,\quad 1\le n\le |q|^{-\epsilon_0}).
 \tag{7}
$$

设 $H_n(q)$ 为切向两分量流 $\sum_{k=1}^n I_i(k,z)$，$i=1,2$ 的协方差矩阵的切向 Fourier 变换。由相邻接缝差的守恒式，对 $d_i(q)=1-e^{i q_i}$，取一致的 Fourier 符号，有
$$
 2(F(q)-D_n(q))=d(q)^* H_n(q)d(q).
$$
在零频由切向立方对称 $H_n(0)=2a_n I_2$，且 $0\le a_n\le Cn$，后者由协方差算子界。三次上界给
$$
 \|H_n(q)-H_n(0)\|
 \le C n^2\sum_{z\in\mathbb Z^2}(1+|z|)^{-3}\min(2,|q||z|)
 \le C' n^2 |q|\log(2/|q|).
$$
所以
$$
 \frac{F(q)-D_n(q)}{|q|^2}
 =a_n+O\big(n^2 |q|\log(2/|q|)\big).
 \tag{8}
$$

取 $0<\gamma<\delta/4$，$\delta$ 为筛选后 (3) 的密度。令 $m=\lfloor |q|^{-1+\gamma}\rfloor$，$q'=m q$。由 (2) 逐项使用 $1-\cos(mu)\le m^2(1-\cos u)$，得
$$
 \frac{F(q)}{|q|^2}-\frac{F(q')}{|q'|^2}
 \ge c\log(1/|q|).
 \tag{9}
$$
确实，每项皆非负，在 $L/|q'|\le t\le1/(4|q|)$ 的好步中取 (5) 的点，选 $|q_i|\ge |q|/\sqrt2$。括号中的第一个三角因子除以 $|q|^2$ 至少为 $ct^2$，第二个至多 $2/|q'|^2$，取固定 $L$ 充分大即可。每个好壳贡献至少正常数。从前 $\lfloor\log_2(1/(4|q|))\rfloor$ 步去掉的初始步数至多 $\gamma\log_2(1/|q|)+O(1)$，故尚有正比例的好步。

将 (8) 分别用于 $q,q'$，同一个 $a_n$ 消去。当 $\epsilon_0<\gamma/2$ 时，余项均一致趋零。由 (9) 及 $D_n(q')\ge0$ 即得 (7)。最后将 $D_{2h-1}$ 对离散窗 Fourier 模平方积分。取一个固定的非零频率紧环带，使 $\widehat\xi$ 在其上有正的平方积分。在其 $1/R$ 倍区域上，离散窗 Fourier 变换除以 $R^2$ 一致趋于相应连续变换。故取 $0<\epsilon<\epsilon_0$ 即得 (6)。这里没有声称任意小于一的幂次都可取。

## 四次双边界下的完整距离范围

若另有 $N(t)\asymp t^{-4}$，则存在小常数 $c_0,c_\xi>0$，使
$$
 D_n(q)\asymp |q|^2\log\frac1{n|q|}\quad(1\le n,\ 0<n|q|\le c_0),
 \qquad \|E[B_R(\xi)\mid\Pi_h]\|_2^2\asymp_\xi \log(R/h)
 \quad(1\le h\le c_\xi R).
 \tag{10}
$$
此处第一式只取 $|q|$ 足够小。由 (4) 和横向上界有 $U(t)\asymp t^{-4}$，故每个充分大的二进壳都是 (5) 的好壳。任意远距两键用反射有 $O(|x|^{-4})$ 上界。

在 (8) 用 $-i q$ 代替 $d(q)$，除以 $|q|^2$ 后误差至多 $C n|q|$，因为 $\|H_n(q)\|\le Cn$。此后只用矩阵实部，故 Fourier 差有 $C\min(1,|q|^2|z|^2)$ 因子。在 $|z|\le n$ 处对 $|s|\le n$ 的时间差及两个切向坐标合并分壳，贡献至多
$$
 C n |q|^2\sum_{|(s,z)|_\infty\le n}
 \frac{|z|^2}{(1+|(s,z)|)^4}\le C n^2 |q|^2 .
$$
在 $|z|> n$ 处先对时间两点付 $n^2$，再按切向距离分壳，得到至多 $C n^2 |q|^2(1+\log(1/(n|q|)))$。故 $n|q|\le1$ 时 (8) 的余项一致有界。取 $m=\lfloor1/(2n|q|)\rfloor$，$q'=m q$，用 (9) 的方法在 $L/|q'|\le t\le1/(4|q|)$ 的全部二进壳求和，给出 $c\log(1/(n|q|))-C$。将 $c_0$ 取小后得第一式下界。

反向由 $\sum_z K_{00}(n,z)=0$ 和空间四次上界，
$$
 D_n(q)\le C\sum_z\frac{\min(1,|q|^2|z|^2)}{(n+|z|)^4}
 \le C |q|^2(1+\log(1/(n|q|)))
$$
在同一区间成立。第二式下界沿用 (7) 后的固定紧环带，取 $c_\xi$ 足够小。上界由[按间隙分壳](density.md#按间隙保留各尺度的振幅)式 (6) 的求和，直接将各壳振幅取为同一个常数，即得 $C_\xi(1+\log(R/h))$。

## 一个整层试验

只在时间零到时间一的穿层键上加扭角 $s\xi(z/R)$，并按新的配分函数归一化。令 $p_{R,h}(s)$ 为时间 $h$ 整层的观测律对原观测律的密度。固定 $R$ 时，改变的键为有限集，密度比及其任意固定阶的导数在 $s$ 的紧区间上一致有界，故
$$
 \left.\partial_s\log p_{R,h}(s)\right|_{s=0}
 =-E[B_R(\xi)\mid\Pi_h].
$$
这里无扰动角流均值为零，正负号按终点角减始点角再加扭角的约定。于是单个整层对扭角参数的 Fisher 信息在 (6) 的范围内至少为 $c_\xi\log R$。若 $Y_R$ 是任意实平方可积、与 $B_R(\xi)$ 对该整层的全部有界读数有相同协方差的替代量，投影压缩也给 $\operatorname{Var}(Y_R)\ge c_\xi\log R$。这是零角的一阶结论，未据此断言固定非零角的两观测律渐近奇异。
