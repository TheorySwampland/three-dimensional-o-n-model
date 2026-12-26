# 应力系数作为平移不变的有号 Gibbs 泛函

**条件定理，研究推导待复核。** 取[固定格步定标](ratio.md)的假设。用 $\tau$ 表示对角差或面元剪切的实立方群表示，空间分别记为 $V_\tau$，取矩阵内积 $A:B$。每型选定[同一枚基准的立方像](ratio.md#一枚基准)，延拓成线性模板 $A\mapsto U(A)$，记相应慢变函数为 $w_\tau$。

存在唯一线性泛函 $\mathscr L_\tau$，定义在原格全体有界实柱函数 $F$ 上，取值于 $V_\tau$，具有下列性质。

* 内部 $O(2)$ 不变，立方等变，$\mathscr L_\tau(U(A))=A$。
* 对每个有限区域 $\Lambda$ 和原温度的 Gibbs 条件核 $\gamma_\Lambda$，
  $$
              \mathscr L_\tau(F)=\mathscr L_\tau(\gamma_\Lambda F).
                                                                    \tag{1}
  $$
* 在 $Q_r$ 上为有限有号测度，其相对于自由 $Q_{4r}$ 在 $Q_r$ 的边缘 $\nu_r$ 的密度 $D_r$ 满足
  $$
                  \|D_r\|_\infty=O(r^{3+\eta'})
                                                                    \tag{2}
  $$
  对某个 $0<\eta'<\eta$，其中 $\eta$ 是[基准比较 (2)](ratio.md)的统一幂降。

这个泛函自动**平移不变**。$D_r$ 只读 $\partial Q_r$，而且
$$
 \boxed{\qquad
   \int |D_r|\,d\nu_r\asymp\|D_r\|_\infty\asymp
                       \frac{r^3}{w_\tau(r)}.
  \qquad}                                                           \tag{3}
$$
相同大小的下界也适用于任一固定单位方向的标量分量。这里 $|D|$ 是矩阵范数。没有把相容的有限边缘延拓成有限全格有号测度。

记 $\Pi_\tau$ 为全体对称矩阵到 $V_\tau$ 的正交投影，$z_R=z(1/R)$ 为磁点单位。对 $\xi\ne0$，取 $R=\lceil|\xi|\rceil$，则
$$
       \frac{z_R^2 w_\tau(R)}{R^3}
          \mathscr L_\tau(s_0\cdot s_\xi)
        =\frac{16\pi B}{3\Delta}\Pi_\tau(\widehat\xi\widehat\xi^t)
                                    +o(1)\qquad(R\to\infty).          \tag{4}
$$
误差在方向上一致。故固定格步的[两个一圈](fixed.md#两个测试)系数恰为以下读数，
$$
 \begin{split}
       \mathscr L_D(s_0\cdot s_{e_1})
                     &=\lambda_J\big(e_1 e_1^t-I/3\big),\\
       \mathscr L_F(s_0\cdot s_{e_1+e_2})
                     &=\tfrac12\lambda_{F_{12}} A_F .
 \end{split}                                                        \tag{5}
$$
(4) 使左端两条射线上的相应数值在足够远处严格为正。本页未证明 (5) 两个最近读数也严格为正。

## 立方投影及极限

任取 $F$，先平均内部 $O(2)$。仍用 $F$ 表示结果。用固定单位极化 $A_0\in V_\tau$，取 $v$ 为反足定标的整向量。$A_0$ 可取[原来的极化](fixed.md#两个测试)除以其范数。定义
$$
         H_A(F)=\frac{d_\tau}{|\mathcal G|}
          \sum_{g\in\mathcal G} (A_0:g A g^t)\,gF .
$$
对格群作用 $gF$ 的约定是把腿位置依次送到 $gx$。由有限群正交关系，$H_A(F)$ 是 $A_0$ 方向的模板，即用另一极化 $B$ 代替式中的 $A_0$ 时得到关于 $B$ 线性、等变的模板。两型均绝对不可约。对角差型是三坐标上的去常数置换表示，面元剪切型有三个不同的反射字符，由坐标置换传递。于是
$$
        A:\mathscr L_\tau(F)=\lambda_{H_A(F)}
          =\lim_{n\to\infty}\ell_n(H_A(F))/w_\tau(n).                 \tag{6}
$$
这给出内部不变、立方等变和所要求的归一，因为 $H_A(U(B))=(A:B) U(A_0)$。对任一同型模板 $X(B)$ 同理，$\mathscr L_\tau(X(B))=\lambda_X B$。当 $A=A_0$ 时，$H_A=P_{A_0}$ 正是[移动模板的投影](moving.md#移动的磁点对)。

对 (1)，逐个 $g$ 在 (6) 的分子把 $g F$ 换成 $\gamma_{g\Lambda} gF$，因反足两点在 $g\Lambda$ 外，值完全不变。内部平均也与条件核对易。再由[一致消去式 (3)](moving.md#模板的一致比较)取 $t=Kr$，$K$ 固定充分大，得
$$
        |\mathscr L_\tau(F)|\le C\frac{r^3}{w_\tau(r)} m_r(F)
                         \qquad(\operatorname{supp} F\subset Q_r).   \tag{7}
$$
这里用 $N_{Kr}(H_A(F))\le C_K |A|r^3 m_r(F)$，因为内核及自由盒在两群下不变，且 $m_s\le C m_r$ 对 $s\ge r$。小半径也可先增大到一个固定起点，再用有限 Gibbs 密度的比较。由 (7)，泛函只经 $\partial Q_r$ 上的预测起作用，对该层自由边缘的一阶范数连续。这给出边界密度 $D_r$ 及 (3) 的上界，亦得 (2)。

反过来，满足各条件的另一泛函 $\mathscr M$，由 (1) 在 $Q_r$ 的严格内部条件化，再用 (2)，有 $|\mathscr M(F)|\le C r^{3+\eta'} m_r(F)$。对任一固定同型模板 $X$，将它用于 $X(A_0)-\lambda_X U(A_0)$，令 $r\to\infty$ 得零。由于 $\mathscr M(H_A(F))=(A:\mathscr M(F))A_0$，即得唯一性。这里无需预设 $\mathscr M$ 平移不变。

## 共同平移没有应力系数

记 $\iota$ 为中心反演，$\tau_h$ 为格步 $h$ 的平移。将内部平均后的 $F$ 减均值，再取
$$
        F_+=(F+\iota F)/2,\quad F_-=(F-\iota F)/2 .
$$
由[两小盒的半周不变界 (1)](../charge/even.md#两只小盒和完整壳)和[固定格块的空间镜奇界 (2)](../mirror/fixed.md)，对任一坐标轴的远镜面，
$$
               t_l(F_+)\le C_F l^{-2\sigma},\qquad
               t_l(F_-)\le C_F l^{-2-\rho},
                      \qquad \sigma>1/2,\quad\rho>0 .
$$
第二式先把 $F_-$ 按三张坐标反射分为有限个字符，每个至少有一张镜奇。该文的半空间界可对每个字符取远侧最佳单位向量，故控制镜面预测范数本身。

投到 $H_A$ 时反演奇部为零，故
$$
   H_A(\tau_h F-F)=H_A\left(
    \tfrac12(\tau_h+\tau_{-h}-2)F_+
                       +\tfrac12(\tau_h-\tau_{-h})F_-\right).
$$
在距原点 $l$ 的镜面范数中，固定整步的整体平移每差分一次另付 $C_h/l$，另留 $l/2$ 的余量。确实按[正转移的联合谱锥](../../ward/flux/cone.md)，每次差分在谱中只乘 $\exp(\pm h_\parallel E+i h_\perp\cdot p)-1$，其中 $|p|\le C E$，指数增长可由留白吸收。$h_\parallel,h_\perp$ 分别表示法向坐标与切向部分。因而右端在任意立方像下的镜面范数是 $O_{F,h}(l^{-3-\rho'})$，$\rho'=\min(2\sigma-1,\rho)>0$。由[单镜传递](../screen/crossbox.md#任意幂的传递)也有同幂的 $m_l$ 界。代 (7) 得所说平移不变。

## 两点与密度下界

对 (4)，将[任意两点的系数 (6)](moving.md#移动的磁点对)用于 $H_{A_0}$。再取 $\xi$ 的立方像得到一组张成方向。因为 $|\xi|/R\to1$，即得矩阵式。(5) 中第一式先用 $e_1$ 的稳定子，再与 $e_2$ 处相减。第二式的两个对角键可平移到零，按翻转一个坐标时的变号相减即得。

取单位方向 $A\in V_\tau$，选两个固定小球严格在单位盒内且互离，任意两点的相对单位向量 $d$ 都满足 $A:dd^t>c>0$。在 $Q_r$ 中以这两球放大 $r$ 后的格点各取一枚自旋，作点积，再在两球中取平均并乘 $z_r^2$，得 $F_r$。由[移动点对的一致式](moving.md#移动的磁点对)，
$$
      \int F_r\, (A:D_r)\,d\nu_r\ge c' r^3/w_\tau(r)
$$
对足够大 $r$ 成立。另有 $\int F_r^2\,d\nu_r\le C$，因为两枚归一磁窗在自由盒的四阶矩由同色 Wick 和全格二点控制。故 $A:D_r$ 的二阶范数也至少为此阶。和 (3) 的上确界界合用即得其一阶范数下界。

由 (1) 还可写出无限组离散恒等式。对有限支撑的整数荷 $k$ 令 $L(k)=\mathscr L_\tau(\cos\sum_j k_j\theta_j)$，$\delta_x$ 为一枚点荷，则
$$
         k_x L(k)=\frac{\beta_\chi}{2}\sum_{y\sim x}
               \left(L(k-\delta_x+\delta_y)-L(k+\delta_x-\delta_y)\right).
$$
确实在单点条件核中对正弦作角分部积分。这给定标后的实格点量，不需在有号泛函上假设概率正性。
