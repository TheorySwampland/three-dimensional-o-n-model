# 同一张无向图上的净流与双倍移荷

研究推导，待复核。单源极限中的[单位通量](../../../ising-to-o-n/work/xy-threshold/profile.md#单位源和温度预算)可以在双份合计次数上逐表读出。下文用一次双倍移荷替换这个读数。两个读数的差有一个额外的真空二点因子，能估计整张差矩阵的算子范数。这里没有确立角流平方除以普通二点的温度预算。

## 一份有限图

取连通无场 XY 图，每条边 $e$ 选定方向，键强为同一个 $\beta>0$，点名兼记单位荷，$e=ij$ 兼记 $i-j$。写
$$
    C_P=\cos(P\cdot\theta),\qquad S_P=\sin(P\cdot\theta),
    \qquad c(P)=\mu(C_P),\qquad g_e=c(e).
$$
取 $h=x-y$，用下面两个线性泛函及矩阵
$$
 \begin{aligned}
     \mu_h(F)&=\mu(C_h F)/c(h),& B(F)&=\mu_h(F)-\mu(F),&
                 b_P&=B(C_P),\\
     S_{ef}&=\mu(S_e S_f),&
     H_{ef}&=\mu(C_e C_f)-g_e g_f,&
     T_{ef}&=B((C_e-g_e)(C_f-g_f)).
 \end{aligned}
$$
$\mu_h$ 只作线性泛函用。取两份独立的普通有向 Taylor 流，源分别为 $h,0$，保留合计的无向次数表 $k$。每个副本有标号。令 $N_u=N_u(k)$ 计净出量为 $u$ 的定向。取 $k$ 给定后在 $N_h$ 份定向中均匀抽取，记逐边净数的条件均值为 $J_e$，并定义
$$
       D_e=\frac{N_{h+2e}-N_{h-2e}}{N_h},\qquad
       L_e=D_e+\frac{2g_e}{\beta}J_e .
$$
这些量都只读 $k$。逐份有 $\partial J=h$。有以下中心化和二阶矩等式
$$
 \boxed{\begin{aligned}
  \mathbb E L_e&=0,\\
  \tfrac14\mathbb E[L_e L_f]&=
       T_{ef} S_{ef} - B(S_e S_f)H_{ef}
                  +\mathbf1_{e=f}g_e^2 b_e/\beta .
 \end{aligned}}                                                     \tag{1}
$$

为证，按[两列定向](../../../ising-to-o-n/work/switch/identity.md#定向数)用两份物理净流的和与差作两列定向，逐个副本按第一份两列相同、第二份两列相反来填。则 $k$ 的权正比于 $N_h^2\prod_e(\beta/2)^{k_e}/k_e!$，给定后两列独立均匀。凡 $N_{h+2P}>0$，奇度点恰为 $x,y$，它们就在同一分量，故 $N_h>0$。定义
$$
              A_P=N_{h+2P}/N_h,\qquad q(P)=c(h+P)/c(h).
$$
于是对任意中性整数表 $P,Q$，
$$
       \mathbb E[A_P A_Q]=q(P+Q)c(P-Q).
$$
特别 $A_0=1$，$D_e=A_e-A_{-e}$，有
$$
       \tfrac14\mathbb E D_eD_f
         =\mu_h(C_e C_f)S_{ef}-\mu_h(S_e S_f)\mu(C_e C_f).
$$
令 $j_e(P)=\mu(S_e S_P)/c(P)$。乘 $A_P$ 只在第二列改源，则两份物理源为 $h+P,-P$，第一列净数为两份净数之和，故
$$
        \mathbb E[J_e A_P]=\beta q(P)c(P)[j_e(h+P)-j_e(P)] .
$$
这里用了带源物理净流在边 $e$ 的均值为 $\beta j_e$，只需标出一个副本并删去。此外 $q(e)-q(-e)=-2j_e(h)$，得到 $\mathbb E L_e=0$。将上式在 $P=f,-f$ 相减有
$$
      \frac1{2\beta}\mathbb E[J_e D_f]
                    =g_f B(S_eS_f)-b_f S_{ef}.
$$
最后在两列分别读一个净数，条件独立给
$$
    \mathbb E[J_e J_f]
        = \mathbf1_{e=f}\beta b_e-\beta^2 B(S_eS_f).
$$
事实上这就是带源物理净流与无源物理净流的二阶矩之差。同一副本读两次贡献第一项，两个不同副本给负的正弦积。合并四式即得 (1)。其中 $\mu_h(S_e S_f)-\mu(S_e S_f)$ 的系数由减去 $\mu(C_e C_f)$ 变为减去 $H_{ef}$。

还有单个测试的恒等式，记 $b_e(P)=\mu(C_e C_P)/c(P)-g_e$。则
$$
        \tfrac12\mathbb E[L_e A_P]
           =q(P)c(P)[b_e(h+P)j_e(P)-b_e(P)j_e(h+P)] .              \tag{2}
$$
这用 $D_e$ 的两个 Gram 矩阵元和上面的 $\mathbb E[J_e A_P]$ 直接相加。特别当 $h+P$ 和 $P$ 在很远处催生不同通量时，(2) 的行列式仍各保留一项热响应。

## 全格单源

以下假设三维最近邻 XY 有 $\beta_\chi<\beta_c$，取开温带中几乎每个 $\beta$。先取自由图极限再送 $y$ 至无穷，置 $x=0$。凡提到含 $J,D,L$ 的等式与不等式，可只对固定有限组键的二阶矩取极限，以上公式和[一荷秩一](../../../ising-to-o-n/work/xy-threshold/separation.md)保证这些极限存在。无需认定在无限表上再作均匀定向的含义。令 $E_R$ 为 $Q_{2R}\setminus Q_{R-1}$ 内全部边。则
$$
 \boxed{\quad
       \mathbb E\left|\sum_{e\in E_R} t_e L_e\right|^2
               \le C_\beta R^{-3}\log^C(2R)
                                    \sum_{e\in E_R}t_e^2 .
       \quad}                                                       \tag{3}
$$
所以对任意 $\psi$ 在 $Q_R$ 上等于一、在 $Q_{2R}^c$ 上等于零、逐边差至多 $C/R$，只要差支在 $E_R$ 内，就有
$$
    \left\|\sum_e(\psi_i-\psi_j)
          \frac{N_{h-2e}-N_{h+2e}}{N_h}-\frac{2g}{\beta}\right\|_2
                \le C_\beta R^{-1}\log^C(2R),\qquad g=G(e_1).
                                                                    \tag{4}
$$
这里的范数读作上述极限。因 $\partial J=h$ 和普通 $g_e$ 在极限中恒等于 $g$，(4) 由 (3) 立即得到。对 (2) 也能直接用 (3) 及 Bessel 不等式，即所有 $e\in E_R$ 上左端的平方和至多 $C_\beta R^{-3}\log^C(2R)\,\mathbb EA_P^2$。其中二阶矩为 $q(2P)$，$P$ 可随 $R$ 选取但先于送远端固定。

### 两条真键的热响应

先证对所有 $e,f\in E_R$，
$$
       |T_{ef}|+|B(S_e S_f)|\le C_\beta R^{-3}\log^C(2R).
                                                                    \tag{5}
$$
由[逐位置预算](direction.md#结论)已有 $b_e,b_f$ 满足此界。固定 $f$，把其边强改成 $t$，仍用 $e$ 处的热响应。用 $Z(t)$ 表示改后的真空配分，$c_t$ 表示改后的矩。则
$$
     F(t)=\frac{Z(t)^2}{Z(\beta)^2 c(h)}
                         \partial_{J_e} c_t(h)
$$
有非负的 $t$ 次幂系数，这由改强后双角展开中定向差的平方得到，见[同时削弱有限组键](../../../ising-to-o-n/work/xy-threshold/dormant/sprinkle.md)。允许 $f=e$，在该情形取当前实际边强上的导数。在 $t=\beta$ 有
$$
          F(\beta)=b_e,\qquad
          F'(\beta)=T_{ef}-b_e b_f+2g_f b_e .
$$
此外先送自由图再送 $y$ 远去后，$F(2\beta)$ 有与 $e,f$ 无关的常数上界。确实 $Z(2\beta)/Z(\beta)\le e^\beta$，带源项只需在原图插入 $e^{\beta C_f}$ 或 $C_e e^{\beta C_f}$。展开到 $l$ 份 $C_f$ 时，每项归一后只需 $C(l+2)$，因为[跨团腿上界](../../../ising-to-o-n/work/xy-threshold/separation.md#固定局部更改下的短程项)可把 $y$ 的单腿与至多 $l+2$ 枚正腿相接，固定格点平移比趋一。对固定位置和充分远的 $y$ 上述比值至多二，故阶乘分母允许逐项送极限。

对非负系数在 $n=\lceil10\log_2(2R)\rceil$ 截开，有 $\beta F'(\beta)\le n F(\beta)+C n 2^{-n}F(2\beta)$。过极限即得 $|T_{ef}|$ 的上界。由 Ginibre，
$$
         0\le b_{e\pm f}=B(C_e C_f)\mp B(S_e S_f).
$$
因此 $|B(S_e S_f)|\le B(C_e C_f)=T_{ef}+g_e b_f+g_f b_e$，即证 (5)。

### 真空中的两个因子

普通能量矩阵在几乎每个温度满足 $\sup_e\sum_f H_{ef}<\infty$。这是固定 $e$ 处 $g_e$ 的温度导数预算，在有限自由图上积分再对非负项用 Fatou 即可。对 $S$ 有
$$
      0\preceq S\preceq \beta^{-1}\operatorname{diag}(g_e),
         \qquad |S_{ef}|\le C_\beta
                  (1+d)^{-3}\log^C(2+d),\quad d=\operatorname{dist}(e,f).
                                                                    \tag{6}
$$
前者直接由真空物理净流协方差 $\beta\operatorname{diag}(g_e)-\beta^2 S$ 半正定而得。说明后者的插值。把 $e,f$ 各自在边长 $l=\lfloor c d\rfloor$ 的格点立方体独立平移，$c$ 充分小。由[分离解析图](../../../ising-to-o-n/work/ward/flux/chart.md#结论)，以 $d^{-10}$ 的误差作各坐标次数至多 $C\log(2+d)$ 的多项式逼近。只须以两平移的差为变量，确有此种逼近。若 $d$ 充分大，多项式在实立方体的最大模附近，有两个各含至少 $c' d^3/\log^6(2+d)$ 个格点的子块，在其积上符号固定且模至少为最大模的一半，使用多项式 Markov 不等式即可。最大模若超过 $4d^{-10}$，则以这两个子块的指标测试 $S$，由算子界知最大模至多 $C_\beta d^{-3}\log^6(2+d)$。否则已有更好估计。这证明 (6)。

由 (5)、(6) 及 $H$ 的行和，(1) 右端绝对值在 $E_R$ 的行和至多 $C_\beta R^{-3}\log^C(2R)$。矩阵对称，故得到 (3)。

(4) 指定了双倍移荷的归一化差在缓变梯度下要传送多少量及其均方误差。它保留了全部定向，包括合计图上互相异号的贡献。将其替换为某一条实际开迹通过的事件时，目前没有同样的误差估计。
