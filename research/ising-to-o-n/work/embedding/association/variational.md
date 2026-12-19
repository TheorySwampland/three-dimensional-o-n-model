# 稀疏独立缺陷的淬火压强变分式

固定三维最近邻 $O(N)$ 球面铁磁，$N=3,4$，$0<\beta<\infty$，零场未改动系统的压强为 $p_0$。令 $X_i=e\cdot s_i$。取[有限铁磁改动](../defect.md)的局部权比 $W$，按[周期阵列](../quenched.md)放置互不相交的窗口，每单位体积 $\rho$ 个，位置仅相差平移或空间立方群作用。允许有限多种改动 $W_j$，密度各为 $\rho_j$。所有加减边后仍铁磁，正场只加在原点集，不加在缺陷的新辅助点。各窗独立以概率 $s c_j$ 实施改动，$c_j\ge0$ 固定，$s\downarrow0$。

$\mathcal E$ 表示原系统所有零场平移遍历 Gibbs 态，$m_\nu=|\nu(s_0)|$。每个 $\nu\in\mathcal E$ 都尾平凡且具有空间立方对称，见[尾事件证明](../../continuity/glue.md)。特别地，阵列中的空间反射不改变 $\nu(W_j)$。$P_s(\lambda)$ 为取场 $h=s\lambda$ 后对独立环境平均的每点对数配分函数的热力学极限，$\lambda>0$。

**结论。** 有
$$
 \boxed{\quad
 \lim_{s\downarrow0}\frac{P_s(\lambda)-p_0}{s}
 =\max_{\nu\in\mathcal E}
   \left\{\lambda m_\nu+\sum_j \rho_j c_j\log\nu(W_j)\right\}
 =:\Psi(\lambda).
 \quad}                                                               \tag{1}
$$
$\Psi$ 关于 $\lambda$ 凸、关于 $\lambda^2$ 凹。因而在正轴可微，任意两个实现上式最大值的态有同一磁化长度。若 $0<\lambda_1<\lambda_2$，则
$$
 0\le\Psi'(\lambda_1)\le\Psi'(\lambda_2)
       \le (\lambda_2/\lambda_1)\Psi'(\lambda_1).                         \tag{2}
$$
这里只用实场，不要求四分量的复 Lee–Yang 定理。与[正场延拓](../quenched.md)相比，(1) 在每个正参数给出变分式，未将某一开区间的线性自动延伸到全轴。

## 有限图的微分和局部响应

取边长 $L$ 为周期倍数的偶周期格，体积 $V=L^3$，将对应的量记作 $P_{s,L}$。独立环境为 $\omega$，其自旋律为 $\mu_\omega$。用 $\omega\setminus a$ 表示强制关掉第 $a$ 个改动。直接微分 Bernoulli 权和外场得
$$
 \partial_s P_{s,L}(\lambda)
 =\frac{\lambda}{V}\sum_i \mathbb E_\omega\mu_\omega(X_i)
 +\frac1V\sum_{j}\sum_{a:\,j(a)=j} c_j
       \mathbb E_\omega\log\mu_{\omega\setminus a}(W_a).                 \tag{3}
$$
右边有与体积和 $s$ 无关的绝对上界。热力学极限由固定周期平铺和切边的表面积代价得到。任意固定 $s>0$ 时，条件在任一环境中作全局旋转，原点集上的横向核 $K_\omega(i,j)$ 非负、对称，满足
$$
 h\sum_{j\ \text{原点}} K_\omega(i,j)=\mu_\omega(X_i)\le1 .
$$
由[纵横协方差支配](../../ising-ii/lorentz.md)得
$|\operatorname{Cov}_{\mu_\omega}(X_i,X_j)|\le K_\omega(i,j)$。
故 $P_{s,L}$ 在 $\lambda$ 上凸、在 $\lambda^2$ 上凹，取极限后即得 (2)，证明同[正场方向导数](../../os/vector/trade.md#正场方向没有磁化跳跃)。

令 $T_f=\sum f_i X_i$，$f$ 是原点集上的实权。条件热方差至多为 $h^{-1}\|f\|_2^2$。再有
$$
 \operatorname{Var}_\omega\mu_\omega(T_f)
 \le C s h^{-2}\|f\|_2^2.                                             \tag{4}
$$
确实，改变单个第 $a$ 窗时，由[四分量两窗比较](../../os/vector/energy.md#带辅助点的两窗改动)或[三分量二态比较](../../os/vector/qubit.md#缺陷权及两段路径)，$T_f$ 的期望差绝对值至多为
$$
 C \sum_{x\in S_a}\sum_i K_{\omega\setminus a}(x,i)|f_i|,
$$
其中 $S_a$ 是该窗的原点集。用独立变量方差不等式，右边平方后按 $a$ 求和，每项多乘 $O(s)$。非负读数在 $\omega\setminus a$ 下的平均至多是其在 $\omega$ 下平均的两倍，因为关掉概率至少 $1/2$。故可在同一 $\omega$ 内对各窗求和。窗大小有界且不交，再用对称核 $K_\omega$ 的算子范数至多 $1/h$ 即得 (4)。

## 微观极限的磁化确定性

考察 $s\to0$、$L\to\infty$ 的任一列，取 $L s\to\infty$，固定 $\lambda>0$。令 $b=\lfloor s^{-2/5}\rfloor$。记 $U_{r,x}$ 为以 $x$ 为中心半径 $r$ 的整个自旋平均。由热方差和 (4)，均匀于 $x$，
$$
 \mathbb E_\omega\mu_\omega
       |U_{b,x}-m_{s,L}e|^2\to0,\qquad
 m_{s,L}=V^{-1}\sum_i\mathbb E_\omega\mu_\omega(X_i).
$$
横向均值因对称性为零。热方差和环境方差合计为 $O_\lambda(1/(s b^3))$，平均值与周期均值的差为 $O(1/b)$。

固定 $r$。把已激活的辅助点积分掉，$\mu_\omega$ 相对于原零场周期律的相对熵按环境平均至多是 $C_\lambda sV$，因为每个改动的对数权比有界。用[长波路径的大小块之差](../../os/vector/branch.md#三局部磁化不隐藏分量间方差)同一高斯积分得到
$$
 V^{-1}\sum_x\mathbb E_\omega\mu_\omega
       |U_{r,x}-U_{b,x}|^2\le C/r+C_\lambda s b^2 .
$$
具体地，零场周期律下差平均算子 $T$ 杀死常向量，$\beta^{-1}TL_{\rm lat}^{-1}T^*$ 的迹至多 $CV/r$，算子范数至多 $C b^2$。后一项由乘子界 $C\min(1,b|k|)$，前一项由 $|k|\le1/r$ 上对 $C/|k|^2$ 求和及其余频率用 Parseval 得到。取 $c/b^2$ 为二次式指数参数，再用相对熵不等式即可。对环境平均后的各个固定周期位置同样成立，只多一个与周期有关的常数，因为读数非负。

沿子列设 $m_{s,L}\to m$。在每个固定周期位置取 $\mu_\omega$ 的随机局部律的分布极限。几乎每个样本 $\xi$ 是零场 Gibbs 态且能由非负同轴有限图逼近，因为任一固定内窗遇到缺陷的概率趋零。样本本身平移不变，理由如下。对随机位置再均匀平均一个周期，态分布平移不变。两份条件独立样本的联合律 $\int\xi\otimes\xi$ 即平移不变的两副本 Gibbs 态。由[移动根证明](../../os/vector/root.md#移动根定理)的尾投影论证，态分布几乎处处支在平移不变态上。周期位置只有有限个，故逐位置成立。

以上两式和 $s b^2\to0$ 给 $\int\xi(|U_{r,0}-m e|^2)\le C/r$。由均值遍历定理，几乎每个 $\xi$ 的空间平均磁化在 $L^2$ 中为确定向量 $m e$。用[轴向可逼近态纯性](../../os/vector/branch.md#一轴向有限图极限的纯性)知几乎每个样本均在 $\mathcal E$。此外不同周期位置上的随机态分布相同，因为一个位置的随机态是另一个位置的平移，而它已经平移不变。

## 压强上下界

以 $\mathcal Q$ 表示上述共同的随机态极限。各 $\log\mu_{\omega\setminus a}(W_a)$ 与 $\log\mu_\omega(W_a)$ 的平均差至多为 $O(s)$，而 $\log\xi(W_a)$ 对态有界连续。因此沿任一上述子列，(3) 的极限为
$$
 \int\left(\lambda m_\xi+\sum_j\rho_j c_j\log\xi(W_j)\right)d\mathcal Q(\xi)
 \le \sup_{\nu\in\mathcal E}
 \left(\lambda m_\nu+\sum_j\rho_j c_j\log\nu(W_j)\right).
$$
对给定的 $s\downarrow0$，把 $L$ 取得充分大到使 $Ls\to\infty$ 且 $P_{s,L},P_{0,L}$ 的热力学误差均为 $o(s)$。对 $v\in[0,1]$ 积分在 $vs$ 的导数。每个固定 $v>0$ 都可用刚才的子列上界，(3) 的有界性给 (1) 的上界。

下界正是[孤立改动估计](../quenched.md#孤立改动的下界)，不使用复场。对每个给定纯态 $\nu$ 先整体旋转使其磁化沿 $e$。在半径 $r$ 的邻域内遇另一激活窗的改动可略去，每体积只付 $O(s^2 r^3)$。在余下的孤立盒中删掉正场也只付同样代价。其余相互作用用 $\nu$ 的 Gibbs 核，给定盒外后各孤立盒独立积分，Jensen 使每个激活项给出 $\nu\log\nu(W_j\mid\mathcal F_{Q_r^c})$。先在固定 $r$ 取热力学极限、除以 $s$ 并送 $s\downarrow0$，再送 $r\to\infty$。尾平凡性给 $\log\nu(W_j)$，得到下界。最后由[统一最大相关](../../continuity/maximal.md)，$\mathcal E$ 在局部弱拓扑闭，故紧，最大值取得。也可从上界的积分达到等号时几乎处处的极限得出存在性。

## 可以取的极限方向

令 $W$ 为任一允许的局部改动。对 $\Psi$ 的每一条正轴，(2) 意味着由这些改动选出的最大磁化长度不能跳跃。可把每个 $\rho_j c_j$ 取任意固定非负值，而所有 $W_j$ 的强度和周期在送 $s\downarrow0$ 时必须固定。若一列由这些项给出的函数在 $\mathcal E$ 上一致收敛，允许每项再减去常数，则最大值函数的两种凸凹性仍保留。

例如设 $\gamma>0$。用一条很长的新增边，权比 $W_{x,t}=e^{t s_0\cdot s_x}$，改动系数取 $\gamma/t$。统一有
$$
 \frac\gamma t\log\nu(W_{x,t})=\gamma m_\nu^2+
                O_\gamma(t+|x|_\infty^{-1}).
$$
这里先用有界性作 Taylor 估计，再用最大相关。因此可在 (1) 的变分目标上任意增加 $+\gamma m_\nu^2$，仍对 $\lambda>0$ 保持 (2)。由此得到一个纯实的充分条件。若某组有限改动和非负系数，以及可选的 $\gamma\ge0$，使变分目标在某个 $\lambda>0$ 同时由两种不同磁化长度的纯态最大化，便与 (2) 矛盾。不能把有限改动可区分两态单独当成这一并列最大化条件。
