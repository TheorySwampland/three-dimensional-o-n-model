# 单个尺度上的双向簇判据

**条件推导，待复核。** 同[中面簇判据](criterion.md)的三维 $\beta_\chi$ 自由 XY 与非零全格距磁场极限。标准圆周自旋柱在 $[-R,R]\times[-4R,4R]^2$ 上，两端钉在零角，侧壁自由。令 $T=T_R$ 为两硬端角曲率。在对齐场的真实横向 FK 图中，以两端的横向簇权乘积 $U_A V_A/T$ 抽取一簇 $A$。$Z_R$ 是中面 $S_R=\{0\}\times[-R,R]^2$ 上属于 $A$ 的绝对横向分量平均，除以全格复二点的平方根 $a_R$，见[定义](criterion.md#中面真实横向簇的柱曲率判据)。

以下改进原判据的下界。取任意 $\Delta/D_2<\theta<1/2$。每个 $R\ge1$ 同时有
$$
 \boxed{\qquad
    T_R\ge c,\qquad
    \frac{c}{(1+T_R)\log(2+T_R)}
         \le \mathbb E_{uv}(1\wedge Z_R)
         \le C(1+T_R)^{\theta-1/2}.
    \qquad}                                                         \tag{1}
$$
所以在任意孤立尺度列上，曲率有界等价于存在共同 $\eta>0$ 使 $\Pr_{uv}(Z_R\ge\eta)\ge\eta$。同样，[尾部下密度恒等式](criterion.md#判据)现在只需在各步用 (1)，无需下跌比。两边取对数并加常数后相互控制，故任意指定步集中的对数矩也可双向传递。尚无全格距假设单独推出的统一正下界。

## 中面的一臂单位

记 $w=W_R$ 为盒 $Q_R$ 外全正固定时的中心磁化，$m_x$ 为标准柱磁化。在 $S_R$ 上
$$
                w/3\le m_x\le w,\qquad
                c a_R\le w\le C a_R(1+T)^\theta .                  \tag{2}
$$
下界由[内接立方体 (7)](criterion.md#正的中面质量)，上界先将 $x+Q_R$ 外全钉，得到 $m_x\le w$。再用下界对 $x$ 平均，接[同柱的正交端角 (4)](criterion.md#同一根柱上改进中面一臂)即得 $w$ 的上界。具体对 $S_R$ 的均匀概率用[任意稀疏支撑的磁窗 (2)](../../../ising-to-o-n/work/xy-cft/arm/spread.md#结论)，取 $d=2,q=1/\theta$，沿场积分得对数矩上界 $C t^{1/(1-\theta)}$，再取 $t=(1+T)^{1-\theta}$。因此 (2) 全程保留原半径。由 $T_R\le CR$ 及 $a_R=R^{-\Delta+o(1)}$，$\Delta>1/2$，有 $w\to0$。曲率粗界例如把端角差沿时间轴均摊到各层，二阶导数的方差项非负，裸二次项为 $O(R)$。

选 $s$ 为不超过 $R/100$ 且 $w\le\epsilon_0 a_s$ 的最大二进幂，$\epsilon_0$ 固定充分小。则 $s\to\infty$ 且
$$
                         w\asymp a_s .                              \tag{3}
$$
若下一步被磁化门槛排除，直接用固定倍数比较。若被 $R/100$ 排除，用 $w\ge c a_R$。记 $b_l$ 为全格二荷轴向二点的平方根，$d_l=b_l/a_l^2$，有 $d_s/d_l\le C(l/s)^\alpha$ 于 $1\le l\le s$，这里 $0<\alpha<D_2-2\Delta$ 固定。

## 在同一张平面上点裂

对标准柱中面上的 $x,y$，置 $l=1\vee|x-y|_\infty$。则
$$
         M_{xy}=\langle z_x z_y\rangle_h
                    \le C w^2 d_s/d_l,\qquad 1\le l\le s.           \tag{4}
$$
为避免较早半径的 $W$，先增边到无限横向、仍在原来两端全钉的平板。可从全格加入只依赖时间坐标的场 $t\mathbf1_{\{|x_1|>R\}}$，先在有限场取自由穷竭，再送 $t\to\infty$。对上界方向可先在任意有限横宽恢复普通边、取硬场，后按 Ginibre 送横宽极限。两次单调极限均为上确界。中面磁化 $m$ 平移不变且至多 $w$。对这张平面用[平面二荷 (1)](../../../ising-to-o-n/work/xy-cft/amplitude/planar.md#从一枚真实场腿消去二荷上界的对数)，得 $U=M_{xx}\le C m^2 d_s$，只需中面磁化小量。

现按[平移不变层](../../../ising-to-o-n/work/xy-cft/arm/calibrate.md#一张平移不变层)及[层上净荷 (2)](../../../ising-to-o-n/work/xy-cft/pressure/net.md)的做法，将[点裂的局部比较 (4)](../../../ising-to-o-n/work/xy-cft/amplitude/split.md#一个局部比较)中的辅助盒改成中面内的方块。说明该步为何不需控制别层磁化。记纵场的共同自由端为 $\star$，$G_h$ 为带场复二点。若 $l$ 充分大，取中面内一枚边长可比于 $l$ 的方块 $E_0$，其中点距 $x,y$ 都在 $[2l,8l]$ 内。对 $u=x,y$ 及 $z\in E_0$，写 $W_z^{(u)}=\langle z_u^2\bar z_\star\bar z_z\rangle$。对相距至少 $\rho l$ 的 $z,z'\in E_0$，由同号三角及撤场分离三点下界，
$$
       c_\rho g_l b_l m\le
            W_z^{(u)}G_h(u,z')+W_{z'}^{(u)}G_h(u,z),
                         \qquad g_l=a_l^2 .
$$
因两枚 $G_h$ 均至多 $C g_l+m^2\lesssim g_l$，低于 $c'_\rho m b_l$ 的位置直径至多 $\rho l$。固定充分小的 $\rho$，对 $u=x,y$ 同时保留一批 $E\subset E_0$，$|E|\gtrsim l^2$。对 $z,t\in E$，以 $C(P)$ 表增广图荷矩，普通 Wick 给
$$
      F_{zt}=C(\star+z-u-t)\le C m\,[G_\infty(z,t)+g_l],
            \qquad \sum_{t\in E} F_{zt}\le C' m g_l |E| .
$$
第二式只需平面可和性 $2\Delta<2$，$G_\infty$ 是全格零场复二点。对背景 $\star-u$ 使用所引局部比较的一访、二访及 Cauchy，
$$
   \left(\sum_{z\in E} M_{uz}\right)^2
    \le4U\sum_{z,t\in E} M_{uz} F_{zt}/W_z^{(u)}
    \le C\,\frac{U|E|}{d_l}\sum_{z\in E} M_{uz}.
$$
再将 $M_{xy}m\le M_{xz}m+M_{yz}m$ 在 $E$ 上平均，得 $M_{xy}\le C U/d_l$。有界 $l$ 按同一文献中的邻点换位处理。这些比较可先在有限场全格计算，最后取硬极限。恢复标准柱时 $M$ 只减，得 (4)。

## 窗口中不能没有簇质量

把 $S_R$ 分成边长在 $[\rho_0 s,2\rho_0 s]$ 的近方形格块，$\rho_0>0$ 固定充分小，取整只改常数。对任意一块 $B$，以 $f$ 表均匀概率，$F_A$ 为所抽簇在该块的 $f$ 质量。由 (2)、(4) 及选小 $\rho_0$，有
$$
      K_h(u,f)=K_h(v,f)=m_f/2\ge w/6,\qquad
                     M(f,f)\le w^2/36 .
$$
第一式用中面反射。因而[有限图下界 (6)](criterion.md#一个有限图下界)给
$$
                      T\mathbb E_{uv} F_A^2\ge w^2/72.               \tag{5}
$$
又 $G(f,f)\lesssim a_s^2\lesssim w^2$，其中 $G$ 是本柱撤场单分量二点。若 $T<1$，用[联合矩 (1)](cluster.md#奇次磁矩)和普通实色配对得
$T\mathbb E_{uv} F_A^4\le C \langle X_f^4\rangle_h\le C'w^4$，合用 (5) 和 Cauchy 得 $T\ge c$。

设 $T\ge1$。由[撤场单位上的指数尾 (1)](contact.md#单个窗口)，$G(f,f)\lesssim w^2$ 及 $m_f\le w$，对充分大的固定 $C_0$、所有 $z\ge C_0$，
$$
                 \Pr_{uv}(F_A>zw)\le C T^{-1/2}e^{-c z^2}.
$$
可直接在所引式中取 $t=c'z/w$，固定 $c'>0$ 足够小。取 $L=C_1\sqrt{\log(2+T)}$，$C_1$ 充分大。积分后，(5) 左边在 $F_A>Lw$ 的部分至多为 $w^2/144$。若 $c\le T<1$，由前一段的四次矩，增大 $C_1$ 后同样成立。故
$$
 \begin{aligned}
    \mathbb E_{uv}\min(1,F_A/w)&\ge c/(T L^2),\\
          \mathbb E_{uv}F_A&\ge c w/(T L).
 \end{aligned}                                                      \tag{6}
$$
这里没有按格块数付代价。按每块占 $S_R$ 的比例平均，由 $\min(1,\cdot)$ 的凹性和 $w\gtrsim a_R$，得 (1) 下界，还得
$$
         \mathbb E_{uv} Z_R\ge
                 \frac{c\,W_R/a_R}{T_R\sqrt{\log(2+T_R)}} .
$$
(1) 上界用[同面第一矩](criterion.md#判据)即可。有限个小尺度用正性并入常数。

因此在单个尺度上，指定低阶磁矩的极限或同一根柱上的单臂估计并未给出独立于 $T_R$ 的贯穿簇质量下界。(1) 指明额外需要控制的是哪一项几何概率。
