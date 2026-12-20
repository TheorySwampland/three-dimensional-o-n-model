# 低温的平面荷源与电势传播

取有限连通图，边强 $\beta J_a$，各 $J_a>0$ 固定。单位球面自旋分量数 $N\ge2$，令 $z_i=s_i^1+\mathrm i s_i^2$。用无场球面律定义
$$
       W(q,p)=\left\langle
                  \exp\left(\sum_i q_i z_i+p_i\bar z_i\right)
                           \right\rangle_0,\qquad q_i,p_i\ge0 .
$$
两组场强各至少一个正分量。对每条边的耦合导数，本文给出低温展开首项和严格符号。此处固定图、相对边强与源，不要求各处的两种源平衡。特别地，对[四维投影平均](../four-radius.md#在扩大后的半柱上作一次角平均)，若两个图相同，按四维半径固定所有有效耦合后，这就是所需的单次源读数。

两点积的低温首项和以电势差区分阶数的办法已有[条件化展开](../../dimer-hit/cubic/cold.md)。下面给出另一种证明。它从局部旋转的分部公式出发，每步只对一个高斯多项式解方程，适用于更一般的旋转平均插入。

## 测边和电势

选源集 $S=\{i:p_i+q_i>0\}$ 中一点 $o$ 接地。令 $L$ 为图 Laplace 矩阵在其余点的主子矩阵，$G=L^{-1}$，以零行列扩到 $o$。对任一测量点对 $e=uv$ 定向，写
$$
       b_e=\mathbf e_u-\mathbf e_v,\qquad \psi^e=G b_e .
$$
允许 $e$ 不是原图边。$\partial_e$ 表示给 $J_e$ 加一个独立增量后在零处求导，故
$\partial_e\langle F\rangle_0=\beta\operatorname{Cov}_0(F,s_u\cdot s_v)$。
若测边已存在，也可直接对其实际 $J_e$ 求导。

令 $n=N-1$，并写
$$
 Q=\sum_i q_i,\quad P=\sum_i p_i,\quad
 \nu=2\sqrt{QP},\qquad
 w_i=\tfrac12(q_i/Q+p_i/P),\quad
 d_i=\tfrac12(q_i/Q-p_i/P).
$$
令 $A_N(\nu)$ 为单点第一坐标的矩母函数，$m=A_N'(\nu)/A_N(\nu)$。定义非负二次型
$$
 \mathcal E_0(v)=\frac{\nu^2}{2}\left[
            \frac{n m}{\nu}\operatorname{Var}_{w}v
         +\left(1-\frac m\nu\right)
                       \left(\sum_i d_i v_i\right)^2\right] .
                                                                    \tag{1}
$$
这里 $w$ 是 $S$ 上的概率，$m>0$，$m/\nu$ 等于单点场下一个横向分量的二阶矩，故小于一。于是 (1) 只在 $v$ 于 $S$ 为常数时为零。对 $r\ge0$ 令
$$
 \begin{split}
 S_0&=S,\\
 S_{r+1}&=S_r\cup\bigcup_{a:\ \psi^a|_{S_r}\ne0}
                             \{\text{原边 }a\text{ 的两个端点}\},\\
 \mathcal E_{r+1}(v)&=\sum_{a=ij\in E} J_a
       \left[\tfrac n2(v_i^2+v_j^2)-v_i v_j\right]\mathcal E_r(\psi^a).
 \end{split}                                                       \tag{2}
$$
第二行只用原图正边。求导时不对任何集合求导。

**结论。** 若 $r$ 是使 $\psi^e|_{S_r}\ne0$ 的最小下标，则
$$
        \boxed{\quad
    \partial_e\log W(q,p)=
               \beta^{-r-1}\mathcal E_r(\psi^e)+O(\beta^{-r-2}),
                \qquad \mathcal E_r(\psi^e)>0 .
        \quad}                                                       \tag{3}
$$
若没有这样的下标，该导数恒为零。故在每个固定参数点，所有边的导数对充分大的 $\beta$ 都非负。对单位自旋在每点再乘固定正长度 $l_i$ 的版本，将 $J_{ij}$ 换成 $l_i l_jJ_{ij}$，两种源分别乘 $l_i$。固定其余参数时，各 $l_i$ 方向的导数也在充分低温下非负，因为增源的符号由角正展开直接给出。此处的低温阈值可能依赖全部参数，不能直接用于图长和场强同时发散的单端柱，也不适用于两张图不同的[四点反例](diamond.md)。

## 旋转分部与高斯方程

先把任意光滑观测作整体正交平均，旋转不变后钉住 $s_o$ 为第一单位向量。置 $\epsilon=1/\beta$，在同向处使用球冠坐标
$$
             s_i=(c_i,\sqrt\epsilon\,X_i),\qquad
             c_i=(1-\epsilon |X_i|^2)^{1/2},\qquad X_o=0 .
$$
用 $\mathbb E_\epsilon$ 表示真实无场期望，$\mathbb E_G$ 表示 $n$ 列独立协方差为 $G$ 的实高斯期望。考虑仅依赖 $A\subset V$ 中 $X$ 变量的多项式 $F$，$o\in A$。写 $X_i^\alpha$ 的偏导为 $\partial_{i\alpha}$。有只依赖同一组点的多项式 $H_{s\alpha}$，使
$$
 F-\mathbb E_G F =
  \sum_{s\in A\setminus\{o\},\alpha}
           \left[X_s^\alpha H_{s\alpha}
                     -\sum_i G_{si}\partial_{i\alpha}H_{s\alpha}\right],
 \qquad
 \mathbb E_G\partial_{k\gamma}H_{s\alpha}
      =\tfrac12\mathbb E_G\partial_{k\gamma}\partial_{s\alpha}F .       \tag{4}
$$
事实上，取 $H_{s\alpha}=\partial_{s\alpha} U$，其中 $U$ 是在这组点上求解
$$
 \left(\sum X_s^\alpha\partial_{s\alpha}-
        \sum G_{si}\partial_{i\alpha}\partial_{s\alpha}\right)U
                      =F-\mathbb E_G F
$$
的零均值解。可取 $U=\int_0^\infty(P_tF-\mathbb E_GF)\,dt$，其中
$P_tF(X)=\mathbb E_G F(e^{-t}X+\sqrt{1-e^{-2t}}\,X')$。
在积分内作两次偏导，再用高斯不变性，得到 (4) 的后式。$H$ 的系数只依赖 $F$ 及 $G$ 在 $A$ 上的主子矩阵。

在点 $i$ 将第一轴转向第 $\alpha$ 根切轴，生成元乘 $\sqrt\epsilon$ 后，在该图表上是 $c_i\partial_{i\alpha}$。置
$D_i=(1-c_i)/\epsilon$，令 $\psi^s=G\mathbf e_s$。对 (4) 中各 $H_{s\alpha}$ 用该旋转分部，并对旋转位置 $i$ 乘 $G_{si}$ 求和，得
$$
 \mathbb E_\epsilon F=\mathbb E_G F+
              \epsilon\mathbb E_\epsilon T_\epsilon F,                \tag{5}
$$
其中等式按任意有限阶的渐近展开理解，并且
$$
\begin{split}
 T_\epsilon F={}&
  -\sum_{s,i,\alpha} G_{si} D_i\,\partial_{i\alpha}H_{s\alpha}\\
 &+\sum_{a=ij\in E}\sum_{s,\alpha}
     J_a(\psi^s_i-\psi^s_j)
          (D_j X_i^\alpha-D_i X_j^\alpha)H_{s\alpha}.
\end{split}                                                         \tag{6}
$$
为看清符号，旋转作用在 Gibbs 指数上得
$-(LX^\alpha)_i+\epsilon\sum_j J_{ij}(D_j X_i^\alpha-D_i X_j^\alpha)$。线性项乘 $G$ 后正好消去 (4) 的坐标乘项。

所有这些计算可先在球冠内插入固定光滑截断，其在同向构形附近为一。在钉根的紧空间上，同向为唯一最大点，二次型为 $L\otimes I_n$。在测边参数的充分小邻域内仍有一致的邻域外能隙和一致正定的二次型。截断导数的贡献及其一次参数导数均指数小。球冠内有可积的高斯上界乘固定多项式，参数微分在指数中只需对已扣去同向能量的差求导。把根式作有限展开并在 $|X|\le \epsilon^{-1/12}$ 先截断即可逐阶取 (5)，余下高斯尾小于任意幂。每次再用 (5) 时只须处理多项式系数。固定的光滑旋转平均观测在图表中的展开只有整数阶，因为同时反转所有切向坐标不变。

## 一次传播

记
$$
      \mathcal H_F(v)=
         \sum_{\alpha=1}^n \mathbb E_G
                  \left(\sum_i v_i\partial_{i\alpha}\right)^2 F ,
                      \qquad v_o=0 .
$$
把 $D_i$ 换成 $|X_i|^2/2$ 得到 $T_0$。若 $v|_A=0$，则
$$
 \boxed{\qquad
 \mathcal H_{T_0 F}(v)=
    \sum_{a=ij\in E} J_a
       \big[\tfrac n2(v_i^2+v_j^2)-v_i v_j\big]\,
                                \mathcal H_F(\psi^a).
 \qquad}                                                            \tag{7}
$$
证明时，(6) 第一行及 $H_{s\alpha}$ 本身在所求方向上的导数都为零。第二行括号作两次方向微分并求切轴和，给出
$$
        (n v_j^2-2v_i v_j)X_i^\alpha
                        -(n v_i^2-2v_i v_j)X_j^\alpha .
$$
乘 $H_{s\alpha}$ 作高斯分部，按 (4) 将
$\mathbb E_G[X_i^\alpha H_{s\alpha}]$
换成
$\frac12\sum_k G_{ik}\mathbb E_G[\partial_{k\alpha}\partial_{s\alpha}F]$。
对每个 $s,k\in A\setminus\{o\}$ 还可用
$$
 \sum_{ij\in E} J_{ij}(\psi^s_i-\psi^s_j)
                (v_i^2\psi^k_i-v_j^2\psi^k_j)=v_s^2\psi_s^k=0 .
$$
因而可在求和中把
$v_j^2\psi^k_i-v_i^2\psi^k_j$
换成
$(v_i^2+v_j^2)(\psi^k_i-\psi^k_j)$。整理即为 (7)。

## 首个导数

若 $F$ 支于 $A$，则 (6) 每阶的多项式都只用 $A$ 和满足 $\psi^a|_A\ne0$ 的边端点。还需注意对边强求导时可能有零系数复活。这里
$$
                \partial_e G=-\psi^e(\psi^e)^{\mathsf T}.
$$
因此当 $\psi^e|_A=0$ 时，(4) 和 (6) 中用到的全部 $G$ 行不变到一阶，(6) 中直接对 $J_e$ 求导的系数也为零。若测边不存在，则在公式中先以零强度补入。

设固定旋转平均观测的首项为常数，下一项为 $\epsilon F_2(X)$，支于 $S$。按 (5) 反复展开，直到在 $S_r$ 上能看见测边电势。前 $r$ 步的多项式及其高斯平均都对测边导数无贡献。每多走一步至少多一个 $\epsilon$。故在 $\epsilon^{r+1}$ 阶只有 $F_2$ 后连续 $r$ 次取 $T_0$ 的项可能有贡献。对最后的高斯平均求导得
$$
         -\tfrac12\mathcal H_{T_0^r F_2}(\psi^e).
                                                                         \tag{8}
$$
对 $r\ge1$，(8) 中的 $v=\psi^e$ 在 $S_{r-1}$ 上为零，故可用 (7)。继续递推时，若 $v$ 在 $S_k$ 上为零，(7) 的边系数仅在某个端点的 $v$ 非零时才有贡献。这样的边满足 $\psi^a|_{S_{k-1}}=0$，否则其两个端点都已在 $S_k$ 内。因此可继续用 (7) 到底。该论证同时处理了原观测的所有高阶余项，没有把局部四次项逐层重新假设为同一形状。

## 源读数的初始二次型

令 $\mathbf h_i$ 为满足 $\mathbf h_i\cdot s_i=q_i z_i+p_i\bar z_i$ 的复向量，点积取双线性。整体和 $\mathbf h$ 满足 $\mathbf h\cdot\mathbf h=\nu^2$。同向处旋转平均为 $A_N(\nu)$。记
$$
      D_{ij}^*=\int e^{\mathbf h\cdot s}
               \big[\mathbf h_i\cdot\mathbf h_j
                      -(\mathbf h_i\cdot s)(\mathbf h_j\cdot s)\big]\,d\sigma(s).
$$
在同向自旋 $s$ 给定后，其余正交标架在切平面均匀。源指数的二次项为
$$
 F_2=\frac{1}{2n}\sum_{ij}D_{ij}^* X_i\cdot X_j
          -\frac12\sum_i |X_i|^2
                       \int(\mathbf h_i\cdot s)e^{\mathbf h\cdot s}d\sigma(s)
     =-\frac1{4n}\sum_{ij}D_{ij}^* |X_i-X_j|^2 .
$$
最后一步用球面分部
$\sum_jD_{ij}^*=n\int(\mathbf h_i\cdot s)e^{\mathbf h\cdot s}d\sigma(s)$。
取两次方向微分，得到
$$
        -\frac{\mathcal H_{F_2}(v)}{2A_N(\nu)}
           =\frac{1}{4A_N(\nu)}\sum_{ij}D_{ij}^*(v_i-v_j)^2 .
$$
由 $\mathbf h_i\cdot\mathbf h_j=\nu^2(w_i w_j-d_i d_j)$、
$\mathbf h_i\cdot\mathbf h=\nu^2 w_i$ 以及单点矩母函数的 Hessian，
$$
      \frac{D_{ij}^*}{A_N(\nu)}
        =\nu^2\left[\frac{n m}{\nu}w_i w_j-
                       (1-m/\nu)d_i d_j\right].
$$
这些旋转不变公式可先对实向量由微分得到，再以幂级数延拓到复向量。代入正好是 (1)，从而 (8) 给出 (3)。

若 $\mathcal E_r$ 在 $S_r$ 的非恒定电势上严格正，则 (2) 中新纳入的边都有严格正的旧系数。它们在 $S_{r+1}$ 上连通，因为它们正是从 $S_r$ 中各点向根点通单位流时所有非零电流边的并。沿正电流方向无圈，内部守恒将所有这些边放在源到根的路上。因此即使 $n=1$，括号为 $(v_i-v_j)^2/2$，也有下一步所需的严格性。$n>1$ 时对接地电势同样成立。这完成归纳。

令 $S_\infty$ 为稳定后的点集。它以外每个连通块只能接到其中一个点，否则所有从 $S_\infty$ 到根的电势在两个接点都相同，与 $G$ 在未接地的源集上的正定性矛盾。把每个外部块的点映到唯一接点，$S_\infty$ 内的点映到自身。若 $\psi^e$ 在 $S_\infty$ 上为零，两个端点映到同一点。给定该点自旋后，外部各块的条件律与内部其余部分无关，且关于该点的转动协变。故测边点积的条件均值为常数，导数对任意温度为零。若只有一个源点，整个插入的旋转平均本已是常数。

最后，换成初始观测 $s_a\cdot s_b$，则 $F_2=-|X_a-X_b|^2/2$，(1) 改为 $n(v_a-v_b)^2/2$。这恢复[两点积低温式](../../dimer-hit/cubic/cold.md#结论)，两种方法对固定图均不推出临界点的两键符号。
