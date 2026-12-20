# 稀疏壳上只在宏观分离点对间增键

取三维最近邻单位球面铁磁模型，固定有限 $N\ge4$、$\beta>0$，假设最大平移不变态磁化 $m_*=0$，记 $\pi$ 为[唯一平移不变 Gibbs 态](../continuity/sphere.md)。以下先用 $\pi$ 的点积磁化率无穷这一条件，
$$
 g(x)=\pi(s_0\cdot s_x),\qquad \sum_{x\in\mathbb Z^3}g(x)=\infty .     \tag{1}
$$
它在[周期端点](../continuity/endpoint.md)适用。如果普通自由立方盒的中心有异于 $\pi$ 的聚点，则 (1) 也必然成立。

## 结论

在普通零场自由立方盒 $Q_L=[-L,L]^3$ 中，可选点集 $D_L$，令 $M=|D_L|$，及对称非负核 $B_{xy}\le2$ 与 $t_L\to0$，满足
$$
 \begin{gathered}
 M\longrightarrow\infty,\qquad M=o(L^2),\qquad
 D_L\subset Q_{L/2}\setminus Q_{\kappa L},\\
 B_{xy}>0\quad\Longrightarrow\quad x,y\in D_L,\quad
                          |x-y|_\infty\ge\kappa L .                    \tag{2}
 \end{gathered}
$$
$\kappa>0$ 是固定常数。对任意预给的 $b_L\to\infty$，还能要求 $L^2/M\le b_L$。在原指数上只加
$$
          \frac{t_L}{2M}\sum_{x,y}B_{xy} C_{xy},
    \qquad C_{xy}=s_x\cdot s_y,                                      \tag{3}
$$
所得律在固定中心局部趋于 $\pi$。各点总新增耦合度至多 $2t_L$，没有外场或辅助点。$B$ 的秩有绝对上界。

因此，若沿一列半径原自由盒在中心局部趋于 $\eta\ne\pi$，则可取固定有限最近邻削弱 $J_{ij}=\beta p_i p_j$，$0<p_i\le1$ 在有限集外等于一，及固定最近邻键 $ij$，使沿这列半径
$$
 \boxed{\quad
  M\sup_{0<t<t_L,\ B_{xy}>0}
           [-\operatorname{Cov}_{p,t}(C_{ij},C_{xy})]
          \longrightarrow+\infty .
 \quad}                                                             \tag{4}
$$
这里下标表示在削弱图上作 (3)，将 $t_L$ 换成 $t$。削弱和 $ij$ 都可避开任一预给的固定有限区。$ij$ 与 $xy$ 是两条没有公共端点的正强度真键，后一条是长键。这样在[共端点稀疏膜](../switch/membrane.md)的面积量级上保有[齐次扰动](../switch/uniform.md)的分离性，而且三组 $\{i,j\},\{x\},\{y\}$ 的相互距离都与 $L$ 同阶。

本页未排除 (4)。若要据此排除异常，只需在这里的扰动族证明负部至多 $O(L^{-2})$，或者证明按 $B_{xy}$ 加权的负响应积分趋零。两测量键均为原图最近邻的假设不覆盖这里的长键。

## 平面磁化率

先说明第一段的最后一句。若 $\sum_x g(x)=\chi<\infty$，对 $\pi$ 在大立方内施加齐次场 $h$，由[半圆上界 (6)](../ising-ii/semicircle.md#逐点停止给出任意向量扰动)，每点压强增量至多 $h^2\chi/(2N)$。这里 $\pi$ 可用零场偶周期图逼近。极限是[体压强差](../continuity/join.md#趋零场和任意-gibbs-态) $p(h)$。由凸性，正场磁化 $m(h)\le p(2h)/h\le 2h\chi/N$，故由[交叉行和 (12)](../embedding/association/damping.md#任意零场可逼近态的交叉行和)，所有零场可逼近态都等于 $\pi$。

由 (1)、[切面判据 (5)](../continuity/cut.md#切面)及立方对称性，每个 $n\ge1$ 均有
$$
                 \sum_{|a|,|b|\le n}g(a,b,n)\ge c>0 .
$$
固定 $a$，在第三轴的中垂面作反射 Cauchy，测试为沿第二轴的等长区间内同一分量的和。由[整面与半整面反射正性](../continuity/glue.md)，
$$
 \sum_{|b|<2n}\left(1-\frac{|b|}{2n}\right)g(a,b,n)
 \le \sum_{|b|<2n}\left(1-\frac{|b|}{2n}\right)g(0,b,n).
$$
各项非负，故右边至少为 $c/(2(2n+1))$。按 $n$ 求和，并用[邻点移动 (3)](../continuity/cut.md#邻点移动)把各点移到最近的网点，得到每个固定正整数 $r$ 都有
$$
       \sum_{z\in r\mathbb Z^2,\ |z|_\infty\le R} g(z,0)
               \ge c_r\log R\qquad (R\ge R_0(r)) .                   \tag{5}
$$
移动距离和合并重数均只依赖 $r$。

## 平衡各块的纵场

先固定网距 $r$，取[一层稀疏纵场](../switch/membrane.md#隔离性的应用)所选的六面网 $D=D_L$。它位于边长约 $L/4$ 的立方体表面，距中心至少 $cL$，$M\asymp (L/r)^2$。凡在 $D$ 上施加强度落在固定正紧区间内的任意同向场，原自由图在中心局部趋于 $\pi$。此处相位只需同时对所有正有理强度选好。任一固定紧区间上的一致性见所引证明。将每面平分成 $m\times m$ 个小方块，公共边角任意分配，将保留的点分成 $k=6m^2$ 组 $D_a$，记 $a(x)$ 为所属组。$m$ 为后面选定的大常数。每组渐近占 $1/k$，除去相对数目趋零的边界带，各组内部都是固定的 $r$ 网格。

取 $X,Y$ 两个正交坐标，给各组加任意强度 $H_a\ge0$ 的 $X$ 场，其余点不加场。记局部磁化 $m_x(H)=\langle X_x\rangle_H$。当 $L\to\infty$ 且 $\max H_a\to0$ 时，对每组 $a$ 均有
$$
    \frac1M\sum_{x,y\in D_a}\langle Y_xY_y\rangle_H\longrightarrow\infty .
                                                                        \tag{6}
$$
确实，在 $D_a$ 上均匀选择观察点，任一局部聚点满足原零场 Gibbs 条件，且在平行于该面的两个独立 $r$ 格平移下不变。故由[两独立平移的唯一性 (6)](../os/vector/surface.md#局部偏差的计数)等于 $\pi$。横核非负，在和式中只保留距首点至多 $R$ 的网点。先令 $L\to\infty$ 再令 $R\to\infty$，(5) 给 (6)。该论证不需要自由盒的点态二点上界。

现在固定任意 $t>0$。可选固定 $0<h_0<t$，使对于充分大的 $L$，所有 $H_a\in[0,h_0]$ 下，(6) 左侧均大于 $2/(kt)$。否则取 $h_0\to0$ 及一列违例即可。对 $w\in[0,1]^k$，取 $H=h_0 w$。由旋转 Ward 式
$$
 m_x(H)=\sum_{y\in D}H_{a(y)}\langle Y_xY_y\rangle_H .
$$
当 $w_a=1$ 时，$M^{-1} w_a\sum_{x\in D_a}m_x(H)>2 h_0/(kt)$，当 $w_a=0$ 时左边为零。由立方体介值定理，存在一个 $w$ 使
$$
       \boxed{\quad \frac{w_a}{M}\sum_{x\in D_a} m_x(h_0 w)
                            =\frac{h_0}{kt}\quad(1\le a\le k).\quad}  \tag{7}
$$
例如将各坐标减去相应的左边与右边之差再截回 $[0,1]$，取 Brouwer 不动点。各面上的严格号迫使不动点在内部。特别 $w_a\ge h_0/(kt)$，此下界可以依赖 $r,t$，不依赖 $L$。

## 秩一扰动和零和模式

写 $S_a=w_a\sum_{D_a}s_x$，$S=\sum_a S_a$，$\mu_0$ 是未加场的自由图，$\mu_t$ 是以 $\exp(t|S|^2/(2M))$ 加权归一的自旋律。定义
$$
 P(h)=M^{-1}\log\mu_0(e^{h X_S}),\qquad
 F(u)=P(\sqrt u)-\frac{u}{2t},\qquad u\ge0 .
$$
由[纵向协方差逐项不超过横核](../ising-ii/lorentz.md)及 Ward 式，$P''(h)\le P'(h)/h$，故 $F$ 凹。由 (7)，$F$ 在 $u_0=h_0^2$ 取最大值 $F_*$，置 $G(u)=F_*-F(u)$。

将秩一扰动用一个 $N$ 维高斯积分写成共同场 $h e$ 的混合，$e$ 为均匀单位方向，各组实际场为 $h w_a e$。径向密度关于 $du$ 正比于
$$
                 u^{N/2-1}\exp(M F(u)),\qquad u=h^2 .
$$
由 (6)、Ward 式与 $w$ 的正下界，对充分小的固定 $h_1>0$ 及充分大 $L$，在 $0<h\le h_1$ 上一致有 $P'(h)/h\ge2/t$。故 $F'(u)\ge1/(2t)$ 于该区间，$h<h_1/2$ 的质量指数小。又 $P(h)\le h$，$h>4t$ 的质量也趋零。由上一节的同向场结论及旋转不变性，
$$
                             \mu_t\xrightarrow{\rm loc}\pi .            \tag{8}
$$

下一步给出与 $r,t,h_0$ 都无关的控制。任取 $v=(v_a)\in(\mathbb R^N)^k$，$\sum_a v_a=0$，则
$$
 \boxed{\quad
     \mu_t\exp\left(\sum_a v_a\cdot S_a\right)
        \le 2^{N/2}\exp\left(\frac{M}{kt}\sum_a |v_a|^2\right).
 \quad}                                                              \tag{9}
$$
记 $P(h e+v)$ 为以 $M$ 归一的多组压强，即把共同向量 $h e$ 在各组换成 $h e+v_a$，仍然乘 $w_a$。在背景 $h_0 e$ 处用[半圆上界 (6)](../ising-ii/semicircle.md#逐点停止给出任意向量扰动)。对 $z_a=(h-h_0)e+v_a$，其二次余项上界为
$$
 \begin{aligned}
 &\frac1{2M}\sum_{x,y\in D}K_{xy}w_{a(x)}w_{a(y)}
                                     |z_{a(x)}||z_{a(y)}|\\
 &\qquad\le \frac1{2Mh_0}\sum_{x\in D} w_{a(x)} m_x(h_0 w)|z_{a(x)}|^2
         =\frac1{2kt}\sum_a |z_a|^2 ,
 \end{aligned}
$$
其中 $K$ 为背景横核，不等号用 $2ab\le a^2+b^2$ 与 Ward 式。一次项由 (7) 为 $(h-h_0)h_0/t$。合并后有
$$
 P(h e+v)-h^2/(2t)\le F_*+\frac1{2kt}\sum_a|v_a|^2 .
$$
在 $2v$ 处用此界，在零处用精确值，对中点用凸性，得
$$
 P(h e+v)-h^2/(2t)
          \le F_*-\tfrac12 G(h^2)+\frac1{kt}\sum_a|v_a|^2 .
$$
高斯混合中出现的径向积分之比至多为 $2^{N/2}$。事实上由 $G$ 凸、$G(u_0)=0$，
$$
 \int_0^\infty u^{N/2-1} e^{-M G(u)/2}\,du
 \le 2^{N/2}\int_0^\infty v^{N/2-1}e^{-M G(v)}\,dv ,
$$
只须取 $v=(u+u_0)/2$，使用 $v\ge u/2$。这证明 (9)，无需最大点的非退化性。

## 去掉近点对

禁止同组及距离小于 $L/(100m)$ 的任意两组，组间距离取两组任意两点的最小最大范数距离。每组至多禁止 $q$ 组，$q$ 可取绝对常数，与 $m$ 无关。确实逐面考察，只须计算直径 $O(L/m)$ 的立方体在每张面上能碰到多少个边长约 $L/(4m)$ 的小格。令 $A$ 为允许关系的零一对称矩阵，$d_a$ 为第 $a$ 行禁止数，$J$ 为全一矩阵。存在对称矩阵 $T$ 满足
$$
 T_{ab}=0\ (A_{ab}=0),\quad
 1/2\le T_{ab}\le2\ (A_{ab}=1),\quad
 T\mathbf1=k\mathbf1,\qquad \|T-J\|_{\rm op}\le k/8 .               \tag{10}
$$
具体可取 $T_{ab}=A_{ab}(1+u_a+u_b)$。行和要求
$$
      [\operatorname{diag}(k-d_a)+A]u=d .
$$
方括号相对 $k I+J$ 的最大绝对行和扰动至多 $2q$，后者之逆的最大绝对行和至多 $3/(2k)$。故 $k$ 充分大时可解且 $\|u\|_\infty\le3q/k$。于是 $T-J$ 的最大绝对行和至多 $7q$，固定 $m$ 充分大即得 (10)。

置 $E=T-J$，令 $S^\perp$ 为块向量 $(S_a)_a$ 在零和子空间的正交投影。新核及相对 $\mu_t$ 的未归一密度为
$$
   B_{xy}=w_{a(x)}T_{a(x)a(y)}w_{a(y)}\quad (x,y\in D),\qquad
   R=\exp\left(\frac{t}{2M}\sum_{a,b}E_{ab} S_a\cdot S_b\right).
$$
在 $D$ 外核置零。因 $E\mathbf1=0$，$|\log R|\le kt|S^\perp|^2/(16M)$。在 (9) 令 $v$ 为零和子空间上方差 $kt/(4M)$ 的各向同性中心高斯，再积分，得到
$$
   \mu_t(R^2+R^{-2})
    \le 2\mu_t\exp\left(\frac{kt}{8M}|S^\perp|^2\right)
    \le 2^{1+Nk/2}.
$$
故归一密度二阶矩一致有界。新律的任何局部聚点仍是原零场 Gibbs 态，因为新增键都在远处。又由 (8) 和 Cauchy，它在所有连续柱函数上的期望都由常数乘 $L^2(\pi)$ 范数控制，故相对 $\pi$ 绝对连续。$\pi$ 尾平凡，绝对连续的 Gibbs 态只能等于 $\pi$。这就证明对每个固定 $r,t$，只在允许组之间增键也选择 $\pi$。

## 取对角线及读出负响应

取 $r\to\infty$、$t\downarrow0$ 足够慢，即得 (2)–(3)。$M\asymp (L/r)^2$ 的比较常数对充分大的 $L/r$ 一致，可以同时满足 $L^2/M\le b_L$。允许组之间距离的比例只由固定 $m$ 决定。

若原中心异常，用[有限削弱的选取](../switch/spoke.md#选取有限削弱)得到 $\eta_p(C_{ij})-\pi_p(C_{ij})>0$。两端重权都是同一个有正上下界的局部连续函数，故充分大时
$$
 \frac1{2M}\int_0^{t_L}\sum_{x,y} B_{xy}
             \operatorname{Cov}_{p,t}(C_{ij},C_{xy})\,dt\le-\delta
$$
其中 $\delta>0$ 固定。由于 $\sum_{x,y}B_{xy}\le2M^2$，直接得到 (4)。特别可以把任意固定常数倍的 $L^{-2}$ 负误差逐项丢掉，积分损失仍趋零。
