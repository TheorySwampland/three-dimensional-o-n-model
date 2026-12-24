# 一条普通桥按中间比例分给两块以后与原振幅渐近奇异

**研究推导，待复核。** 在[两种染色](../traceaxis/color.md)间作固定比例的插值。假设 W 和纯牛顿极限，则除了两个端点和维数比以外，每个比例都使振幅表与原表在全变差中完全分开。只在一个固定宏观盒读数就足够。桥上可以在许多处切换颜色，也可逐点给桥选色。以下还把密度写成正核的径向逆变换，并给出一对互补选色的有限图二阶比较。尚未由这些有限图公式排除奇异性。

## 插值及局部结论

取三维最近邻、[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，固定有限整数 $N\ge3$，分成 $d,e\ge1$ 维两块 $A,B$，$\lambda=d/N,\ c=1-\lambda$。假设 W 并取[纯牛顿平台](selector.md)的可积二荷纪录。写 $m_R=R^3 b_R$，在格点上原第一块平方振幅为 $r_i=|P_A s_i|^2$，原边缘律记 $\rho$。

固定非负非零光滑紧支磁窗 $f$，开一条两端磁窗相同的普通桥，除以其总质量。用[实际时间](../traceaxis/active.md#普通链的绝对时间)记 $T_i$ 为该桥在点 $i$ 的时间。平方半径 $1-T$ 的余图重抽自旋，记其第一块的实际平方振幅为 $a_i$。对 $0\le\theta\le1$ 取
$$
                    r_i^\theta=a_i+\theta T_i .
$$
其律记 $\rho_\theta$。给定一个有界开盒 $O$，其内部包含 $f$ 的支撑，记 $I_R=\{i:i/R\in O\}$。

则用事件概率差的上确界记全变差，
$$
 \boxed{\qquad
       \lim_R\liminf_{\mathrm{体积}\to\infty}
          d_{\rm TV}(\rho_\theta|_{I_R},\rho|_{I_R})=1
                   \qquad(\theta\notin\{0,\lambda,1\}).
       \qquad}                                                      \tag{1}
$$
体积先取偶周期。结论对 $\theta$ 在去掉这三点的任一紧集上一致，甚至允许在这份紧集上先任取独立的随机比例再忘掉它。特别可以总取 $d=1,\ \theta=1/2$。两个纯端点都有关于原律的有界各阶密度矩，来自[归还整条桥](../thickness/square.md#一次归还与部分归还)。在 $\theta=\lambda$ 时下面的连续场与原场同律，这里没有比较该点的格点全变差。

## 连续场上的三个根

记 $\alpha>0$ 为[张量与磁场的联合极限](../frequency/residual.md#等式)中的常数。对任一表 $r'$ 在 $O$ 内读
$$
             \mathcal D_R(r')=\frac1{\alpha m_R}
                    \sum_i (r'_i-\lambda)\delta_{i/R}.
$$
在普通桥下，[余图无迹张量 (6)](../thickness/square.md#指定桥以后的无迹张量)及[给定余图全磁场的时间 (6)](../saturation/shift.md#保留全部余图磁场后的低阶时间)给出共同极限
$$
   \mathcal D_R(r^\theta)\ \Longrightarrow\
      D_t=D+tL,\qquad t=\theta-\lambda,\quad
       D=cP_A-\lambda P_B,\qquad
       L=\lim_R\frac1{\alpha m_R}\sum_i T_i\delta_{i/R}.
                                                                    \tag{2}
$$
这里 $P_E=\frac12\sum_{j\in E}{:\Phi_j^2:}$，$\Phi_j$ 是核 $G(x)=1/|x|$ 的独立实高斯场。$D$ 也正是原表的场极限。$L$ 是与这些场独立的参考桥占用除去常数 $\alpha$，局部有限且 $L(O)>0$ 几乎处处。末项因参考桥从 $f$ 支撑内起步、路径连续、时长严格正而成立。这里以及下文只需可数个光滑紧支测试的联合律。

对原场 $D$ 及任意 $\Phi$ 的 Wick 平方线性组合，使用[局部乘积 (2)](../thickness/recovery.md#局部平方)。写近似单位为 $\eta_l$，$C_\eta=\int G(\eta*\eta)$，并记
$$
       U *_l V
        =\frac{l}{2C_\eta}\Big[(\eta_l*U)(\eta_l*V)-c_l(U,V)\Big].
$$
右式里的卷积是通常卷积。$c_l$ 取原来两份 Wick 线性组合平滑后的乘积期望，延拓到 $L$ 时两槽中有 $L$ 就取零。在单一输入场上作检验时，各次的常数按原律所需值固定，和样本无关。极化所引公式，有
$$
 \begin{aligned}
  D *_l D&\longrightarrow E=c^2P_A+\lambda^2P_B,\\
  D *_l E&\longrightarrow c^3P_A-\lambda^3P_B
                                      =(c-\lambda)E+c\lambda D .
 \end{aligned}                                                       \tag{3}
$$

同时有
$$
             P_A *_l L,\ P_B *_l L\longrightarrow0,\qquad
                        L *_l L\longrightarrow L                   \tag{4}
$$
于概率。前两项可先给定 $L$。对任意紧支光滑测试 $v$，平滑平方场的协方差绝对值至多 $C(l+|x-y|)^{-2}$，故条件二阶矩至多
$$
             C_v\int_{O'\times O'}
                 \frac{l^2}{(l+|x-y|)^2}\,L(dx)L(dy)
$$
其中 $O'\Subset O$ 为稍大的紧区。$L$ 无原子，因为参考桥二次占用有局部可积密度，故此界趋零。

为证最后一项，只需一根实高斯场，写 $P={:\Phi^2:}/2$，$L$ 与之独立。$P+L$ 的律正是 $P$ 在 $\Phi(f)^2/G(f,f)$ 倾斜下的律。的确对任意非负光滑紧支势 $v$，
$$
 \frac{\mathbb E[\Phi(f)^2 e^{-P(v)}]}{\mathbb E[e^{-P(v)}]}
    =\langle f,(G^{-1}+v)^{-1}f\rangle
    =G(f,f)\,\mathbb E e^{-L(v)} .
$$
前式由高斯平方的有限秩配方并按 Hilbert–Schmidt 极限，后式由 (2) 所用的参考时间 Laplace 公式。第一式的极限可对 $\sqrt vG\sqrt v$ 作谱截断，配分去掉迹后各固定正剂量的一致可积性由特征值平方可和得到。各窗的联合 Laplace 变换在正象限内有限，故确定律。于是 $(P+L)*_l(P+L)\to P+L$ 依概率，扣去纯 $P$ 和交叉项就得到 (4)。

选择共同确定的 $l_j\downarrow0$ 使上述收敛在可数稠密窗族上几乎处处成立。该族可包括所有所需卷积在可数稠密中心处的测试，故先一轮提取后仍能用于下一轮平滑。用 (3) 第一行的操作记 $S(U)$。由 (4) 同一组收敛事件上对**所有**实 $t$ 同时有
$$
 \begin{aligned}
          S(D_t)&=E+t^2 L,\\
      \lim_j D_t *_{l_j} S(D_t)
           &=(c-\lambda)E+c\lambda D+t^3L .
 \end{aligned}
$$
各次卷积只在窗的固定内距中作。因而 $D_t$ 通过原律的第二轮恒等式，当且仅当
$$
           t(t-c)(t+\lambda)L=0 .
$$
这里余下的测度可以只用 $O$ 内可数个非负测试判定是否为零。结论不涉及把乘积运算假定为一般分布上的结合代数。

这就给原场满测、其余比例零测的同一事件。靠有限个测试的有界连续函数可在两份律的和下以一次范数逼近这份事件的指标。将这些函数用于格点联合收敛就得到 (1)。随机比例版本先在紧集上取弱收敛子列，(2) 保留比例再积分即可。

## 许多次换色

允许用 $a_i+T_i^+$ 代替 $r_i^\theta$，其中 $0\le T_i^+\le T_i$。只要对 $O$ 内每一固定光滑窗 $v$ 有
$$
           \frac1{m_R}\sum_i v(i/R)(T_i^+-\theta T_i)
                                \longrightarrow0
                                   \quad\text{依概率},              \tag{5}
$$
同一证明就给 (1)。例如有以下两种分配。

* 每个位置独立以概率 $\theta$ 选第一块。整条桥在同一位置的所有停留都交给当地选中的块。给定桥以后，(5) 左侧的方差至多 $C_v m_R^{-2}\sum_{i/R\in O}T_i$，因为 $T_i\le1$。用略大光滑窗的占用紧性及 $m_R\to\infty$ 即得。位置选取可以全部忘掉。
* 沿桥的实际时间以速率 $\sigma_R$ 作 Poisson 重新选色，每次及起始时以概率 $\theta$ 选第一块。两时刻 $s,t$ 的第一块指标协方差为 $\theta(1-\theta)e^{-\sigma_R|s-t|}$。因此 (5) 左侧的条件方差至多 $C_v(\sigma_R m_R^2)^{-1}\sum_{i/R\in O} T_i$。只要 $\sigma_R m_R\to\infty$ 就有 (1)，允许速率本身趋零。

## 有限图的密度

现取任意有限零场铁磁图，边强 $J$。在 $q>0$ 的平方半径表上，令
$$
     B_D(q)=Z_D(q)\prod_i \frac{q_i^{D/2-1}}{2^{D/2}\Gamma(D/2)} ,
$$
并在其它位置延拓为零。$Z_D$ 用球面均匀概率测度归一。沿用[普通链 (4)](../traceaxis/active.md#普通链的绝对时间)的规范，裸桥权 $d\nu$ 包含每步 $J_{ij}/2$、每次停留的 Lebesgue 微元以及两端非负窗 $f$，未插余图配分比。记 $V$ 为单位半径图上 $\sqrt2s^1(f)$ 的二次矩。

分配规则允许另外读路径、实际时间及独立随机数，记 $T^-=T-T^+$。则新振幅的密度是
$$
  \frac{d\rho_{\rm new}}{d\rho}(r)=\frac{\mathcal R(r,1-r)}{V},
 \qquad
  \mathcal R(x,y)=\int d\nu\
      \mathbb E_{\rm 分配}
       \frac{B_d(x-T^+)B_e(y-T^-)}{B_d(x)B_e(y)} .
                                                                    \tag{6}
$$
确实用[块配分卷积](../traceaxis/color.md#一份公共的底层测度)，在余图上把第一块平方半径平移 $T^+$，第二块就自动平移 $T^-$。各位置两项都严格为正的条件已蕴含 $T_i<x_i+y_i$。所以裸桥积分可以先不作上界限制。

取 $x,y$ 的双重 Laplace 核 $e^{-(m\cdot x+n\cdot y)/2}$，写
$$
        L_A=\operatorname{diag}m-J,\qquad
        L_B=\operatorname{diag}n-J .
$$
对充分大 $m,n$，$B_d(x)B_e(y)$ 的变换是 $\det(L_A)^{-d/2}\det(L_B)^{-e/2}$。将 (6) 的 $\mathcal R$ 乘上这份径向配分再作变换，并除以这两个行列式幂，得到

* 固定比例分配时的 $2f^{\mathsf T}(\theta L_A+(1-\theta)L_B)^{-1}f$。
* 逐点固定选色表 $h_i\in\{0,1\}$ 时的 $2f^{\mathsf T}(\operatorname{diag}(h_i m_i+(1-h_i)n_i)-J)^{-1}f$。
* 速率 $\sigma$ 重新选色时，置 $u=(\sqrt\theta,\sqrt{1-\theta})^{\mathsf T}$，结果为
  $$
        2(u\otimes f)^{\mathsf T}
        \left[
          \begin{pmatrix}L_A&0\\0&L_B\end{pmatrix}
                    +2\sigma(I-u u^{\mathsf T})\otimes I
        \right]^{-1}(u\otimes f).
  $$

前两式在每次停留积分后直接得到。最后一式中两状态链的生成元经平稳概率平方根作相似变换，为 $\sigma(uu^{\mathsf T}-I)$。在每个位置再加 $-\operatorname{diag}(m_i,n_i)/2$，积分正时间指数得到该位置的逆矩阵。将格步 $J/2$ 插回求和即得。端值 $\theta=0,1$ 可直接计算。速率趋于无穷时，上式在矩阵内压缩到 $u$ 方向，回到固定比例的式子。

总之，(1) 要求这些非负密度在原律下依概率趋零，在各自新律下依概率趋于无穷，哪怕只投影到 $I_R$ 的振幅上。确实两律的重叠就是密度与一的较小者在原律下的积分。特别存在任何固定 $0<p<1$ 的密度 $p$ 次矩正下界就足以排除该分支，因为
$$
     \mathbb E_\rho Z^p
        \le \left(\mathbb E_\rho\min(Z,1)\right)^p
                +\left(\mathbb E_\rho\min(Z,1)\right)^{1-p},
              \qquad Z\ge0,\ \mathbb E_\rho Z=1 .
$$

## 两张互补的逐点选色表

若 $d,e\le2$，用 $Z_h$ 表 (6) 对逐点选色表 $h$ 的归一密度。则在任意有限图
$$
     \boxed{\qquad
       \mathbb E_\rho Z_h Z_{1-h}
          \le \frac{\langle(\sqrt2 s^1(f))^4\rangle}{3 V^2}
          \le1 .
        \qquad}                                                     \tag{7}
$$
事实上 $B_d$ 和 $B_e$ 各自有格条件，由[振幅单调差](../../os/vector/cluster.md#振幅单调差与正链权)中的角配分混偏导及单点因子得到。给定两份裸桥，对同一个块，两份被扣时间 $U,W$ 的空间支撑不交。故
$$
                  B_d(r-U)B_d(r-W)
                       \le B_d(r)B_d(r-U-W)
$$
在两项都非零时由格条件成立，有一项为零时也成立。另一块同样。代入 (6)，乘回原律，再按第一块所扣总量作平移，恰留下指定两条普通桥的质量除以 $V^2$。两端都是 $f$，三种配对等重。末步用[实色磁四矩](../../continuity/real-wick.md)。

当 $\theta=1/2$ 时逐点独立选色表与其补表同律。此时 (7) 控制的是共用这张表并互补选择的乘积，尚不能将两张表改为独立而保留这个上界。对 $N=4$ 若要在两块各至多两轴时使用 (1)，还应取 $\theta\ne1/2$。
