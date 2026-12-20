# 依次切开有序访问与三处相遇的转向

**研究稿，待复核。** 三维最近邻零场铁磁 XY，固定 $\beta=\beta_\chi$，$Q_R=\{|x|_\infty\le R\}$，$z_x=e^{\mathrm i\theta_x}$。全空间自由态记
$$
 \begin{gathered}
 G(x)=\langle z_0\bar z_x\rangle,\quad K(x)=\langle z_0^2\bar z_x^2\rangle,\quad
 X_R=\sum_{Q_R}G,\quad B=\sum_{Q_R}G^2,\quad Y=\sum_{Q_R}K,\quad
 D=X_R^2/R^3,\quad a=X_R/R^3 .
 \end{gathered}
$$
沿用[有限桥](finitebridge.md)的两端混合，$\Lambda$ 为有限自由子图，耦合可削弱。$f\ge0$ 支于 $Q_R$，$M=\sum f_x z_x$，
$\langle |M|^2\rangle_\Lambda=1$，$\|f\|_\infty\le C_0/(R^3\sqrt a)$。用单份物理流按 $f_u f_v$ 对两端 $u,v$ 混合，除以真空配分，各点均匀配对连同外腿。记 $I_x$ 为开链访问 $x$ 的指示，写
$$
 H_x=\mathbb E I_x=\langle z_x^2\bar M^2\rangle_\Lambda,\qquad
 P=\sum_{Q_R}H_x^2,\qquad
 U=1+\log_+(D/P),\quad V=1+\log_+(B/Y).
$$
$P>0$ 由 $H_x\ge f_x^2$。常数只依赖 $C_0$ 和模型。

## 两种相遇

先独立抽两条普通链，保留各自配对。令 $N$ 是 $Q_R$ 内的不同公共点数，$\mathbb E N=P$。对每个整数 $m\ge2$，
$$
 \boxed{\qquad
       \mathbb E N^m\le (Cm)^{Cm}\, P Y^{m-1}
                       U^\nu(U+V)^{\nu(m-2)} .\qquad}                     \tag{1}
$$
$\nu$ 是与 $m$ 无关的有限常数。下文也给出同起点两条无穷链的版本。关键是当读到第 $j$ 个点以后，切路的损失只依赖已走过的 $j-1$ 条二点边，平方求和只给 $B^{j-1}$。它们只进入对数。

另在同一对流上将蓝色箭头反转，重新按差方向均匀配对含外腿，见[共同访问](jointgate.md)。对三个互异点 $x,y,z\in Q_R$，令 $T_{xyz}$ 计两条开迹上各选取三次访问的方式数，第一路的次序为 $x,y,z$，第二路为同序或逆序。定义
$$
 A_{xyz}=\langle\bar M^2 z_x^2\bar z_y^2 z_z^2\rangle_\Lambda,\qquad
 W_{xyz}=K(x-y)H_z+K(y-z)H_x .
$$
有
$$
 \boxed{\qquad
 \sum_{x,y,z\ {\rm 互异}}(A_{xyz}-W_{xyz})_+^2
       \le C P Y^2 U^\nu(U+V)^\nu .\qquad}                            \tag{2}
$$
且任意 $L\ge1$ 满足
$$
 \boxed{\quad
   \mathbb E\sum_{\substack{x,y,z\ {\rm 互异}\\
        L^{-1}\le |x-y|/|y-z|\le L}}T_{xyz}
      \le C P Y^2[ U^\nu(U+V)^\nu+L^3 ] .\quad}                         \tag{3}
$$
这把[三个共同访问 (1)–(2)](packgate.md)中对半径的对数换成两个质量比的对数。$x,z$ 的距离可以任意小。式 (1) 的全阶界暂未得到无条件转向版，(3) 仍有次序和距离限制。

## 按访问次序逐次切开

对有序元组 $\mathbf x=(x_1,\ldots,x_j)\in Q_R^j$，约定事件 $E_{\mathbf x}$ 是沿链按顺序找到这些点，允许时间相等。依次取最早可用时间，记最后一次选定时间以后的尾段（含该位置）是否访问 $y$ 为 $J_{\mathbf x}(y)$。事件不成立时指标全为零。写
$$
 r_{\mathbf x}=\Pr(E_{\mathbf x}),\qquad
 S_j=\sum_{\mathbf x\in Q_R^j}r_{\mathbf x}^2,\qquad
 F_{\mathbf x}=C_1^j a\prod_{i=2}^j G(x_i-x_{i-1}).
$$
则 $\mathbb E J_{\mathbf x}(y)=r_{(\mathbf x,y)}$，$S_1=P$。取 $C_1$ 充分大，任意 $h\ge0$ 支于 $Q_R$，整数 $p\ge2$，
$$
 r_{\mathbf x}\le F_{\mathbf x},\qquad
 \mathbb E\left(\sum_y h_y J_{\mathbf x}(y)\right)^p
 \le F_{\mathbf x}(Cp)^{Cp}Y^{p/2}\|h\|_2^p .                             \tag{4}
$$

从第一个目标点开始，每次将首次到达放宽为所有入步，后面所有要求完整地保留为后段函数。按[反读切路 (4)](stopcluster.md)，从 $z$ 到 $v$ 的未作概率归一的普通桥上，目标 $x$ 处的后段测度受从 $x$ 到 $v$ 的普通桥测度乘以下式控制，
$$
            \mathbf1_{\{z=x\}}+\frac{\beta_\chi}{2}
                       \sum_{u\sim x}G^\Lambda_{zu}
                    \le C G(z-x).
$$
首项容纳零步到达。末步用全空间三角乘积界换掉邻点。此处反复切的是上界中的原耦合普通桥，不要求路径事件对耦合单调。第一步的 $z$ 按 $f$ 求和给 $C\sqrt a$。最终的 $v$ 按 $f$ 求和，若只读事件用 $\sum_v f_v G^\Lambda_{x_jv}\le C\sqrt a$。若读 $p$ 次矩则用[有限桥 (1)、(6)](finitebridge.md)，付 $C\sqrt a(Cp)^{Cp}Y^{p/2}\|h\|_2^p$，得到 (4)。

取 $h_y=r_{(\mathbf x,y)}$，保留 $E_{\mathbf x}$ 用 Hölder，再如[单行估计](intersection.md)约去 $\|h\|_2$，
$$
                \sum_y r_{(\mathbf x,y)}^2
             \le C p^\nu Y r_{\mathbf x}^{2-2/p} F_{\mathbf x}^{2/p}.
$$
逐条普通二点边平方求和，有
$\sum_{\mathbf x}F_{\mathbf x}^2\le C_2^j D B^{j-1}$，因为 $\mathcal B_{2R}\lesssim B$，此处 $\mathcal B_s=\sum_{Q_s} G^2$。于是
$$
        S_{j+1}\le C p^\nu Y S_j^{1-1/p}
                                (C_2^j D B^{j-1})^{1/p}.                 \tag{5}
$$
设 $Z_j=\max(1,S_j/(P Y^{j-1}))$。对 $p$ 取 $2+j\log C_2+U+(j-1)V$ 向上取整，则
$$
       Z_{j+1}\le C j^\nu[U+(j-1)V]^\nu Z_j .
$$
这是因为 $Z_j^{-1/p}\le1$ 且 $(C_2^j(D/P)(B/Y)^{j-1})^{1/p}\le\mathrm e$。最后
$$
 \mathbb E N^m
   =\sum_{\mathbf x}\left(\mathbb E\prod_{i=1}^m I_{x_i}\right)^2
   \le (m!)^2 S_m .
$$
确实可按首次到达排序，事件并集上界后按排列用 Cauchy–Schwarz，求和时重排标签不改变 $S_m$。与 (5) 合并得 (1)。

对两个从零出发的无穷普通单端链，令 $P=\sum_{Q_R}\Pr(x\in\gamma)^2\asymp Y$。同样有
$$
        \boxed{\qquad
        \mathbb E N^m\le (Cm)^{Cm} Y^m V^{\nu(m-1)} .\qquad}           \tag{6}
$$
此时在 (4) 换为 $F_{\mathbf x}=C_1^j G(x_1)\prod_{i=2}^j G(x_i-x_{i-1})$。固定 $R,j,p$，在有限自由盒上切开，尾段端点趋远时用[单端高阶矩的桥版本](eulermoment.md)及固定平移比，左边先截断步数再增加。由于 $\sum F_{\mathbf x}^2\le C^j B^j$，上述递推中取 $p$ 为 $CjV$ 向上取整即足够。

## 保留一个实际荷二比的转向

用[三个标记的接回与转向](packgate.md)的两条有限图不等式，
$$
       A_{xyz}\le 8\mathbb E I_x I_y I_z+W_{xyz},\qquad
                      \mathbb E T_{xyz}\le C A_{xyz}^2 .
$$
前者接回三处后，若全在同一普通开链上，付第一项。若有两枚标记落在同一闭圈，必为异号，只可能是 $x,y$ 或 $y,z$。抽掉开段后的圈关联至多是全空间相应的 $K$。后者在差方向把两路上选定的三处各按负正负转向，保留和方向，由两份同一磁窗的 Fourier 矩给出平方。拆接合的倍率只涉及固定个数的边重数矩，对削弱图的统一常数见[固定荷重数矩](twotrail.md#单点次数与访问概率)。于是 (1) 的三阶情形立即给出 (2)。

更精确地，令 $J=K(x-y),\,J'=K(y-z)$，则
$$
 \mathbb E\sum_{x,y,z\ {\rm 互异}}
             \frac{\min(J,J')}{\max(J,J')}T_{xyz}
     \le C P Y^2 U^\nu(U+V)^\nu .                                      \tag{7}
$$
因为这个权不超过一，且乘 $W_{xyz}^2$ 后至多为
$2JJ'(H_z^2+H_x^2)$，逐边求和即可。因此只要相邻位移的实际荷二关联可比，两段长度无需可比。

对于 (3)，固定 $z$ 和位移 $x-y$，符合距离限制的 $y$ 至多 $C L^3 |x-y|^3$ 个。而
$\sum_{u\in Q_{2R}} |u|^3 K(u)^2\lesssim Y^2$，由[位置比较](pointmirror.md)得 $|u|^3 K(u)\lesssim Y$。对另一项交换 $x,z$，结合 (2) 即可。

这些结论先在给定有限图上成立，$B,D,Y$ 始终取全格值。原模型按固定窗取足够大的自由盒后可过穷竭上极限。临界性用于有限桥矩界和单端律。式 (7) 未控制一长一短、荷二关联相差很大的两段同时出现的代价。即使仅要无权二阶矩，也不能由 (3) 略去这个问题，见[分层点集](packgate.md#剩下的几何困难)。
