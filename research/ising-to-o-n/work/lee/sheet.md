# 平面增压与整批电荷的缝窗口

本页改进[多荷温度窗口](overlap.md)的条件结论。在三维最近邻自由态取 $b=\beta_\chi$，记 $G$ 为零场全空间点积，$M(h)$ 为齐次实场的原点磁化。取 $D_2$ 为过原点的一个坐标平面，$D_3=\mathbb Z^3$，定义
$$
 S_d(r)=\sum_{x\in D_d\cap Q_r}G(x),\qquad
 B_d(r)=\sum_{x\in D_d\cap Q_r}G(x)^2,\qquad X_r=S_3(r).
$$
**假设**下列单层正场上界，对所有充分大的 $r$ 成立，
$$
 h_r=(r^3X_r)^{-1/2},\qquad M(h_r)\le C \sqrt{X_r/r^3}.                    \tag{1}
$$
由[二阶矩体积有界](volume.md)可得这个条件，未在此假设标准柱曲率有界，也不要求 $X_s/X_r$ 的严格上界。无条件时[内区比较](../large-charge/integrate.md)已有由 $S_d$ 截断的窗口。这里在 (1) 下除去两个截断。

## 结论

在标准自由截面 $[-4R,4R]^2$ 上，取任意按时间重复的正铁磁耦合，各不超过 $b$。设 $p\ge1$，初始能量 $R E_p(0)\le D p$，且 $p\le D R$。令
$$
 \delta_d(R,p)=\frac{\sqrt p}{\sqrt{R^d B_d(R)}} .
$$
把所有边乘 $e^{-t\delta_3}$，横越一条直缝的边再乘 $e^{-u\delta_2}$。对任意固定 $A$ 有
$$
 \boxed{\qquad
 \sup_{0\le t,u\le A}\max_{1\le j\le p}
 \frac{R E_j(t,u)}{j}\le C_{A,D}.
 \qquad}                                                                \tag{2}
$$
常数可依赖 (1)。若临界标准柱曲率无界，可在其纪录尺度取 $p\asymp\mathcal T_R$，则[相遇与折返的必要界](../large-charge/proof.md#假想近线性谱所强迫的相遇上界)在 (2) 的整个窗口成立。与原窗口的比值为常数倍的
$\max\{1,\sqrt p\,S_d(R)/\sqrt{R^d B_d(R)}\}$，并非总有严格收益。

## 平面磁化

令 $M_d(v)$ 为仅在 $D_d$ 上施加齐次场 $v>0$ 后的原点磁化，$\chi_d(v)=M_d(v)/v$。取自由有限盒极限，按 Ginibre 单调性也可对所有有限的受场子集取上确界。对任意全空间齐次场 $H>0$，由增场及[横向 Ward 比较](response.md#正场与分离源)，
$$
 M_d(v)\le M(H)+v\sum_{x\in D_d}K_H(x).                                  \tag{3}
$$
先在全空间齐次场上增加有限个 $v$，对总场的横向核以原齐次核放大，之后放开有限子集。特别由 (1)，
$$
 \sum_{x\in D_d}K_{h_r}(x)\le C S_d(r).                                  \tag{4}
$$
$d=3$ 直接用 $\chi_T(h_r)\lesssim X_r$。$d=2$ 时，令 $e_1$ 为平面法向。因 $K_H$ 可和，平面和是
$$
 \int_{-\pi}^\pi \widehat K_H(te_1)\frac{dt}{2\pi}.
$$
对 $|t|\le 1/r$，以 $\chi_T(h_r)$ 放大被积量，给 $O(X_r/r)$。对更大频率，在 $1/(2s)\le |t|\le1/s$ 用
$$
 \widehat K_H(t e_1)\le C X_s,\qquad s\ge1.                              \tag{5}
$$
证明同[坐标与面对角反射比较](../infrared/scale.md#频率比较)：齐次纵场保持这些空间反射正性，故 $\widehat K_H$ 沿各坐标绝对值递减，且 $4\widehat K_H(t/3,t/3,t/3)\ge\widehat K_H(t,0,0)$。在 $|k|_\infty\le 1/(6s)$ 的频率盒内，故至少保留轴值的 $1/4$。取边长 $s$ 的立方体指示函数，按体积归一的 Fourier 模平方在该频率盒内至少为 $c s^3$。它对 $\widehat K_H$ 的积分由 $K_H\le G/2$ 和重叠计数至多为 $X_s/2$，得 (5)。更高的固定频率用单调性。于是平面和至多
$$
 C X_r/r+C\sum_{s\le 2r,\ s\ {\rm dyadic}} X_s/s
 \lesssim S_2(r).
$$
最后的二进和对格点 $x$ 的权至多为 $C/(1+|x|_\infty)$，分壳用 $G(x)\le g(|x|_\infty)$ 和平面内 $G(y)\ge g(|y|_1)$ 即得，固定倍率扩大由轴值单调处理。

取 $v_r=\sqrt{X_r/r^3}/S_d(r)$，则 (1)、(3)、(4) 给
$$
 M_d(v_r)\lesssim \sqrt{X_r/r^3},\qquad
 \chi_d(v_r)\lesssim S_d(r).                                            \tag{6}
$$
固定小半径可增大常数。这里 $d=3$ 时 $v_r=h_r$。

## 两层仅在平面相接

令 $\Pi_d(w)$ 为两份相同全空间模型只在 $D_d$ 对应点间加 $w\,s_i\cdot s_i'$ 后的增压，以受场平面的点数归一。可先在有限长方体生效，普通图取自由大盒极限，再沿平面送边长至无穷。该极限也等于所有有限平面矩形的上确界。因为各增压非负，平面上不交受场集可由 Ginibre 将增压相加作下界，再用平铺即可。

对于所有 $0\le w\le c/S_d(r)$，
$$
 \Pi_d(w)\le C\left[w X_r/r^3+w^2 B_d(r)\right].                         \tag{7}
$$
对 (6) 的 $v_r$ 应用[完整水平段证明](overlap.md#保留平方和的上界)，只需把每一层的原场放在实际受跨层耦合的有限平面矩形上。换层的两个端点都在该平面。任何削弱历史后，不换层段加一条跨层边的行和至多 $w\chi_d(v_r)$，因为在这个平面上结束的横向行和乘 $v_r$ 就是相应单层磁化的 Ward 读数。末段用于磁化时也只在平面结束。因而每个平面点的双层磁化至多 $2M_d(v_r)$。把对应点横向核的开路按平面上的起点求和，长段换根仍成立，且长段的点态界为 $C X_r/r^3$。所有段都短时只对平面上的端点卷积，行和至多 $S_d(r)$，最后两段的平方和至多 $B_d(r)$。所以积分后得到
$$
 \Pi_d(w)\lesssim
 w M_d(v_r)^2+w^2 B_d(r)+w^2\chi_d(v_r) X_r/r^3 ,
$$
再用 (6) 即证 (7)。按平面端点卷积没有要求水平段的内部只在平面行走。

**选取半径。** 固定一个小常数 $c_0>0$，取 $w=c_0\delta_d(R,p)$，则
$$
 \boxed{\qquad \Pi_d(w)\le C p/R^d .\qquad}                             \tag{8}
$$
若 $w S_d(R)\le c$，用 $r=R$。因 $X_R/R^3\lesssim S_d(R)/R^d$，第一项至多常数乘 $R^{-d}$，第二项至多 $c_0^2 p/R^d$。否则取最大二进半径 $r\le R$ 使 $w S_d(r)\le c$。$w$ 一致趋零，故对充分大 $R$ 存在此半径。粗倍增给 $w S_d(r)\asymp1$。此时
$$
 w X_r/r^3\lesssim w S_d(r)/r^d
 \lesssim w^2 B_d(r)
$$
由 $S_d(r)^2\le C r^d B_d(r)$，再用 $B_d(r)\le B_d(R)$ 即得。两处使用 $X_r\lesssim r^{3-d} S_d(r)$，这是把点压到坐标平面的比较。

## 代入贯穿密度

在[逐边变分式](density.md#贯穿轨道)里，对全体边取 $v=w/(6b)$，或只对缝边取这一值。只在缝取值时，真空增压的 Hölder 每项经平移一个副本后，耦合仅在一张平面上。其单位长度代价不超过 $C R\Pi_2(w)$，因为有限窗口的平面耦合区是长方形。于是对两种取值同时有
$$
 0\le\frac{d}{d\tau}E_p
 \le\sum_{e\in F_d}\ell_e(p)
 \le\frac{C}{\delta_d}\big(E_p+R^{d-1}\Pi_d(w)\big)
 \le\frac{C}{\delta_d}(E_p+p/R).
$$
这里 $F_d$ 为选定的整批一层边，$\tau$ 为它们共同减弱的对数幅度。各常数只取自全空间临界数据，所以沿整个插值都可用。先后对温度和缝的变化积分，得到 $R E_p(t,u)\lesssim_{A,D}p$，再用电荷凸性得 (2)。

此证将缝耦合的单层响应转成带场横向核的平面投影。尚未由此排除在 (2) 中始终保持近线性的电荷谱。
