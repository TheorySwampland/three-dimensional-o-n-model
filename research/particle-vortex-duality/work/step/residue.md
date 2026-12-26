# 有符号 Coulomb 能和微观聚集的精确费用

**研究推导，待复核。** 对[微观聚集的上界](../insertion/excess.md#结论)给出相同系数的下界。有界整数荷、固定正物理间距的任意阵列，无需球内的面积增长，也无需非对角的绝对 Coulomb 能有界。关键是先在各自的最近邻尺度截出单点势，再以剩余场的平方和估计短回路。这个方法与[小球绝对荷量的 Dini 条件](atom.md)互补。

## 点阵结论

采用[真实逐点乘子](atom.md#真实配分的逐点乘子)和[一般面积阶荷表的实验](../localcost/limit.md#结论)。每层先取任意无偏正方偶周期热力学聚点，随后 $N,L\to\infty$ 任意联动，$t_N\to t$ 是原 GG 处方的物理质量平方增量。令 $\epsilon=d5^{-N}$、$C=e^2/(4\pi^2)$、$c_N=C\epsilon$。中性整数表 $q=\sum_i n_i\delta_{p_i}$ 只列非零荷，物理位置 $x_i=x(p_i)$，宏观位置 $z_i=x_i/L$，记
$$
       \rho_L=\sum_i b_i\delta_{z_i}\rightharpoonup\rho,\qquad
       b_i=n_i/L^2,\qquad w_i=|b_i|,\qquad \sum_i w_i\le K .
$$
所有 $z_i$ 在同一紧集。$G=G_{\mathbb Z^3}$。原裸配分比 $z_N(q)$ 与真磁通 $Y_L$ 的逐点定标测度为
$$
      \Xi^{\rm pt}_{N,L}
        =\exp\left\{\sum_i\left[
               n_i^2G(0)/(2c_N)+\Delta_{n_i}\log(1/\epsilon)+b[n_i]
                                     \right]\right\}
                         z_N(q)\operatorname{Law}_q(Y_L).
$$
本节取 $|n_i|\le K_0$、$|x_i-x_j|\ge r_*>0$，$K_0,r_*$ 固定。取任一光滑、紧支、非负、径向、积分为一的 $\xi$ 及任意固定物理尺度 $r_0>0$。写 $B_L=\xi_{r_0/L}$，$\xi_r(x)=r^{-3}\xi(x/r)$，
$$
     E_L=\|B_L*(\rho_L-\rho)\|_{\dot H^{-1}}^2,\qquad
     \|f\|_{\dot H^{-1}}=\|\nabla(-\Delta)^{-1}f\|_2 .
$$
若 $\rho\in\dot H^{-1}$，对任意实 Schwartz 一形式 $F$，
$$
 \boxed{\begin{aligned}
      L^{-3}\log \int e^{L^3v(F)}\,d\Xi^{\rm pt}_{N,L}(v)
        ={}&\max_{v\in L^2,\ \operatorname{div}v=\rho}
                \left\{v(F)-\int A(t,v)\right\}
                   -\frac{E_L}{2C}+o(1+E_L) .
 \end{aligned}}                                                       \tag{1}
$$
$A$ 是[原磁密度代价](../convex/constant.md#结论)。当 $E_L\to E<\infty$，未归一测度在强缓增分布拓扑有速度 $L^3$ 的开闭集大偏差，费用为
$$
 \boxed{\qquad
        \mathcal R_{\rho,E}(v)=
         \begin{cases}
                \displaystyle\int A(t,v)+E/(2C),&
                              v\in L^2,\quad\operatorname{div}v=\rho,\\
                +\infty,&\text{其余情形}.
         \end{cases}
 \qquad}                                                              \tag{2}
$$
若 $\rho\in\dot H^{-1}$ 且 $E_L\to\infty$，(1) 左边再除 $E_L$ 的极限是 $-1/(2C)$。若 $\rho\notin\dot H^{-1}$，则 $S_L=\|B_L*\rho_L\|_{\dot H^{-1}}^2\to\infty$，(1) 左边再除 $S_L$ 的极限是 $-1/(2C)$。按自身或任意实窗倾斜归一后的概率律始终服从[整表大偏差](../localcost/limit.md#结论)，即使 $E_L$ 无界也是如此。

特别地，$\rho\in\dot H^{-1}$ 时，逐点定标的单位体积对数质量趋于 $-\min_{\operatorname{div}v=\rho}\int A(t,v)$ 的**充分必要条件**为 $B_L*\rho_L\to\rho$ 强 $\dot H^{-1}$ 收敛。取固定物理尺度的任一上述光滑核判定即可。该判定及 (1)–(2) 也允许对每个给定点表先去格距。


## 可变间距和荷量

先撤去 $K_0,r_*$ 的条件，只留中性、紧支的面积阶总变差和弱收敛。仍合并同一点的荷。设 $d_i=\min_{j\ne i}|p_i-p_j|_\infty$ 为格步距离，空表各和取零。令
$$
 \begin{aligned}
    \tau_L&=\frac1{\epsilon L^3}\sum_i \frac{n_i^2}{d_i},\\
    \Gamma_L&=\frac1{2c_N L^3}\sum_{i\ne j} n_i n_j G(p_i-p_j),\\
    D_L^{\rm sc}
      &=\frac1{L^3}\left[\mathcal D(q)
                 -\sum_i\big(\Delta_{n_i}\log(1/\epsilon)+b[n_i]\big)\right].
 \end{aligned}
$$
$\mathcal D$ 为无限格真实 Coulomb 面决定的[无质量复标量行列式](../lattice/determinant.md#结论)。这里有一致界
$$
 \boxed{\qquad
       \Gamma_L\ge-c_1\tau_L,\qquad
       |D_L^{\rm sc}|\le c_2[1+\log(1+\Gamma_L^++\tau_L)] .
 \qquad}                                                              \tag{3}
$$
若 $\tau_L+\Gamma_L^+$ 有界，沿用[逐点行列式 (2)](atom.md#行列式结论)中的原子、$P(\rho)$ 及 $c$ 的定义，仍有
$$
               D_L^{\rm sc}\longrightarrow
                    \lambda P(\rho)+\sum_{x\in\mathcal A}c(a_x) .      \tag{4}
$$
不要求 $\omega_L$ 满足 Dini 条件。特别地，若还满足 $\max_i w_i\to0$，则 $\rho\in\dot H^{-1}$、$\mathcal A=\varnothing$，在 $\Gamma_L\to\Gamma$ 的任一子列上，真实测度的未归一费用在 $L^2$ 且 $\operatorname{div}v=\rho$ 时为
$$
              \int A(t,v)+\Gamma-\frac{\|\rho\|_{\dot H^{-1}}^2}{2C},
                                                                    \tag{5}
$$
其余场为正无穷。若只取 $\tau_L\to0$，$\max_i w_i\to0$ 自动成立，(5) 的额外常数非负。这些结论也适用于有界整数荷逐渐靠近但 $L$ 乘最小物理间距有正下界的情形，此时 $\tau_L$ 有界。

## 截去每一枚势的内部

在对偶细格使用格步为一的梯度和未加权平方范数。置 $\phi_i=n_iG(\cdot-p_i)$、$u_i=-D\phi_i$、$u=\sum_i u_i$，故 $2\pi\ast^{-1}u$ 是确定实面。取 $d_i\ge d_0$ 的点为大间距点，$d_0$ 是足够大的绝对常数，例如 $10^5$。对它们取 $R_i=\lfloor d_i/100\rfloor$ 和实切口
$$
        \chi_i(z)=\chi((z-p_i)/R_i),\qquad
        \chi=1\ \text{于}\ |x|_\infty\le3,\qquad
        \chi=0\ \text{于}\ |x|_\infty\ge4 .
$$
$\chi$ 固定光滑。其它点令 $R_i=0,\chi_i=0$。取 $\gamma_i=-D(\chi_i\phi_i)$，令 $W=u-\sum_i\gamma_i$。这些 $\gamma_i$ 两两支撑不交，而且对 $j\ne i$，
$$
        (\gamma_i,u_j)=n_j(\chi_i\phi_i)(p_j)=0 .
$$
由此有精确的能量式
$$
 \boxed{\quad
      \frac{\|W\|_2^2}{\epsilon L^3}
           =2C\Gamma_L+\frac1{\epsilon L^3}
                                  \sum_i\|u_i-\gamma_i\|_2^2,
       \qquad \|u_i-\gamma_i\|_2^2\le c_3 n_i^2/d_i .
 \quad}                                                              \tag{6}
$$
后一个界对 $R_i>0$ 用 $G$ 的一次反比、$D G$ 的二次反比和切口一阶差分求和。对 $R_i=0$，用 $d_i<d_0$ 和 $\|u_i\|_2^2=n_i^2G(0)$。由非负性给 (3) 第一式。注意这里没有对不同荷之间的能量取绝对值。若 $S$ 表从 $u$ 中删掉每个 $R_i>0$ 点的半径 $R_i/2$ 内部后所余边集，则
$$
          \sum_{e\in S}|u(e)|^2
                 \le c_4 \epsilon L^3(\Gamma_L^++\tau_L).          \tag{7}
$$
确实 $W$ 已由 (6) 控制，各 $\gamma_i$ 在 $S$ 中的尾平方和仍至多 $c_5 n_i^2/d_i$，并且彼此不交。


## 把短回路限制在闭面盒

继续用[逐根相位损失](atom.md#一对相位的两种界) $b_l(q;z)$、$b_l(i;z)$。将格站同对偶点的距离以两者中心的最大范数计，任一固定格位偏移只改变下述绝对常数。给每个根 $z$ 一份比较相位 $U^0$。若 $z$ 在某个 $R_i>0$ 的半径 $R_i$ 立方内，取第 $i$ 个单极的闭路相位。其余根取一。记实际闭路相位为 $U$，定义
$$
             T_l=\sum_z E_z[\mathbf1_{S_l=z}|U-U^0|^2].
$$
对全部 $l$ 有
$$
          T_l\le c_6\sqrt l\,\epsilon L^3(\Gamma_L^++\tau_L).       \tag{8}
$$

先说明局部平方界。若在一只有整格站面作壁的立方中，一份实面 $F'$ 闭，则把该立方内 $F'$ 沿各站面反射，以二形式变号规则作周期延拓。可先在盒内取实原始势再反射，外差分与折返映射交换，故一份周期内仍为实恰当面。具体是逐轴将长度两倍边长的周期按坐标折到原区间，拉回键和面，正向与折返的符号按定向读取。每枚面至多出现八次。原盒中任一闭路，若相位由 $F'$ 给出，在留盒事件上便可用这个周期实势。将根放大到一整周期，所有闭路仍在无限覆盖格上闭合。按[闭桥面积界](../gauge/coulomb.md#闭游走的充分条件)及其[周期形式](../localcost/gaussian.md#对根求和消去扰动的一次项)，原盒任意根子集中留盒的相位减一平方的期望和至多
$$
                       c_7\sqrt l\sum_{\text{原盒}}|F'|^2 .
$$
这里按起点作有限周期 Fourier 变换，闭步列本身无周期绕行。也可用[反射后的真空回路证明](loop.md#真空回路的二阶界)。

* 在 $R_i>0$ 的根立方，扩大到半径 $2R_i$，壁取相邻的整格站面。$U/U^0$ 对留盒闭路使用 $F'=2\pi\ast^{-1}(u-u_i)=2\pi\ast^{-1}W$。该面在此闭，因为本点已消掉，扩大立方也不含其它点。扩大盒两两不交。上述平方界给总损失至多 $c_8\sqrt l\|W\|_2^2$。
* 其余根的比较相位为一。记 $d(z)$ 为距最近点的距离。当 $d(z)\ge128$，按 $2^k\le d(z)<2^{k+1}$ 分层。每层再以边长 $2^{k-5}$ 的立方铺格，只用碰到该层所选根集的立方，扩大至三倍边长。在各扩大盒中，距任一 $p_i$ 的距离至少为对应根距离的 $3/4$，因此不含任何点，并且全在 (7) 的范围内。每格位只落在有界个扩大盒内，因为该位距最近点须可比于 $2^k$。对留盒闭路用 $F'=2\pi\ast^{-1}u$ 即可，按 (7) 求和有 (8) 的量级。
* 余下 $d(z)<128$ 的外根只可能靠近 $R_i=0$ 的点，每点只花常数，由 $d_i<d_0$、$|n_i|\ge1$，总计可用 $c_9\sqrt l\sum_i n_i^2/d_i$ 控制。

最后对出盒的桥，正反两个自由半程的最大位移尾和另一半的转移上界给每根 $c_{10} l^{-3/2}e^{-cR^2/l}$，$R$ 取到盒壁的距离。内根按 $cR_i$ 计，每点总计至多 $c_{11}e^{-c'R_i^2/l}$。外根按 $c\,d(z)$ 计，将根分给最近点，按 $d(z)\ge R_i$ 的壳相加仍为同一上界，含 $R_i=0$。因为
$$
                e^{-c'R_i^2/l}\le c_{12}\sqrt l/d_i
$$
且各荷的模至少为一，全部出盒损失也被 (8) 支配。证明完成。

令 $t_l=l\epsilon^2/3$、$B=1+\Gamma_L^++\tau_L$。由 (8) 及单点损失之和 $\sum_i A_l(i)\le c_{13}L^3$，
$$
 \boxed{\quad
       \frac1{L^3}\sum_z
         \left|b_l(q;z)-\sum_i b_l(i;z)\right|
              \le c_{14}\min\{1,\ B\sqrt{t_l}+\sqrt B\,t_l^{1/4}\}.
 \quad}                                                              \tag{9}
$$
事实上先比较 $|U-1|^2/2$ 和 $|U^0-1|^2/2$，差的绝对值至多 $|U-U^0|^2/2+|U-U^0||U^0-1|$，交叉项用 Cauchy–Schwarz。补回未用的单点尾时，按[单根平方反比界 (4)](atom.md#一对相位的两种界)，根距大于 $R_i$ 的单点总损失至多 $c_{15}\sqrt l\,n_i^2/d_i$，小间距点也成立。由[任意格局的全长桥界 (3)](../localcost/long.md#任意长度的真实格桥)另有常数上界，遂得 (9)。

把 (9) 用于[单点截止后的恒等式 (9)](atom.md#时间积分和空间扣除)，在 $t_l\le B^{-2}$ 用第二界，$B^{-2}<t_l\le1$ 用常数界，按 $1/l$ 求和只花 $c_{16}(1+\log B)$。$t_l>1$ 时用全表 $c_{17}t_l^{-1/2}$ 界。得到 (3) 的第二式。若 $B$ 有界，(9) 给出短时一致可积性，可以代替该页的 Dini 控制。


## 有界能量时的原子

现在 $B$ 有界。令 $\sigma_i=\epsilon R_i/L$。按 $w_i$ 递减排序并补零，沿任一子列再抽使每个指标的 $b_i,z_i,\sigma_i$ 有极限 $\bar b_i,\bar z_i,\bar\sigma_i$。若 $\bar b_i\ne0$，由
$$
                 \frac{w_i^2}{\epsilon d_i/L}\le\tau_L
$$
有 $\bar\sigma_i>0$，且该点离其它**全部**点有正的宏观间距。因此每个这样的指标给 $\rho$ 的一枚原子 $\bar b_i$，位置互异。需排除由单枚质量趋零的聚集产生额外原子，这一步不能从绝对荷量的弱收敛直接推出。

用宏观分片常量延拓 $u/\epsilon^2,W/\epsilon^2,\gamma_i/\epsilon^2$，分别记为 $V_L,\widetilde W_L,\widetilde\gamma_i$。由[背景的局部收敛](../localcost/background.md#小盒的常场近似)，$V_L\to V=V_\rho$ 在局部强 $L^1$ 成立。由 (6)，$\widetilde W_L$ 在 $L^2(\mathbb R^3)$ 有界。切口和一次反比核给
$$
       \|\widetilde\gamma_i\|_1\le c_{18} w_i\sigma_i,\qquad
                  \sum_i\sigma_i^3\le c_{19}.
$$
第二式因支撑的放大立方不交且宏观支撑有界。故
$$
     \sum_{i>k}\|\widetilde\gamma_i\|_1
        \le c_{20}\left(\sum_{i>k}w_i^{3/2}\right)^{2/3}
                          \le c_{21}(k+1)^{-1/3}.                  \tag{10}
$$
每个 $\bar b_i\ne0$ 的固定指标在强 $L^1$ 下趋于
$$
      \gamma_i^\infty(y)
           =-\nabla_y\left[
                \chi((y-\bar z_i)/\bar\sigma_i)
                   \frac{\bar b_i}{4\pi |y-\bar z_i|}\right].
$$
在离开该点的区域用[格核渐近](../gauge/chart.md#紧支弦的极限)，距点 $\eta$ 内一次和至多 $c_{22}|\bar b_i|\eta+o(1)$，再送 $\eta\downarrow0$。若 $\bar b_i=0$，由一次范数界直接趋零。由 (10) 有
$$
               V=W_\infty+\sum_{\bar b_i\ne0}\gamma_i^\infty,
                            \qquad W_\infty\in L^2 .
$$
逐项散度为 $\bar b_i\delta_{\bar z_i}$ 加一份 $L^1$ 密度，后者的一次范数至多 $c_{23}|\bar b_i|$，按切口的尺度变换即可。因此 $\operatorname{div}W_\infty$ 是有限测度，且没有原子。确实在任意点用半径 $\eta$ 的光滑单位切口检验，梯度二阶范数为 $O(\sqrt\eta)$。由此排除所有额外原子。特别 $\max_i w_i\to0$ 时 $V=W_\infty\in L^2$。

至此[时间积分和空间扣除](atom.md#时间积分和空间扣除)的证明完整适用。原子由上段识别，其余单点的时长积分在每个正时段按 $\sum_{i>k}w_i^{3/2}\le K^{3/2}/\sqrt{k+1}$ 控制，短时尾用 (9)，上端用中性长桥界。因此 (4) 成立，含其所用空间差的绝对可积性。结合[整表费用](../localcost/limit.md#结论)，逐点定标费用在 $\Gamma_L\to\Gamma$ 时加上 $\Gamma+\lambda P(\rho)+\sum c(a_x)$。若 $\max_i w_i\to0$，$P(\rho)=\int|V|^{3/2}$，用 $L^2$ 梯度与无散场正交给 (5)。若 $\tau_L\to0$，因每一 $d_i\le c_{24}L/\epsilon$ 有 $\max_i w_i^2\le c_{24}\tau_L$。此时由 (6) 及 $\widetilde W_L\rightharpoonup V$ 的平方范数下半连续性，$2C\Gamma\ge\|\rho\|_{\dot H^{-1}}^2$。


## 固定物理间距时的换算

回到本页开头 $K_0,r_*$ 的条件。此时 $\tau_L\le c_{25}/L$，且对全部阵列一致有
$$
 \boxed{\quad
        2C\Gamma_L=S_L+O(L^{-1}+\epsilon L^{-1/3}),\qquad
                  S_L=\|B_L*\rho_L\|_{\dot H^{-1}}^2 .
 \quad}                                                              \tag{11}
$$
在 $G(p_i-p_j)$ 上用 $1/(4\pi|p_i-p_j|)+O(|p_i-p_j|^{-2})$。固定物理间距给
$$
       \sum_{j\ne i}|x_i-x_j|^{-2}\le c_{26}(1+k)^{1/3},
$$
$k$ 为点数。按距本点最近的 $k$ 个允许位置作球壳计数即可。故把 $2C\Gamma_L$ 换成 $\sum_{i\ne j} b_i b_j/(4\pi|z_i-z_j|)$ 的误差至多 $c_{27}\epsilon (1+k)^{4/3}/L^3$。两次径向卷积对超出支撑半径之和的 Newton 核不作改变，见[平滑核的比较](../insertion/excess.md#选一份梯度)。每点只有固定个近邻，含自己在内，每对平滑值至多 $c_{28} L$，原非对角值也如此。全部近项只花 $O(k/L^3)$，而 $k=O(L^2)$，给 (11)。

若 $\rho\in\dot H^{-1}$，则
$$
               S_L=\|\rho\|_{\dot H^{-1}}^2+E_L+o(1+E_L).
                                                                    \tag{12}
$$
在 $E_L$ 有界的子列上，$B_L*(\rho_L-\rho)$ 分布趋零，因而弱 $\dot H^{-1}$ 趋零。$B_L*\rho$ 强 $\dot H^{-1}$ 趋于 $\rho$，展开内积即可。若 $E_L\to\infty$，混合项为 $O(\sqrt{E_L})$，仍满足 (12)。若 $\rho\notin\dot H^{-1}$，$S_L$ 的任一有界子列都会给 $\rho$ 一份 $\dot H^{-1}$ 弱极限，矛盾。

对 $E_L$ 趋于有限值的子列，(11)–(12) 和 (5) 给 (2)，并给相同费用的全部实 Schwartz 窗极限。对 $S_L\to\infty$ 的子列，由[真实整表公式](../localcost/limit.md#结论)及 (3)、(11)，有更精确的
$$
          L^{-3}\log\int e^{L^3v(F)}\,d\Xi^{\rm pt}_{N,L}
             =-\frac{S_L}{2C}+O_F(1+\log(1+S_L)).
                                                                    \tag{13}
$$
两种读法穷尽所有子列的进一步极限，得 (1) 及发散结论。对 $\rho\in\dot H^{-1}$，取 $F=0$ 于 (1)，$E_L$ 若不趋零，可取子列使其趋于正数或正无穷，费用必不同。反向由 (1) 直接成立。因 $B_L*\rho\to\rho$ 强 $\dot H^{-1}$ 收敛，所述充分必要条件随之成立。固定 $L$ 先去格距时，原[逐表对角选择](atom.md#真实配分的逐点乘子)保持物理间隔的固定正下界和平滑能的任意精度，故不影响以上结论。$\square$


## 以最近邻距离平滑的等价判定

(1)–(2) 还可用于无固定间距、无固定荷上限的阵列。只要
$$
       \tau_L=\sum_i\frac{w_i^2}{s_i}\longrightarrow0,\qquad
                       s_i=\epsilon d_i/L ,
$$
取任一支在单位最大范数球的光滑概率密度 $\zeta$，令
$$
         \rho_L^\circ=\sum_i b_i\,\zeta_{s_i/4}(\cdot-z_i).
$$
此时 $\rho_L^\circ\rightharpoonup\rho$。若 $\rho\in\dot H^{-1}$，将 (1)–(2) 中的 $E_L$ 全部换成 $\|\rho_L^\circ-\rho\|_{\dot H^{-1}}^2$ 后，结论仍然成立。若 $\rho\notin\dot H^{-1}$，发散结论取 $S_L=\|\rho_L^\circ\|_{\dot H^{-1}}^2$。特别地，单位点的最小物理距离只须远大于 $1/L$，甚至可有更近的少量点，只要上述总和趋零。

证明一条对任意 $\tau_L$ 都可用的比较式，
$$
 \boxed{\qquad
       \left|\|\rho_L^\circ\|_{\dot H^{-1}}
                             -\sqrt{(2C\Gamma_L)^+}\right|
                   \le c_{29}\sqrt{\tau_L}.
 \qquad}                                                              \tag{14}
$$
在 (6) 中 $W$ 是格点梯度。令 $q^\flat$ 是它的散度，取 $W=-D G q^\flat$，于是
$$
       q^\flat=\sum_i q_i^\flat,\qquad
       q_i^\flat=n_i\delta_{p_i}-D^*D(\chi_i\phi_i).
$$
每份总量为 $n_i$。当 $R_i>0$ 时，只支在切口带及相邻一层。该带的 $\phi_i,D\phi_i$ 分别至多 $c_{30}|n_i|/R_i,c_{30}|n_i|/R_i^2$，且 $\phi_i$ 调和，故二阶乘积公式给 $\|q_i^\flat\|_\infty\le c_{31}|n_i|/d_i^3$。$R_i=0$ 时放大固定常数后同样成立。于是 $\|q^\flat\|_2^2\le c_{32}\sum_i n_i^2/d_i^3$，用到了这些支撑不交。

令 $\mathcal R$ 把格点表以每枚质量除以 $L^2$ 后均匀铺在以该点为中心、宏观边长 $\epsilon/L$ 的立方。对任意有限支撑的实表 $y$，有
$$
    \left|\|\mathcal R y\|_{\dot H^{-1}}^2
               -\frac{(y,G y)}{\epsilon L^3}\right|
                        \le \frac{c_{33}}{\epsilon L^3}\|y\|_2^2.
                                                                    \tag{15}
$$
事实上把连续 Fourier 积分折回 $[-\pi,\pi]^3$，记 $P$ 为中心单位立方的指示。去掉共同的尺度因子后，两个乘子是
$$
      \sum_{k\in\mathbb Z^3}
         \frac{|\widehat P(\xi+2\pi k)|^2}{|\xi+2\pi k|^2},
                \qquad
          \left(4\sum_j\sin^2(\xi_j/2)\right)^{-1}.
$$
第一项中 $k=0$ 的部分和第二个乘子之差有界，由原点二阶展开。$k\ne0$ 部分有界，因为在单位立方对 $e^{-i\xi\cdot x}$ 用 Parseval 给 $\sum_k|\widehat P(\xi+2\pi k)|^2=1$。缩回尺度给 (15)。对 $y=q^\flat$ 用 (6)，得 $\|\mathcal R q^\flat\|_{\dot H^{-1}}^2=2C\Gamma_L+O(\tau_L)$。

最后，$\mathcal R q_i^\flat-b_i\zeta_{s_i/4}(\cdot-z_i)$ 是零积分函数，支在以 $z_i$ 为中心、边长 $s_i$ 的立方内，$L^2$ 范数至多 $c_{34}w_i s_i^{-3/2}$。这些立方的内部不交。对任一光滑测试，逐立方减去均值并用 Poincaré 不等式，再用 Cauchy–Schwarz，得到
$$
      \|\mathcal R q^\flat-\rho_L^\circ\|_{\dot H^{-1}}
                   \le c_{35}\left(\sum_i w_i^2/s_i\right)^{1/2}.
$$
与 (15) 合并即为 (14)。

当 $\tau_L\to0$，$\max_i w_i\to0$，且 $\sum_i s_i^3$ 一致有界，故 $\sum_i w_i s_i\to0$。这给出所称的测度弱收敛。在 $S_L$ 有界时，(14) 表明 $2C\Gamma_L=S_L+o(1)$，于是在 (5) 使用与 (12) 相同的弱正交分解即得结论。$S_L\to\infty$ 时，(14) 给 $2C\Gamma_L/S_L\to1$，(3) 的标量项仍为 $o(S_L)$。这里无需用 (13) 的加法误差去控制任意小间距下的 Green 核逐对近似。
