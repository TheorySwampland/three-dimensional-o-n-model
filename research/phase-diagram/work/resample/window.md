# 任意固定内窗对实际两点的影响由过窗开迹控制

研究推导，待复核。三维最近邻自由盒或偶周期，等向零场，$N=2,3,4$，边强在给定正紧区间。写 $Q=Q_L=o+[-L,L]^3$，其外一层也在图内且不自交。取 $u,v\notin Q$，允许重合。记
$$
      c(o;u,v)=\mathbb E[X_u X_v-Y_uY_v\mid s_o=e_X],
                 \qquad X\perp Y .
$$
它等于点积二点乘配对开迹命中 $o$ 的概率，见[开迹的不同访问点 (5)](../doubling/share.md#以开迹的不同访问点为权)。在 $u=v$ 时也采用两枚独立外腿的配对定义。对任意两根坐标 $a,b$，
$$
 \boxed{\qquad
 \sup_{\tau\in(S^{N-1})^Q}
  \left|\mathbb E[s_u^a s_v^b\mid s_Q=\tau]
                         -\mathbb E[s_u^a s_v^b]\right|
        \le \exp[C(L+1)^2]\,c(o;u,v) .
       \qquad}                                                       \tag{1}
$$
常数只读 $N$ 和边强上下界。左边为在余图直接加场的连续版本。特别地，任一局部有界 $G(s_Q)$ 与该两点的协方差至多为右侧乘 $\|G\|_\infty$。这一量级能由固定单点的二次测试达到。例如
$$
        \operatorname{Cov}(X_o^2,X_u X_v)
                      =\operatorname{Var}(X_o^2)c(o;u,v).
$$
这是因为给定 $s_o$ 后，$\mathbb E[X_u X_v\mid s_o]$ 为常数加 $c(o;u,v)X_o^2$。下文先给一个只用圆周图的引理，再证明 (1)。

## 任意荷插入下的单位角差

取有限零场铁磁圆周图，$\theta$ 为角，$C(D)=\langle e^{\mathrm i D\cdot\theta}\rangle$，$D$ 为整数荷，$E=u-v$。在荷的加减中用顶点表示相应单位向量。把 $D$ 写成 $p$ 枚正标签和 $p$ 枚负标签之差，允许标签重合。对每枚正标签 $a$，记
$$
                            D_a=D+u+v-2a .
$$
有
$$
 \boxed{\begin{aligned}
  0\le\operatorname{Cov}\big(\cos(E\cdot\theta),\cos(D\cdot\theta)\big)
          &\le \frac p2\sum_{a\in D^+} C(D_a),\\
 \left|\langle \sin(E\cdot\theta)\sin(D\cdot\theta)\rangle\right|
          &\le \frac12\sum_{a\in D^+} C(D_a).
 \end{aligned}}                                                      \tag{2}
$$
第一行在 $p=1$ 给出[两键能量界 (1)](../../../ising-to-o-n/work/embedding/energy.md#精确比较)的对应分配。另有
$$
           C(D_a)\le\sum_{b\ne d\text{ 为 }D_a\text{ 的负标签}}
                                   C(u+v-b-d),                       \tag{3}
$$
右端按有序标签对求和。这里 $a$ 改为负标签，$u,v$ 两枚新正标签保留，不能先在同一点约掉异号标签。

对无向重数表 $m$，将每条边的全部副本编号。记 $n_S$ 为这些副本上散度 $S$ 的定向数，$w_m=\prod_e(J_e/2)^{m_e}/m_e!$，$Z$ 是无荷配分。由[两列定向的计数](../neutrality/euler.md#两套方向)或直接对两份角度用和差变量，
$$
 \sum_m w_m n_S = Z C(S),\qquad
 \sum_m w_m n_S^2=Z^2 C(S),\qquad
 \sum_m w_m n_{D+E} n_{D-E}=Z^2 C(D) C(E).
$$
后两式在两份有向 Taylor 图合并后保留第一份方向，第二列只反转第二份的方向。余弦协方差乘 $2 Z^2$ 因而就是
$\sum_m w_m(n_{D+E}-n_{D-E})^2$。

逐表有
$$
              |n_{D+E}-n_{D-E}|\le \sum_{a\in D^+} n_{D_a}.
$$
确实，对任一许可方向，在各点加入带号的外标签，正标签供应一条出边，负标签接收一条入边。各点均匀选择入出双射，包含外标签。每张带配对的表权为各点半度阶乘的倒数之积，半度含标签。两枚新标签相互接通的部分，将整段反向即在两项间保权双射。若不相接，在 $D+E$ 中，新负标签 $v$ 必接自某枚原正标签 $a$，反向这一段即给 $D_a$。在 $D-E$ 中对新负标签 $u$ 作同一操作。每一侧对固定 $a$ 都是单射，且各处半度不变。故两侧剩余量各自介于零和上述上界之间。平方后用 Cauchy 及第二个计数式，得到 (2) 第一行。用第一个计数式控制 $|C(D+E)-C(D-E)|$ 即得第二行。

对 (3)，在圆周的配对展开中，读出从新正标签 $u,v$ 出发，到负标签 $b,d$ 的两条完整路，包含[各次访问的停留时间](../doubling/occupancy.md#删去不触根的路)。删去两条已读路后，其余标签在削弱半径的余图上给非负且至多一的归一化矩。将其去掉后，同一份已读资料正好出现在只留 $u,v,b,d$ 的图中。沿所有路径及停留时间求和，再对两枚终点标签求和，得 (3)。该证明也适用于任何两枚指定正标签，其余标签总荷只须使整个插入平衡。

## 条件角的场测试

取包含待测坐标 $a,b$ 的二维内平面。若两者相同，任取另一根轴补成平面。记平面半径为 $r_i$，复坐标为 $z_i=r_i e^{\mathrm i\theta_i}$。取任一实向量场 $h_i$，支撑为有限集 $D_0$，$H=\sum_i|h_i|$。给定所有半径后，角图为零场圆周铁磁，与补空间条件独立。记 $\langle\cdot\rangle_r$ 为这张角图的期望，$h_i^\parallel$ 为投影到平面的场。则
$$
 \begin{aligned}
 &\left|\operatorname{Cov}_r\left(s_u^a s_v^b,
               e^{\sum_i h_i^\parallel\cdot s_i}\right)\right|\\
 &\hspace{12mm}\le
       C e^{C H}
        \sum_{i,j\in D_0}
                    \langle z_u z_v\bar z_i\bar z_j\rangle_r .
 \end{aligned}                                                       \tag{4}
$$
将两点写成 $z_u\bar z_v,z_u z_v$ 及其共轭的线性组合。将场指数展开，每阶 $d$ 的每一项为 $d$ 枚带正负号的角标签，另有各自的半径，标量系数绝对值和至多 $H^d/d!$。对 $z_u\bar z_v$ 项只需场标签总荷为零，实部、虚部分别用 (2)，再用 (3)。对 $z_u z_v$ 项，原均值为零，只需场标签总荷为负二，直接对两枚新正标签用 (3) 的删路证明。其余项取共轭即可。被保留的两枚终点标签是不同的原场标签，即使其中有一枚原为正号，半径因子仍保留。因此可将半径还给四个端点，余下的半径都不超过一。标签选择的总损失至多 $C(1+d)^4$，对 $d$ 求和即证 (4)。

## 从内窗到过点权

写 $\nu$ 为切开 $Q$ 全部跨边后的零场律，$D_0$ 为外侧接触点。给定 $s_Q=\tau$ 只须在余图加入 $h_i=\sum_{j\sim i,\ j\in Q}J_{ij}\tau_j$，故 $H\le C(L+1)^2$。与 $\nu$ 比较，条件两点之差为
$$
       \frac{\operatorname{Cov}_\nu(s_u^a s_v^b,e^{\sum h_i\cdot s_i})}
            {\nu e^{\sum h_i\cdot s_i}} .
$$
分母至少为一。分子按平面平方半径表分解。在 $N=2$ 时只有角项。若 $N=3,4$，给定表后补空间指数因子的均值至多为 $e^H$，故角项仍可用 (4)。在径向项中，若 $a\ne b$ 则零场两点的条件均值为零。若 $a=b$，它是第一块的 $F=K_{uv}$，关于 $q_i=r_i^2$ 递增。用[向量场界 (4)](collar.md#任意向量场)及[格路比较 (1)](ribbon.md)，从任一固定 $w\in D_0$ 沿外层长度 $O(L+1)$ 的路到达所有接触点，得到
$$
 \left|\operatorname{Cov}_\nu\left(F,e^{\sum h_i\cdot s_i}\right)\right|
      \le e^{C(L+1)^2}\operatorname{Cov}_\nu(F,q_w).
$$
给定 $s_w$ 的二阶张量为标量阵加 $c_\nu(w;u,v)s_w s_w^{\mathsf T}$，所以
$\operatorname{Cov}_\nu(F,q_w)=c_\nu(w;u,v)\operatorname{Var}(q_w)/2$。
而任意等向图上
$$
       \langle z_u z_v\bar z_w^2\rangle
             =\mathbb E_{\rm Haar}|z_w|^4\, c(w;u,v).
$$

最后，(4) 平均后的各项及上式的四标签矩，均可从切开图移回原图，只付 $e^{C(L+1)^2}$。确实分子展开非负，补边使其不减，配分比只付边界作用。然后只在原图移动两枚负荷。将一枚指定负荷沿邻边移动一步，只损失固定倍数。具体地在带配对的图上加该邻边的一枚副本，用它接续原负荷，在新点接上负标签。新副本的编号选择恰消去 Taylor 阶乘比，且沿标记负荷走回第一步可复原。新点多一份配对，系数是 $1/(N+2n)$，$n$ 为原配对总数。按[固定两荷的星占用 (1)](../doubling/occupancy.md#无场多荷)，$n$ 的均值有统一上界。故 Jensen 给这一步固定正下界。将两枚标签都移到 $o$，只付 $e^{C(L+1)}$。

因此相对于切开图，各 $\tau$ 的差均由 (1) 右侧控制。将其中一份按真实内窗律平均，即得 (1)。内窗的大小可固定而外体积增长；这项比较只改变一个有限区域内的自旋。
