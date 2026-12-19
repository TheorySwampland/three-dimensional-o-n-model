# 在部分配对里保持实场，并用磁化曲线限制整条低能带

取三维最近邻零场 XY，$\beta=\beta_\chi$，侧壁自由的题设截面 $B_R=[-4R,4R]^2$。记全格自由极限在齐次正场 $a$ 中的
$$
 M(a)=\langle\cos\theta_0\rangle_a,\qquad
 K_a(x)=\langle\sin\theta_0\sin\theta_x\rangle_a,
 \qquad \chi(a)=\sum_xK_a(x)=M(a)/a .
$$
对 $L$ 为任意正偶数，$f$ 为非零复截面权，记
$$
 n_f=\|f\|_1^2/\|f\|_2^2,\qquad
 a_f M(a_f)=1/(L n_f),\qquad Z_f=\sum_{x\in B_R} f_x e^{\mathrm i\omega_x}.
$$
场值用全格确定。正场连续、正磁化及单调性保证解唯一。$P$ 是题设原传递除以零荷首值，$\Pi(E)$ 为 $-\log P$ 在 $[0,E]$ 的全部谱投影。

## 磁化给出的算子界

对每个 $a>0$，
$$
 \boxed{\begin{aligned}
 e^{-L(E+F)}\|\Pi(E) Z_f\Pi(F)\|^2
 &\le\|P^{L/2}Z_f P^{L/2}\|^2\\
 &\le M(a)^2\|f\|_1^2+
 4\!\sum_{j\ge1\ {\rm 奇}}\sum_{x,y}|f_x f_y|K_a(jL,x-y)\\
 &\le M(a)^2\|f\|_1^2+\frac{2\chi(a)}L\|f\|_2^2 .
 \end{aligned}}                                                       \tag{1}
$$
特别地，取 $a=a_f$ 得右侧 $3 M(a_f)^2\|f\|_1^2$。若 $a M(a)=1/(L|B_R|)$，则对 $\phi,\psi$ 分别在上述两带内的任意单位向量，
$$
 \boxed{\quad
 \sum_{x\in B_R}|\langle\phi,e^{\mathrm i\omega_x}\psi\rangle|^2
 \le 3 e^{L(E+F)}|B_R|M(a)^2 .\quad}                                  \tag{2}
$$
使用的输入与[零场真空求和](band.md)和[固定面截断](mask.md)不同。可以在点态最小时选择任一上界，(1) 的中间一行还保留了正场的实际长距衰减。

在刚度纪录 $T=\mathcal T_R=\max_{r\le R}\mathcal T_r\ge1$ 上，取 $H M(H)=T/R^3$，$L$ 为不小于 $R/T$ 的最小正偶数。按[倾斜整带](drift.md)的层位置，取 $|v|,|w|\le b/R$，$0\le h,k\le H$，$0\le E,F\le C_0 T/R$。允许前后带的偏移和实场不同。则
$$
 \boxed{\begin{aligned}
 \|\Pi_{v,h}(E) Z_f \Pi_{w,k}(F)\|^2
 &\le C\,M(a_f)^2\|f\|_1^2,\\
 \sum_{x\in B_R}|\langle\phi,e^{\mathrm i\omega_x}\psi\rangle|^2
 &\le C R^2M(H)^2 .
 \end{aligned}}                                                       \tag{3}
$$
第二行取相应两带内任意单位向量。常数只依赖 $b,C_0$ 和临界模型。由[倾斜整带 (1)](drift.md)直接取平方和给的是 $CT X_R/R$，其中 $X_R$ 是零场全格半径 $R$ 立方体的二点和。实际磁化满足 $M(H)^2=o(TX_R/R^3)$ 时 (3) 严格改进该估计。这里没有假设这个小量关系，也未由 (3) 排除无界纪录。

## 实场下的单腿抽取

任意有限图，铁磁普通边，余弦场 $a_i\ge0$。记 $z_i=e^{\mathrm i\theta_i}$，$m_i=\langle z_i\rangle$，$K(i,j)=\langle\sin\theta_i\sin\theta_j\rangle$。给一列带正负号且可重复的点 $J$，记 $Z_J$ 为对应 $z$ 或 $\bar z$ 的乘积的归一化期望。任取正标号 $u$，有
$$
 \boxed{\quad
 Z_J\le m_{x_u} Z_{J\setminus u}
   +2\sum_{v\in J_-} K(x_u,x_v) Z_{J\setminus\{u,v\}} .
 \quad}                                                               \tag{4}
$$
负标号的版本由共轭得到。相较于[部分配对 (2)](mask.md)，每对的零场点积 $G_0(i,j)$ 换成了 $2K(i,j)\le G_0(i,j)$。若某些层完全锁定，这个核可以比原来的小得多。

将自旋看作实二维列向量。标记腿端向量为 $c_\pm=(1,\pm\mathrm i)$，场腿为 $e_1=(1,0)$，收缩用双线性点积。普通边和场按次数展开，各点度数 $2d$ 的指定配对系数 $1/(2^d d!)$，奇度为零。闭圈颜色和给二，开链给两端向量的点积。于是 $c_+\cdot c_+=0$，$c_+\cdot c_-=2$，$c_+\cdot e_1=1$。从 $u$ 追踪的一条链只能止于场腿或异号标记。

为核对余图因子，若这条链在点 $i$ 用了 $j_i$ 对端口，余图在该点有 $d_i$ 对，则
$$
 \frac1{2^{d_i+j_i}(d_i+j_i)!}
 =\frac{2^{-j_i}}{2^{d_i}d_i!}\int_0^1 t^{d_i}\,d\lambda_{j_i}(t),\qquad
 d\lambda_j(t)=\frac{(1-t)^{j-1}}{(j-1)!}\,dt\ (j\ge1),\quad\lambda_0=\delta_1 .
$$
如[整条路径删减](defect.md)，沿给定方向按顺序挑选已用的边副本，消去展开中的相应下降阶乘。于是余图中每条半边、场腿和剩余标记均乘 $p_i=\sqrt{t_i}$。余下标记对应的归一化荷矩为非负且由 Ginibre 至多为原图同一组标记的矩，另乘的 $p_i$ 也可去掉。余图配分比保留实际场。此时，止于场腿的链总权恰为 $m_{x_u}$。止于指定 $v$ 的链除去端点颜色因子二后的总权恰为 $K(x_u,x_v)$，因为改用两个 $e_2$ 端点时它们必须互连，且没有其它标记。每个固定有限图上展开绝对收敛。至此得 (4)。

## 传到整条带

取 $f\ge0$。依[交替插入](band.md)在固定截面先取时间无限。$\|P^{L/2}Z_f P^{L/2}\|^{2}$ 是真空下 $2m$ 个相隔 $L$ 步、正负交替的插入矩的 $m$ 次根极限。对每个固定 $m$，展开各插入的位置，再增场、增边到齐次实场 $a$ 的全格自由极限，这一步对原始荷单项式使用 Ginibre。此后才应用 (4)，不需要 $K$ 随普通边增加。有限标记的 (4) 可直接取自由极限。

迭代 (4) 后得到二分图上部分匹配的总权，孤立标号付 $U=M(a)\|f\|_1$，一对标号付 $2\sum_{x,y}f_x f_y K_a(jL,x-y)$，$j$ 是两者的编号差绝对值。记该配对矩阵为 $W$。其各行各列和均至多为
$$
 V=4\sum_{j\ge1\ {\rm 奇}}\sum_{x,y}f_x f_y K_a(jL,x-y).
$$
先选择匹配的正标号，再丢掉负端不得重复的限制。每个匹配含相同数量的正负孤点，故总权至多为 $(U^2+V)^m$。取根得第二行。复权先在 Fourier 基逐项取绝对值。带内使用逆幂范数得第一行。

令 $c_t=\sum_{z\in\mathbb Z^2}K_a(t,z)$。由[正场平面谱](../lee/goldstone.md)，$c_t$ 是 $e^{-|t|s}$ 的正混合。对每个 $s>0$，
$$
 4\sum_{j\ge1\ {\rm 奇}} e^{-jLs}=2/\sinh(Ls)\le (2/L)\coth(s/2).
$$
故 $4\sum_{j\ge1\ {\rm 奇}}c_{jL}\le 2\chi(a)/L$，用非负卷积核的行和界得 (1) 最后一行。再用 $\|f\|_1^2\le|B_R|\|f\|_2^2$ 和对 $f$ 的对偶性得 (2)。

最后由[倾斜整带 (7)](drift.md)，(3) 的第一行左侧至多为
$C\|P_{0,h'}^{L/2} Z_{|f|} P_{0,h'}^{L/2}\|^2$，其中 $0<h'\le C_b H$。该范数平方同样由 $2m$ 次交替矩给出，这次在正场 $h'$ 的无偏移柱上取，故 (1) 的后两行对一切 $a\ge h'$ 保持。由 $T\le CR$ 得 $L\asymp R/T$，因 $n_f\le |B_R|$ 有 $a_f M(a_f)\ge c H M(H)$，所以 $h'\le C' a_f$。在 (1) 取 $a=\max(h',a_f)$，用 $M(a)/a$ 递减即得 (3) 首式。另取 $a=\max(h',H)$ 对偶即得第二式。上述临界输入用于有偏移时的谱与压强比较，(4) 本身与临界温度无关。
