# 球面普通桥上的对称矩阵切口

**研究稿，待复核。** 先在有限零场铁磁图取 $N\ge2$，$s_i$ 是单位球面自旋。令
$$
       x_a(i)=\sqrt2\,a\cdot s_i,\qquad d_T(i)=s_i^{\mathsf T}T s_i,
       \qquad G_{ij}=2\langle s_i^1s_j^1\rangle
                    =\tfrac2N\langle s_i\cdot s_j\rangle.
$$
$a$ 为单位颜色向量，$T$ 为对称矩阵，允许复线性延拓。$T$ 无迹时 $d_T$ 是二阶球谐。取两个正交单位色 $a,b$，$z=s^a+{\rm i}s^b$，则 $x_a=\sqrt2\Re z$、$d_{aa^{\mathsf T}-bb^{\mathsf T}}=\Re z^2$。在此规范下 $G_{ij}=\langle z_i\bar z_j\rangle$，普通桥未归一总质量为 $G_{ij}$，其自然时钟沿用[球面后段 (3)](../../os/vector/suffix.md#时间密度)。若使用点积二点作桥质量，每一整条桥另乘 $N/2$。

## 原格点恒等式

给 $2l$ 个磁槽和 $m$ 个张量槽，张量位置 $y_i$ 互异，暂时全取无迹。对磁标签的无向完美配对 $\pi$，取一份图上 $l$ 条有指定配对的普通链，记其测度为 $\Pi_\pi$。磁端因子 $\sqrt2$ 已计入，但暂不乘方向 $a$。给每条链任取首尾，记颜色向量为 $a_\gamma,b_\gamma$。在链上每次接合分一份实际时间 $t$，一链在 $y$ 处的总时间记为 $T^\gamma_y$，闭圈先积分。令 $q_y=1-\sum_\gamma T^\gamma_y,\ p_y=\sqrt{q_y}$。对任一组余下槽 $B$，用 $\omega_p(B)$ 表耦合 $p_ip_j J_{ij}$ 下的矩，每根余下的单腿在所在点另乘 $p$，所以张量槽另乘 $p^2$。

给第 $\gamma$ 条链分配一组标记 $I_\gamma$。对每个 $i\in I_\gamma$，在该链于 $y_i$ 的各次停留中选一次，若选出的时序为 $i_1,\ldots,i_k$，令
$$
  L_\gamma(I_\gamma)=
       \sum_{\text{各次选择}}
           (a_\gamma^{\mathsf T}T_{i_1}\cdots T_{i_k}b_\gamma)
                         \prod_{j=1}^k t_{i_j}.
$$
空集用单位矩阵。全矩为
$$
 \boxed{\displaystyle
  \sum_\pi\;\sum_{I=I_0\sqcup\bigsqcup_{\gamma\in\pi} I_\gamma}
       \int \prod_{\gamma\in\pi} L_\gamma(I_\gamma)\,
               \omega_p\left(\prod_{i\in I_0} d_{T_i}(y_i)\right)
                                                       d\Pi_\pi .}   \tag{1}
$$

为证，对每点 $2d$ 枚编号腿取普通配对，单一配对的球面积分系数是
$$
 \frac{\Gamma(N/2)}{2^d\Gamma(N/2+d)}
    =2^{-d}\int_{\substack{t_j\ge0\\\sum_{j=1}^d t_j\le1}}
                       (1-\sum_j t_j)^{N/2-1}\,d^dt.
$$
每枚张量的两个有编号槽在矩阵处相接，所有内部点普通配对保持原样。若两个槽在同处直接互配，给零迹。其余情形中沿任一磁端出发，磁端间路线各经过若干张量。缩掉这些张量后，每处变成一枚接合。在反向恢复时，有两种方式辨认原来的两个张量槽，因 $T_i$ 对称而给同一矩阵乘积。把当前接合时间拆成两份并对拆分点积分，付该次时间 $t$；新增一对的 $1/2$ 恰消掉两种编号选择。未在开路上的张量留在余图。固定所有开路实际时间以后，在剩余单纯形作伸缩，局部只多出 $q_y^{N/2-1}$ 及每个未用腿的 $p_y$ 因子。前一因子已经属于 $\Pi_\pi$ 的路径密度，后一因子正是 $\omega_p$。带编号的边副本仍按指数的阶乘计费，如[球面配对路](../../continuity/real-wick.md#被标记的一条路)。故 (1) 成立，允许多次访问同一位置。多个不同标记若要求放在同一个格点，需要另外计算同处切口，本页不作这个替换。

在两磁端的单链情形，写 $\mu_{uv}$ 为 $\Pi_\pi$，有
$$
 \begin{aligned}
 \langle x_a(u)x_b(v)d_T(y)\rangle
       &=(a^{\mathsf T}T b)\int T^\gamma_y\,d\mu_{uv},\\
 \tfrac12\langle z_u z_v\bar z_y^2\rangle
       &=\int T^\gamma_y\,d\mu_{uv}.
 \end{aligned}                                                       \tag{2}
$$
在第二式取 $a=b=(e_1+{\rm i}e_2)/\sqrt2$ 与 $T=(e_1-{\rm i}e_2)(e_1-{\rm i}e_2)^{\mathsf T}$。此处不出现 $N/2$ 的额外因子。反之 $T=I$ 并非无迹，但在单链的一次插入仍可将 $d_I=1$ 列作 $T^\gamma_y+q_y$，后项是余图的单位张量。

## 余图中的活动端符号

固定确定的 $p$。设
$$
          A(i)=p_xp_i\langle z_i\bar z_x\rangle_p,\qquad
          H(i,j)=p_x^2 p_i p_j\langle z_i z_j\bar z_x^2\rangle_p.
$$
则在 $\ker A$ 上 $H$ 半负。事实上以 $u_i$ 为普通正荷源，先只留同一符号，负荷都在 $x$。由[平面源稳定性](flag.md#按固定标签逐次加一条腿)和总荷平衡，有
$$
              \Re\frac{H(u,u)}{2 A(u)}\ge0
                                             \qquad(\Re u_i>0).
$$
分母不恒零时对某个严格正实 $u$ 有 $A(u)>0$；令 $u\mapsto u+{\rm i}t v$，其中 $A(v)=0$、$v$ 实，送 $t\to\infty$ 即得。分母恒零时 $x$ 与所有有效端不连通或半径为零，分子也为零。这里可先给全部额外的源一个正小数再令其趋零。各项本身非负可由平面角的 Fourier 展开得到，在给定其余分量时各边的角耦合仍非负。故[活动端比较 (1)](../clock/active.md#当前图的一次比较)的有限图证明可逐字用于这些 $A,H$ 的相应定标，没有使用点积对另一条边的单调性。

下文在格距列上取
$$
              X_a=x_a/\sqrt{g_R},\qquad
              D_T=d_T/b_R,\qquad m_R=R^3 b_R,\qquad g_R=G_{0,R e_1}.
$$
可取 $b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle$，或另一固定正定标。每个空间窗带 $R^{-3}$ 求和，张量槽的标记时间单位就是 $m_R$。
