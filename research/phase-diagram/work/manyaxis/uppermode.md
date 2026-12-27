# 去掉前三阶球谐后，全格单点密度的平方误差不再付体积

**研究推导，待复核。** 取有限铁磁各向同性零场图，$N\ge3$，图度数和入射边总强度有固定上界。$\sigma$ 为单球面概率，$\mu$ 为 Gibbs 律，$G_{ij}=\mu(s_i\cdot s_j)$。使用[单点平滑及一根反射轴](single.md#只需邻点的一份奇读数比较)、[多种横向零向量的缩放](../../../ising-to-o-n/work/non-gaussianity/flux/twinword.md#每个中心各取一种零向量)及[点值红外界](../../../ising-to-o-n/work/continuity/maximal.md)。

## 结论

取整数 $2\le d<N$，$P_{\ge d}$ 表示单球面上去掉次数 $0,\ldots,d-1$ 的球谐投影。非负列 $u$ 支于有限位置集 $S$。写
$$
      \rho_d(u)=\|\operatorname{diag}(\sqrt u)
                        (G_{ij}^d)_{ij}\operatorname{diag}(\sqrt u)\|_{\rm op}.
$$
取 $\nu\le e^D\mu$，$D\ge0$。在点 $i$ 按原来的单点条件核重抽一次，所得该点密度相对 $\sigma$ 记 $p_i$，即
$$
         p_i\,d\sigma=\int \mu(ds_i\mid s_{\ne i})\,d\nu(s).
$$
则
$$
 \boxed{\qquad
       \sum_i u_i\|P_{\ge d} p_i\|_2^2
               \le C(1+D)^d\,\rho_d(u).
        \qquad}                                                     \tag{1}
$$
$C$ 只读 $N$ 和图的局部上界。三维最近邻、$m_*(\beta)=0$ 时，等权 $u_i=\mathbf1_S(i)$、$n=|S|$，有
$$
       \rho_2\le C n^{1/3},\qquad \rho_3\le C\log(en),\qquad
                                 \rho_d\le C\quad(d\ge4).
$$
这是按距离求每行的和。全格原态亦有 (1)，因证明只用在单点条件核积分后得到的有限组局部矩。故 $N\ge5$ 时 $d=4$ 的左边允许在**全格**求和。下文会去掉单点重抽，改以相对熵计。

## 高阶反号

先证一个固定系数的高矩界。任给单点函数 $h_i=P_{\ge d}h_i$，$\|h_i\|_2\le1$，令 $F_i=\mu[h_i(s_i)\mid s_{\ne i}]$。则任意实 $\lambda_i$ 和实 $p\ge2$ 有
$$
 \boxed{\qquad
        \left\|\sum_i\lambda_i F_i\right\|_p
             \le C p^{d/2}
                 \left(\sum_{ij}|\lambda_i\lambda_j|G_{ij}^{d}\right)^{1/2}.
       \qquad}                                                      \tag{2}
$$

可以先设所有 $h_i$ 对前 $d$ 根共同坐标轴的每一次单独反射都为奇。说明约化。记 $P$ 为这一奇空间的正交投影，$O$ 为 Haar 正交矩阵，$H=\int O^{-1} P O\,dO$。在次数 $l$ 的球谐空间上 $H$ 为标量，数值为该次数中奇子空间的维数比例，由球谐不可约性和迹即得。对 $l\ge d$ 这比例有只读 $N,d$ 的正下界。具体用次数 $l$ 齐次多项式模 $|s|^2$ 倍低两次多项式计算，单项式基可取第 $N$ 个变量次数至多一。令前 $d$ 个次数为正奇数，再把其余各次数的奇偶都固定，其中第 $N$ 个取 $l-d$ 的奇偶，其余取偶，则至少有
$\binom{\lfloor(l-d)/2\rfloor+N-2}{N-2}$ 枚基向量，而整个维数至多 $C_N(1+l)^{N-2}$。因此
$$
                    h_i=\int O^{-1}P O H^{-1}h_i\,dO
$$
所用函数字面上的二阶范数只多常数。对全部位置用同一个 $O$ 后以 Minkowski 和旋转不变性即完成约化。

给出每点各分量的绝对值。各组符号为独立铁磁 Ising。在所选 $d$ 组的邻点符号上按[一轴平滑](single.md#只需邻点的一份奇读数比较)作 Walsh 展开。每组都是奇大小子集 $B_\alpha$，相应系数模至多为
$$
                      C\prod_{\alpha=1}^d\prod_{j\in B_\alpha}
                                                    J_{ij}|s_j^\alpha| .
$$
因为一个给定实场下的单点条件核对所有场坐标的这批混合导数有一致上界，逐符号作差即可。其余符号可先固定。对偶数 $m$ 个位置 $x_1,\ldots,x_m$，允许重复，得到
$$
    \left|\mu\prod_{a=1}^m F_{x_a}\right|
              \le C^m \mu\prod_{a=1}^m\prod_{\alpha=1}^d s_{x_a}^\alpha.
                                                                    \tag{3}
$$

补充同步提升绝对值的步骤。对每一项先把系数按上述上界取绝对值，取所选各轴的符号条件矩。可以先限制在所涉及的根和邻点处**所有**分量绝对值均至少 $1/(2\sqrt N)$，只多 $C^m$。确实乘回各符号配分后，分子是符号奇偶图的非负和，每个色每条边由 $\cosh$ 及至多一个 $\tanh$ 构成。在所限单点区间内，每个受影响的因子都至少为其全范围上确界的固定倍数，系数上界的显式绝对值也如此。涉及的位置和显式次数均为 $O_N(m)$，每处的绝对值先验区间有固定正质量。这样没有同时增加多个不相容的分量长度。在限制区间上，各色分别用 Griffiths 将奇子集的标签移到根点，移动所需的一份边强由系数中的 $J_{ij}$ 支付。具体对该色所选的全部边，端点奇偶集合是现有标签集与目标根集的对称差，其符号矩至少为所选边上的 $\tanh$ 的乘积。用一次 Griffiths 与现有标签相乘即可。再乘回各根这 $d$ 个绝对值，放开限制，计入 Walsh 选择数得到 (3)。

## 每点 $d$ 枚不同实色的无自环矩

设 $B_{ab}=\mathbf1_{\{a\ne b\}}G_{x_a x_b}$，则
$$
             \mu\prod_{a=1}^{m}\prod_{\alpha=1}^{d}s_{x_a}^\alpha
                             \le C^m(\operatorname{per} B)^{d/2}.
                                                                    \tag{4}
$$
左边的 $a$ 遍历 $1,\ldots,m$。在[实色配对](../../../ising-to-o-n/work/os/vector/cluster.md#振幅单调差与正链权)里，每个端点编号上的 $d$ 枚腿颜色互异，故任何存活的配对都不在同一编号内连边。将该编号上的腿全部换成同一个零向量
$Z_a=X+\mathrm i u_a\cdot V$，其中 $(X,V)$ 是一根固定实轴和其余坐标，$u_a$ 为独立均匀的横向单位向量。每条跨编号边给 $1-u_a\cdot u_b\ge0$。任一无自环配对，这些因子乘积的平均至少为 $e^{-C_N dm}$，因为 $N\ge3$ 时单边对数的一次绝对矩有限，可以对对数和用 Jensen。故只须估统一的 $\mu\prod_a Z_a(x_a)^d$。

按[零向量的二次上界](../../../ising-to-o-n/work/non-gaussianity/flux/twinword.md#每个中心各取一种零向量)，对所有 $r_a>0$，
$$
           \mu\prod_a Z_a(x_a)^d
                 \le (d!)^m \exp(C_N r^\mathsf T B r)
                                                   \prod_a r_a^{-d}.
$$
这是在指数级数保留每个编号 $d$ 次的项。对 $B+\epsilon\mathbf1\mathbf1^\mathsf T$ 作该文[对称缩放](../../../ising-to-o-n/work/non-gaussianity/flux/twinword.md#两次同号给对称缩放)，取得一组 $r$ 使缩放后的行和均为一，而
$\prod_a r_a^{-2}\le e^m \operatorname{per}(B+\epsilon\mathbf1\mathbf1^\mathsf T)$。令 $\epsilon\downarrow0$ 即得 (4)。

现在对 $\operatorname{per} B$ 的至多 $m!$ 份乘积用幂平均，付 $(m!)^{d/2-1}$，随后每份乘积的边权为 $G^{d/2}$。对各位置按 $|\lambda_i|$ 求和，一份置换的每个长度 $b\ge2$ 的圈至多付
$$
              \left(\sum_{ij}|\lambda_i\lambda_j|G_{ij}^d\right)^{b/2}
$$
由对称阵 $(\sqrt{|\lambda_i\lambda_j|}\,G_{ij}^{d/2})_{ij}$ 的 Hilbert–Schmidt 范数即可。计入置换数，(3) 的 $m$ 次方展开取根，得到 (2)。任意 $p$ 向上取偶数即可。

## 低熵事件与真实单点律

在 (2) 取 $e_i=\|P_{\ge d} p_i\|_2$，$h_i=P_{\ge d}p_i/e_i$，零时取零，$\lambda_i=u_i e_i$。则 $\nu F_i=e_i$。用 $\nu\le e^D\mu$ 及 Hölder 取 $p=2+D$，再按 $\rho_d(u)$ 上盖二次型即得 (1)。

特别，$N\ge5$、三维零磁化点。任给 $\nu\le e^D\mu$，存在每点次数至多三的正球面多项式概率密度 $b_i$，在全格有
$$
 \boxed{\qquad
             \sum_i D(\nu_i\Vert b_i\sigma)\le C(1+D)^4 .
        \qquad}                                                      \tag{5}
$$
各 $b_i$ 有统一正下界和上界。确实 $p_i$ 由局部有界相互作用满足 $c_0\le p_i\le C_0$。取 $d=4$，若 $e_i$ 小于充分小的常数，则 $b_i=P_{<4}p_i\ge c_0/2$，因为低阶有限维投影的 Lipschitz 常数有统一上界，若有更低值就会在一片固定小帽中违反二阶误差界。否则取 $b_i=1$。于是总有
$\int(p_i-b_i)^2/b_i\,d\sigma\le C e_i^2$。再用[逐色重抽的熵式 (5)](single.md#先平滑每一个单点)及
$$
           D(\nu_i\Vert b_i\sigma)\le 2D(\nu_i\Vert p_i\sigma)
                                          +\log\int p_i^2/b_i\,d\sigma
$$
即证。无限体积只需对任意有限和使用同一论证。

若 $\nu$ 是指定平面长度表的事件改权，保留平面及其正交补各自的共同旋转，故 $b_i$ 都可以取成
$$
                  b_i(s_i)=1+c_i\left(|\Pi_Ps_i|^2-2/N\right).
$$
对递增事件，若要求 $c_i\ge0$，可将初选的负数改成零。事实上由[单点条件序](characteristic.md#固定一点的所有值)，实际长度平方的均值不减，故这一改动的平方代价可由 $\|\nu_i-p_i\sigma\|_{\rm TV}^2$ 支付，再按上述熵式求和。因而对这样的标签，除了带号已定的一列二阶响应，所有单点形状的剩余改动都只需 $(1+D)^4$ 的熵预算。该结论没有给出联合半径表的乘积逼近。
