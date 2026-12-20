# 强耦合图与一颗任意强度的外自旋

取[无上界共同低温区](cold-free.md)的连通强图，使用实际边强。固定 $N\ge3$，$n=N-1$，点数有固定上界，$\delta^2$ 为最大有效电阻。另加一个不在图内的单位自旋，按权
$$
           \exp\left(K\,s\cdot\sum_i p_i\sigma_i\right),
          \qquad p_i\ge0,\quad\sum p_i=1,\quad 0<K_-\le K\le K_+<\infty
$$
耦合并积分掉。$p_i$ 可任意接近零。令 $A_N(t)$ 为均匀球面第一坐标的矩母函数，记
$$
     \Phi(\sigma)=\log A_N\left(K\left|\sum_i p_i\sigma_i\right|\right),
       \qquad m_K=(\log A_N)'(K),\qquad m'_K=(\log A_N)''(K).
$$
两者在指定的紧区间上均有严格正下界，后者是单轴场下第一坐标的方差。

以下定理处理附加作用 $\Phi$ 与小修正的和。它还给出[两个强块](cold-pair.md)中使用的有权形式。

## 陈述

取 $p_h=\max_i p_i$。设 $V=\Phi+R$，其中 $R$ 为实的整体正交不变函数，除常数外可写为有限和
$$
    R=\sum_{\varnothing\ne D\subseteq V_{\rm pt}\setminus\{h\}} R_D ,
    \qquad
    \operatorname{supp}_{\rm pt}R_D\subseteq D\cup\{h\},\qquad
    \|R_D\|_{C^k}\le \gamma\prod_{i\in D}p_i .                       \tag{1}
$$
$V_{\rm pt}$ 表示顶点集，$\operatorname{supp}_{\rm pt}$ 表示函数用到的点。对各项作整体正交平均可令每项均正交不变。$k$ 取[小附加作用](cold-tilt.md)中相同的固定阶数。对 $\delta,\gamma$ 只要求各自充分小。将原强图概率乘 $e^V$ 后归一化，记作 $\mu_V$。

取任意接地点 $o$ 和点对 $e$。在同向处，以点积线性组合写出 $V$ 的二阶部分，即
$$
     V(\sigma)=V_*+\sum_{i<j}\lambda_{ij}(C_{ij}-1)
                          +O(\text{球距的四次方}).
$$
这里球距指所有自旋离同一个方向的球距最大值。则
$$
      \lambda_{ij}=K m_K p_i p_j+O(\gamma p_i p_j)\ge0.              \tag{2}
$$
把 $\lambda$ 作为真实加边，所得强度记作 $J^+$，其接地 Green 矩阵为 $G^+$，电势为 $\psi^a=G^+b_a$。以这个增边图取[电势控制量 (2)](cold-free.md#定理)，为避免与 $p_i$ 混淆，将各点的非负解记作 $t_i$，
$$
 t_o=0,\qquad t_i=\max\left\{|\psi_i^e|,\
       \max_{a=xy}\sqrt{J^+_a}\,|\psi_i^a|\max(t_x,t_y)\right\}.
                                                                    \tag{3}
$$
作用图的最大电阻不超过底图的 $\delta^2$。

**结论。** 存在锚定于 $o$ 的二次型上的正线性泛函 $\Lambda$，仅依赖 $e,o$ 及上述模型参数，使
$$
                     c t_i^2\le\Lambda(v_i^2)\le C t_i^2 .          \tag{4}
$$
这里二次型的自变量 $v$ 满足 $v_o=0$，正指对半正定二次型非负。对任一支撑在 $S$ 上的光滑正交不变观测 $F$，$o\in S$，写
$$
 F_*-F(\sigma(x))=\tfrac12\sum_{ij}M^F_{ij}x_i\cdot x_j+O(|x|^4),
 \quad \sigma_i(x)=(\sqrt{1-|x_i|^2},x_i),\qquad
                   Q_F(v)=v^{\mathsf T}M^Fv.
$$
无需假设 $M^F$ 的符号。有
$$
 \boxed{\quad
  \operatorname{Cov}_{\mu_V}(F,C_e)
       =\Lambda(Q_F)
          +O\left((\delta+\gamma)\|F\|_{C^k}
                                     \max_{i\in S}t_i^2\right).
       \quad}                                                       \tag{5}
$$
常数允许依赖 $K_-,K_+$、点数和 $N$。对点积取 $o$ 为其中一端，(4)–(5) 直接给严格符号或恒零判据。更一般地，若 $F$ 除常数外可分解为用到 $\{o\}\cup D$ 的若干项，且每项的 $C^k$ 范数受 $C\min_{i\in D}w_i$ 控制，则各项的误差求和不超过
$$
                C'(\delta+\gamma)\sum_i w_i t_i^2,                  \tag{6}
$$
只要每个点集所用项的个数有固定上界。

## 四次传播核的符号

对于实数列 $u,v$，用
$$
     A=\operatorname{Var}_p u,\qquad B=\operatorname{Var}_p v,\qquad
     C=\operatorname{Cov}_p(u,v),\qquad
     K_v(ij)=\tfrac n2(v_i^2+v_j^2)-v_i v_j .
$$
定义分别为二次型的核
$$
 \begin{aligned}
    \mathcal B(u,v)={}&
        \sum_{a=ij} J_a(u_i-u_j)^2 K_v(a)\\
      &+K m_K\sum_{i<j}p_i p_j(u_i-u_j)^2 K_v(ij)
           +\frac n2(K^2m'_K-Km_K)(AB+2C^2/n).
 \end{aligned}                                                       \tag{7}
$$
其中第一行只用原强度。则
$$
       \mathcal B(u,v)\asymp
                 \sum_{a=ij}J^+_a(u_i-u_j)^2 K_v(a).               \tag{8}
$$
关键是
$$
     S_p=\sum_{i<j}p_i p_j(u_i-u_j)^2 K_v(ij)
                               \ge \tfrac n2 A B+C^2.              \tag{9}
$$
事实上 $K_v(ij)=(v_i-v_j)^2/2+(n-1)(v_i^2+v_j^2)/2$。写 $\widetilde u=u-\mathbb E_pu$，$\widetilde v=v-\mathbb E_pv$，则
$$
 \begin{aligned}
 \sum_{i<j}p_i p_j(u_i-u_j)^2(v_i-v_j)^2
      &=AB+\mathbb E_p(\widetilde u^2\widetilde v^2)+2C^2,\\
 \sum_{i<j}p_i p_j(u_i-u_j)^2(v_i^2+v_j^2)
      &= A\mathbb E_p(v^2)+\mathbb E_p(\widetilde u^2v^2)\ge AB .
 \end{aligned}
$$
由此得 (9)。所以 (7) 第二行在
$\min(Km_K,K^2m'_K) S_p$ 与 $\max(Km_K,K^2m'_K) S_p$ 之间。这证明 (8)，并保留了 $K^2 m'_K$ 的正贡献。

## 泛函构造

把 (7) 写成 $u^{\mathsf T} B(v)u$。对锚定二次型 $Q(v)=v^{\mathsf T}Qv$，记
$$
              (\mathcal T Q)(v)=\operatorname{tr}
                            (B(v)G^+ Q G^+),\qquad
       \Lambda(Q)=\frac n2\sum_{r=0}^{|V_{\rm pt}|-2}
                              (\mathcal T^r Q)(\psi^e).
                                                                    \tag{10}
$$
若只有一点，全部读数恒定。因 $B(v)$ 半正定，$\mathcal T$ 保持半正定序。由 (8)，它在这个序下介于[正传播式 (1)](cold-free.md#定理)所用增边图算子的两个正常数倍之间。反复应用到有限步，后者从 $v_i^2$ 出发的和由[路径下界和上界](cold-free.md#电势与点序)恰与 $t_i^2$ 同阶。于是有 (4)。

## 提取二次部分

对任何光滑正交不变函数，同向二次亏损由消去常数的实对称矩阵给出，可唯一写为点积读数的二次亏损的线性组合，这是取该矩阵的负非对角元。因 (1) 中每个 $R_D$ 只用 $D\cup\{h\}$，它给 $ij$ 的系数至多 $C\gamma p_i p_j$，这里用 $p_h\ge1/|V_{\rm pt}|$。对 $\Phi$，令
$$
      D_p=1-\left|\sum p_i\sigma_i\right|^2
                  =2\sum_{i<j} p_i p_j(1-C_{ij}) .
$$
则
$$
  \Phi=\log A_N(K)-\frac{Km_K}{2}D_p+
          \frac{K^2m'_K-Km_K}{8}D_p^2+O(D_p^3).                     \tag{11}
$$
于是 (2) 成立。作为 $D_p\in[0,1]$ 的函数，右侧中扣去前三项的余函数有一致有界的任意固定阶导数，因为 $A_N$ 是偶整函数，对实参数严格正。

按 (2) 把全部点积项并入 $J^+$。余下三类作用分别是 (11) 的 $D_p^2$ 项、$O(D_p^3)$ 项，以及从 (1) 的各项中扣去其自身同向常数和点积二次部分后的函数。它们可按 $D\cup\{h\}$ 分组，各组范数至多为
$C\prod_{i\in D}p_i$，第三类还多出 $\gamma$。对于前两类，取 $h$ 为参照，将每个 $i\ne h$ 的自旋或保留或替换成 $\sigma_h$，对保留的子集作容斥差分。每个 $i\in D$ 必有一次差分，以两向量之间的线段积分表示。对 $D_p$ 的光滑函数，这使每个不同点 $i$ 给一个 $p_i$ 因子；求额外有限次导数时这些因子保留。可在单位球体的乘积上使用 $D_p=1-|\sum p_i\sigma_i|^2$。同向消失的阶数也在每个分组上保持。因此第一、三类从转角四次开始，第二类从六次开始。

## 带权的切向展开

下面核对[整体分割法](cold-free.md#按分割插值)如何给出 (5)。逐列旋转和高斯部分都取增边图 $J^+$，只需用原 $\delta$ 作上界。按 (3) 排序时，非根点的 $t_i$ 提到至少 $T_*=\max(u,\max_{s\in S}t_s)$，其中 $0<u\le\delta^2$，最后送 $u\downarrow0$。把提升后的量写作 $\bar t_i$，$\bar t_o=0$。对上节任一支撑 $D'=D\cup\{h\}$，记 $w_D=\prod_{i\in D}p_i$。则
$$
       \sqrt{w_D}\,|\psi_l^{ij}|\max_{q\in D'}\bar t_q
                         \le C\bar t_l \qquad (i,j\in D').          \tag{12}
$$
若 $w_D=0$，相应作用已消失。否则取实现最大值的 $q$，将 $ij$ 的传递分为 $iq$ 与 $qj$ 之和。不同两点 $x,y\in D'$ 都有 $w_D\le C p_xp_y\le C'J^+_{xy}$，因而可用 (3) 和提升后的电阻界。相同点对的传递为零。

由 (12) 及[下三角归纳 (7)](cold-free.md#电势与点序)，[小附加作用的差分界 (5)](cold-tilt.md#对逐列旋转法的修改)可对每组使用，只需将该组的 $\tau$ 换成 $w_D$。特别是
$$
     \sqrt{w_D}\,|d_{ij,k} H_{q l}|
            \le C\min(\delta,x_k/x_l),\qquad i,j,q\in D',
                                                                    \tag{13}
$$
也允许后一因子为 $D'$ 内的列差。这里 $H$ 是 $G^+$ 的下三角矩阵，$d_{ij,k}=H_{jk}-H_{ik}$。按[多点末端的展开](cold-tilt.md#多点末端与附加函数)把每组的参照角和相对角分别作有限次 Taylor。每项有至少两个差因子，单差消去保持。按同一规则成对使用 (13)，若两个差中有一个是唯一最高变量，则直接将二者配对，剩余的至少两个因子各有 $O(\delta)$ 界。由于已没有二次项，这里 $w_D$ 不必本身很小。全部附加作用有统一上界；在各分割插值下仍有这样的上界。插值的真实归一化常数有正下界，且各项从四次开始并按 (13) 带两个 $O(\delta)$ 代价，因此高斯矩近似仍有 $O(\delta^2)$ 误差。

由[有限高斯累积量式 (13)](cold-free.md#从真协方差到有限个高斯累积量)，至 $O(\delta T_*^2)$ 精度只须处理四次项。第三类作用在各组还带 $O(\gamma)$，故其全部贡献为 $O(\gamma T_*^2)$。同理在四次的点积项中可把 $\lambda_{ij}$ 替换为 $K m_K p_i p_j$，代价 $O(\gamma T_*^2)$。此处只改变四次项的系数，$G^+$ 不变。若对这些系数差逐边估计，不须在 (11) 型图分部中换底图。它们为 $O(\gamma p_i p_j)$，已能当作上述有权附加项处理。把原图完整的增边四次项按底图的图分部先处理，再按此界估计差即可。

## 四次余项的传递

一个四次项只需保留能被某处分割成独占的低二列、高二列的部分，见[分开四次项](cold-free.md#分开四次项的两个低列与两个高列)。对点积部分，[原二次型计算](cold-free.md#分割后的正二次型)给出 (7) 的所有 $K_v$ 项。现在处理 $D_p^2$。在切向首阶位移 $Y$ 中，$D_p$ 的二次项是 $\operatorname{Var}_p Y$，指各切轴方差之和。故 $D_p^2$ 的四次项为
$(\operatorname{Var}_p Y)^2$。将 $Y$ 写成低侧 $Y^-$ 加高侧 $Y^+$，下、上两侧各二次的部分为
$$
  2\operatorname{Var}_p Y^-\operatorname{Var}_p Y^+
                   +4\left(\sum_i p_i\widetilde Y_i^-
                                      \cdot\widetilde Y_i^+\right)^2 .
$$
低侧共同正交平均把第二项中的平方换为
$n^{-1}\|\sum_i p_i\widetilde Y_i^-(\widetilde Y_i^+)^{\mathsf T}\|_{\rm HS}^2$。
因而对低侧和高侧分别收缩一个实二次型时，该传播核正是 $2AB+4C^2/n$。和[点积的式 (14)](cold-free.md#分割后的正二次型)一样，用 $2n$ 乘这一混合系数，连同 (11) 中的因子就得到 (7) 末项。

具体说，若某个混合项经平均后为
$(2n)^{-1}(\sum L_{ij}Y_i^-\cdot Y_j^-)
(\sum R_{ij}Y_i^+\cdot Y_j^+)$，
则低侧与前一二次式的高斯协方差给
$\operatorname{tr}(L G^+ Q G^+)$ 乘固定归一化，剩下高侧二次式 $R$。由线性性这就是 (10)，因为两个无 $1/2$ 因子的二次式的高斯协方差是 $2n$ 倍矩阵乘积迹。对 $\operatorname{Var}_p^2$ 的这些项也能[去掉列顺序限制](cold-free.md#去掉列顺序限制)。事实上用
$\operatorname{Var}_p Y=\sum_{i<j} p_ip_j |Y_i-Y_j|^2$
展开，所有输入、输出都是同一支撑中的列差。每个系数至多为该支撑相应 $C w_D$，所以任意输入、输出配对都满足 (13)，仍可在顺序违反时多付 $\delta$。与点积部分一起求和即得 (5)。最后令 $u\downarrow0$，完成证明。
