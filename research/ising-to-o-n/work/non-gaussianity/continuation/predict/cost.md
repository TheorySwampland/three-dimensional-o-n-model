# 两桥在共同角图上的配分费用和振幅所需的信息

**研究推导，待复核。** 有限有界度零场铁磁球面图，正边强位于固定正紧区间，初始单位半径，固定整数 $N\ge3$。本页给[两条真实桥的远距费用](../energy/cost.md#按两个活动点计费)一个适用于所有这些分量数的版本。比较律改为先抽一张共同的平面振幅表再在上面独立抽两桥。由此分出还需要控制的振幅信息。

## 联合法与比较律

取 $z=s^1+\mathrm i s^2$、非负同窗 $f$，归一 $\langle |z_f|^2\rangle=1$。普通桥用复色单位，物理图单桥律 $\mu$，同图两条指定配对的总质量 $m=1-d\in[1/3,1]$，归一律 $Q$。记 $\rho_q$ 为剩余平方半径 $q$ 上第一平面平方振幅的律，$\rho=\rho_{\mathbf1}$。给定 $a$，取平方半径 $a$ 的零场 XY 图，记方向配分 $Z_2(a)$，相同窗权下未归一单桥测度为 $\mu_a$，质量 $v(a)$，同图指定两桥未归一测度为 $\Pi^a_2$。两份**概率律**为
$$
       dQ^*=m^{-1}d\rho(a)d\Pi^a_2,\qquad
       dP^*=b_0^{-1}d\rho(a)d(\mu_a\otimes\mu_a),\qquad
       b_0=\mathbb E_\rho v^2\in[1,3].
$$
确实 $\int\mu_a d\rho=\mu$，$Q^*$ 忘掉 $a$ 后正是 $Q$，由[两块染色](../../traceaxis/color.md#一份公共的底层测度)把两条桥都分给第一平面。$b_0$ 上界按 $v=\mathbb E[(\sqrt2 s^1_f)^2\mid a]$ 用 Jensen。$P^*$ 的桥边缘一般不同于 $\mu\otimes\mu$。

以 $t,u$ 记两条桥的实际占时表，令
$$
 W_2=\log\frac{Z_2(a-t-u)Z_2(a)}{Z_2(a-t) Z_2(a-u)}
                   \quad(t+u<a).
$$
以 $I_r,J_s$ 记两条桥在时刻 $r,s$ 的位置，$p=p(r,s)$ 为从 $a$ 扣掉两条截至该时刻的前缀后剩下的表。置
$$
 L^2_{ij}=\int\!\!\int\mathbf1_{\{I_r=i,J_s=j\}}
                    \partial_i\partial_j\log Z_2(p)\,dr\,ds
                                  \qquad(i\ne j),
$$
上标 $2$ 指角图维数。对任意分别只读一条桥的报告 $X,Y$ 有
$$
 \boxed{\quad
 I_Q(X;Y)\le\min\{I_{Q^*}(a;X),I_{Q^*}(a;Y)\}
       +\log(b_0/m)+\sum_{i\ne j}\mathbb E_{Q^*}L^2_{ij}.
        \quad}                                                     \tag{1}
$$
事实上角图没有径向幂，故 $dQ^*/dP^*=(b_0/m)\mathbf1_{t+u<a}e^{W_2}$。沿两条前缀积分混合导数，同点项由[单点凹性](../meeting/pressure.md#将正增益定位到不同格点)非正，因此 $W_2\le\sum_{i\ne j}L^2_{ij}$。角图异点导数由余弦 Ginibre 非负。给定 $a$ 后 $P^*$ 是乘积，故 $I_{Q^*}(X;Y\mid a)\le D_{\rm KL}(Q^*\Vert P^*)$，再用互信息链式法则得到 (1)。

## 逐对估计

以下右侧全部读**原物理图**。记
$$
 H_{ij}=\langle z_i z_j\bar z_f^2\rangle,\quad
 A=H_{ii}+H_{ij}+H_{jj},\quad B=\sqrt{H_{ii}H_{jj}},\quad
 K_k=\langle z_i^k\bar z_j^k\rangle .
$$
则
$$
 \boxed{\quad
  \mathbb E_{Q^*}L^2_{ij}\lesssim
          \min\{B^2,\ B^{3/4}A^{3/4} K_2^{7/12} K_3^{1/6}\}.
       \quad}                                                       \tag{2}
$$
这是原[二荷费用 (1)](../energy/cost.md#按两个活动点计费)第二行的幂次。这里无需物理 $N$ 分量图的异点导数有二荷上界。

在角图上写 $r_0=p_i p_j$，$U_k=\langle z_i^k\bar z_j^k\rangle_{2,p}/r_0^k$。有
$$
     0\le\partial_i\partial_j\log Z_2(p)\lesssim U_2\lesssim1 .
$$
对非邻点照[两条边的比较](../../slow/edge.md#一对真实边)即可。该处的两个块在这里各为一维，条件于实轴振幅的两份 Ising 配分之积满足格条件，故同轴边乘积协方差非负，异轴的非正。实标签移动同样适用，见[角图上的导数](../decay/color.md#切成前臂后在当前角图上比较)。邻点的混合导数有一致常数界，由[删去两颗星的幂级数](../scales/surgery.md#对配分增益的限制)。邻点 $U_2\gtrsim1$ 可只留直接边的两枚有向副本，其余各点保留删星真空，配分比有正底。$U_k$ 对任意固定 $k$ 都有一致上界，因为角图有向展开中 $i,j$ 的外腿各至少需 $k$ 枚相接的边半腿，除去 $r_0^k$ 后仍是非负幂级数，把两个端点补满再比较配分即可。

在两条被积停留处分开，先读两条 $f\to i,f\to j$ 的物理前臂，未归一同表测度记为 $\Lambda_{ij}$，$q$ 是从一扣掉这两臂的时间后的表。按染色公式，当前角图表和两臂的测度为
$$
       d\Gamma=d\Lambda_{ij}\,d\rho_q(p),\qquad
       a=p+\mathbf1-q.
$$
于是记 $h=\tfrac12\langle z_i z_j\bar z_f^2\rangle_{2,p}$，后两臂质量恰为 $h$，故
$$
         m\mathbb E_{Q^*} L^2_{ij}\lesssim\int h U_2\, d\Gamma .
$$
只保留 $U_2\lesssim1$ 时，$\int h\,d\Gamma$ 是两条原桥在 $i,j$ 的时间乘积积分，由[两标记 (3)](../energy/cost.md#后两臂的四阶矩)至多 $CB^2$。

另有
$$
       \int h^4/r_0\,d\Gamma\lesssim B^3,\qquad
       \int U_k\,d\Gamma\lesssim A K_k\quad(k=2,3).                \tag{3}
$$
首式按同一[后两臂四阶矩](../energy/cost.md#后两臂的四阶矩)，在给定角图时就保留
$$
      16 h^4\le r_0
            \langle z_i^2 z_j^2\bar z_f^4 |z_f|^4\rangle_{2,p}.
$$
除掉 $r_0$ 再对 $\rho_q$ 平均即回到物理余图，接回两臂后该文的同号偏导比较给 $CB^3$。

为证 (3) 次式，固定 $q$ 和两个端点以外的 $p$。将 $p_i,p_j$ 调到 $q_i,q_j$，其余不变，记新表为 $p'$。有
$$
 U_k(p)\lesssim U_k(p'),\qquad
 U_k(p)\gtrsim U_k(p')\quad
          (p_i/q_i,p_j/q_j\in[1/2,1]).
$$
上界仍由有向边展开。对下界只需在 $p'$ 的有源角图正展开下，两处关联边总次数的均值有一致上界。这里有 $k$ 枚正腿在 $i$ 和 $k$ 枚负腿在 $j$，故直接适用[两颗星放大后的局部重数界](../../replica/through.md#两处剩余半径也可除去)在条件角图上的证明，将两星边强放大两倍即控制该均值。再按 Jensen 即得下界，分子为零时由上界即可。由两块配分式，上述两个比例的联合条件律与两份独立 $\mathrm{Beta}(1,(N-2)/2)$ 相差有界倍数，因为改变两处的两块作用都有界。因此
$$
      \int U_k(p)\,d\rho_q(p)
        \lesssim \int U_k(p) (r_0/(q_iq_j))^k d\rho_q(p)
        =\frac{\langle z_i^k\bar z_j^k\rangle_q}{(q_iq_j)^k}.
$$
此时可用同一文的[直达线带余量 (8)](../../replica/through.md#两处剩余半径也可除去)在物理两臂上积分，证得 (3)。

最后在当前角图使用[角荷幂次 (5)](../response/all.md#两臂以后的二荷矩)，得 $U_2^{5/2}\lesssim r_0^{-1}U_3$。虽有逆幂，仍有
$$
       h U_2\lesssim
         (h^4/r_0)^{1/4} U_2^{7/12} U_3^{1/6} r_0^{1/12} .
$$
右侧前三项的幂次和为一，舍去末项，用 Hölder 和 (3) 即得 (2)。

## 长距离和振幅信息的二择

取[三维临界设定](../shift/README.md#临界设定)和该处所用的充分大有限偶周期图。对任意固定的非负非零光滑紧支体窗按上述单位归一。若 $x<21/19$，则存在 $0<\theta<1$ 使
$$
         \sum_{|i-j|\ge R^\theta} L^2_{ij}
                            \longrightarrow0\quad(Q^*\text{ 概率}).
$$
这由 (2) 重复[整条路径的求和](../energy/cost.md#整条路径上的依概率估计)即可。具体在 $Q_{CR}$ 内取 $36/19<\lambda<3-x$，距离 $l$ 的二进档至多付 $C_C R^{3-3\lambda/2} l^{3-5\lambda/3}$。取 $(3-3\lambda/2)/(5\lambda/3-3)<\theta<1$ 求和，盒外概率由 $Q^*$ 的真实桥边缘与 $Q$ 相同来控制。这里不能推出盒外费用的期望趋零。

另在[快增长子列](../shift/local.md#事件与结论)上令 $E=\mathcal A$，$L=\log(1/h)$ 用该文的分辨率 $h$，$P=\mu\otimes\mu$。有 $Q(E)\ge c$ 且 $P(E)\lesssim h^\gamma$。取 $X,Y$ 为分离盒的两份访问集合，单桥报告律记作 $\mu_X$。定义 $L^2(\mu_X)$ 上的正算子 $J$，核相对于 $\mu_X\otimes\mu_X$ 给出，
$$
 J(x,y)=\int
       \frac{\mu_a(X=x)\mu_a(X=y)}
            {v(a)\mu_X(x)\mu_X(y)}\,d\rho(a).
$$
删去零概率原子，$v=0$ 的贡献按零计。核是非负矩阵，行积分为一，故 $\|J\|_{\rm op}\le1$。对应两桥先按 $v(a)d\rho(a)$ 抽振幅，再各自按 $\mu_a/v(a)$ 独立抽桥。设 $K$ 为两桥**全图**共同点数。有固定 $c_0>0$ 使下列至少一个成立，
$$
 \boxed{\begin{aligned}
   &Q^*(E,\ W_2\ge c_0 K+\gamma L/8)\ge c/2,\\
   &\int_E(J-J_0)\,d(\mu_X\otimes\mu_X)\gtrsim h^{\gamma/4}
      \quad\text{对所有 }\operatorname{rank}J_0\le h^{-\gamma/4},
                        \ \|J_0\|_{\rm op}\le1 .
 \end{aligned}}                                                     \tag{4}
$$
第二项的算子可以是任意有号的实矩阵。若此项成立，去掉 $J$ 的前 $\lfloor h^{-\gamma/4}\rfloor$ 个特征方向后，剩余特征值的平方和仍至少为 $c' h^{-\gamma/2}$，而且在指定事件 $E$ 上有上述正贡献。

为证，给定 $a$ 和两份步列，在 $\mu_a\otimes\mu_a$ 的条件律下可行概率至多 $e^{-c_0 K}$。这是[步列先读 (5)](../meeting/pressure.md#先给定步列)用于平方半径 $a$ 的角图，给定同一点有 $l\ge1$ 份停留后，该点总时间除以 $a_i$ 的条件密度与 $\mathrm{Beta}(l,1)$ 相差有界倍数。由于 $E$ 只读步列，由密度式有
$$
  m Q^*(E,W_2<c_0 K+\gamma L/8)
           \le h^{-\gamma/8}\int(\mu_a\otimes\mu_a)(E)\, d\rho(a).
$$
若第一项失败，右端只保留 $v(a)\le h^{-\gamma/8}$ 时仍有正下界。确实舍去的质量至多
$h^{-\gamma/8}\mathbb E_\rho[v^2\mathbf1_{\{v>h^{-\gamma/8}\}}]=O(h^{\gamma/8})$
由单窗八阶矩和条件 Jensen 即得。因而 $\int_E J\,d(\mu_X\otimes\mu_X)\gtrsim h^{\gamma/4}$。任一所述 $J_0$ 的贡献绝对值至多
$\sqrt{P(E)}\,\|J_0\|_{\rm HS}\lesssim h^{3\gamma/8}$，证得 (4)。对其余核再用 Cauchy 即得平方和下界。

若 $\sum_{i\ne j}\mathbb E_{Q^*} L^2_{ij}=o(L)$，则 (4) 第一项失败，且由 (1) 和 $I_Q(X;Y)\gtrsim L$，任一条桥在分离盒的访问集合与振幅的互信息都至少为 $c'L$。后一个互信息可能包含单条桥与所经格点振幅间的局部依赖。

以上两段分属不同增长区间。尚未把长距费用的小量推广到快增长子列，也未排除共同振幅本身使独立角桥显著增加补偿事件的概率。尤其 (2) 没有给出 $N\ge5$ 时原物理图的径向导数界。
