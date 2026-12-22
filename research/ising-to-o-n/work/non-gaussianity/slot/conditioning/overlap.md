# 给定总平方后重抽的两条桥占用互相奇异

**研究推导，待复核。** 取[端窗](endpoint.md)的 W、零余核、牛顿核及 $N\ge3$。两端 $g,h$ 非负、非零、光滑紧支。把单桥测度除以 $G(g,h)$ 成概率。实际总平方是 $\Theta=\sum_i Q_i^*+L$，参考总平方是 $\Theta^\circ=\sum_i Q_i+B$。可以在两边同时保留一份额外资料，由至多 $N-2$ 根固定正交末图磁轴的**全部磁场**组成。令 $\mathcal C$ 表总平方和这份资料，参考侧用相应读数。以下允许不加额外资料。

## 结论

两边 $\mathcal C$ 的律相同，记
$$
          \Lambda=\mathbb E[L\mid\mathcal C]
                      =\mathbb E_{\rm ref}[B\mid\mathcal C]
$$
为共同的条件占用均值。则对任意紧盒 $K$ 及 $0<\epsilon<1/2$，
$$
  \boxed{\qquad
       \mathbb E\int_K\Lambda(dx)\,
             \frac{\Lambda(B(x,\epsilon))}{\epsilon^2}
           \ \le\ C_K (1+\log(1/\epsilon))^{-1/4}.
       \qquad}                                                       \tag{1}
$$
这里 $B(x,\epsilon)$ 仅指欧氏球。另一方面一条路径的占用自乘用同一尺度归一有非零的局部极限，见[局部占用平方](../../nullcone/bridge.md)。于是对于同一份 $\mathcal C$ 条件独立重抽的两条桥，
$$
              \boxed{\quad L^{(1)}\perp L^{(2)},\qquad
                             L^{(1)}\perp\Lambda .\quad}             \tag{2}
$$
每条都可以任取实际或参考条件律。结论指空间占用测度，不排除轨迹相交。特别是不能只靠从 $\mathcal C$ 逐样本重构路径占用，再用它的边缘律求出高阶时间。

## 条件均值相同

无切口时直接按[逐段平方平移](../square.md)保留这些轴。有一枚切口时将两段分配给另两根轴，未用色的整份磁场仍可保留，两个已用轴的平移平方和再加其余平方就是同一个总平方。故对任意切口窗有上述条件均值等式。参考侧从总平方中减去已给定的磁平方，余下就是
$$
             \Xi=B+\sum_{j=1}^{d}\alpha{:X_j^2:}/2 ,
                            \qquad d\ge2 ,
$$
其中所列磁场和 $B$ 共同独立于额外资料。于是求 $\Lambda$ 只需在[参考交换](exchange.md)里用 $\kappa=d/2$，求 $\mathbb E[B\mid\Xi]$。下文证明 (1) 只在参考概率空间进行。该估计本身对参考定义里的任何 $\kappa>0$ 都成立。

## 小球估计

令 $T_\epsilon(x)=\epsilon^{-2}\Lambda(B(x,\epsilon))$。给定 $\Xi$ 时，$T_\epsilon$ 已确定。对每个固定正整数 $a$，
$$
       \mathbb E\int_K B(dx)\, T_\epsilon(x)^a\le C_{K,a}.          \tag{3}
$$
具体取边长 $\epsilon$ 的方格 $Q$，每格用同心三倍格 $3Q$ 放大。左边至多
$\epsilon^{-2a}\sum_{Q\cap K\ne\varnothing}\mathbb E\Lambda(3Q)^{a+1}$。
由条件 Jensen 可换成 $B(3Q)$ 的同阶矩。参考桥的有序时间积分，首末端势有界，内边各用 $\sup_y\int_{3Q}G(y-z)\,dz\le C\epsilon^2$，留下的体积为 $O(\epsilon^3)$，这就得到 (3)。同理
$$
          \sum_{Q\cap K\ne\varnothing}
              \epsilon^{-2}\mathbb E\Lambda(3Q)^2\le C_K .          \tag{4}
$$

写 $W_j,W'_j$ 为[参考交换 (1)](exchange.md#交换式及估计)中 $r_j=4^{-j}$ 的权。用该页 (3) 和上面的 (3)，(1) 左边乘 $c_*$ 后至多是
$$
       C n^{-1/2}
        +\frac1n\sum_{j=n}^{2n-1}
             \mathbb E\sum_{t_\lambda\in J_{r_j}}
                  \int_{\lambda_u\in K}W'_j T_\epsilon(\lambda_u)\,du .
                                                                    \tag{5}
$$
在各反向积分内将 $W'_j$ 截到不超过 $A\ge1$，每一项最多损失 $C A^{-1/2}$。事实上按[交换估计 (2)](exchange.md#交换式及估计)，权为 $W'_j$ 时超出 $A$ 的质量至多 $C/A$。同一权下 $T_\epsilon^2$ 的积分换回正向，再按 $W_j$ 的二阶界及 (3) 的四阶界作 Cauchy，统一有界。这证明所说的损失。

写 $D$ 为反向截断后的空间测度平均，即
$$
       D=\frac1n\sum_{j=n}^{2n-1}\sum_{t_\lambda\in J_{r_j}}
             \int_{\lambda_u\in K}(W'_j\wedge A)\delta_{\lambda_u}\,du .
$$
对 $\sqrt3\epsilon\le r_{2n}$，
$$
             \sum_Q\epsilon^{-2}\mathbb E D(Q)^2
                   \le C\big(A/n + A^2\epsilon/r_{2n}^2\big).         \tag{6}
$$
确实同一枚圈只能出现在一个时长带里，将两权中的一个放大到 $A$，另一个保留 $W'_j$。同格第二点要求在 $\sqrt3\epsilon$ 球内，故按[反向的球内时间界](exchange.md#交换式及估计)只付 $C A\epsilon^2$，对 $n$ 个尺度相加再除以 $n^2\epsilon^2$。不同圈的两权都放大到 $A$。在 $J_r$ 带上全体圈占用的一阶密度为 $\kappa\int_{J_r}p_t(0,0)dt\le C/r$。不同圈的二次和按 Poisson 积分正好给一阶密度的乘积，因此同格和的贡献至多为 (6) 第二项。

最后由 (4)、(6)，
$$
       \mathbb E\int T_\epsilon(x)D(dx)
            \le C\left(\sqrt{A/n}+A\sqrt\epsilon/r_{2n}\right).
$$
代入 (5)，取 $n=\lfloor\log(1/\epsilon)/(10\log4)\rfloor$、$A=\sqrt n$。对足够小 $\epsilon$ 得 (1)，其余用 (3) 即可。

## 互相奇异

取光滑紧支 $v\ge0$，用[局部二次量](../../nullcone/bridge.md)
$$
       B_\epsilon(M,P)
       =\frac{\epsilon}{2\alpha C_\eta}\int v(z)
                (\eta_\epsilon*M)(z)(\eta_\epsilon*P)(z)\,dz
$$
读两份正测度。由 (1) 及条件独立，$B_\epsilon(L^{(1)},L^{(2)})$ 和 $B_\epsilon(L^{(1)},\Lambda)$ 的均值都趋于零。因平滑核有紧支和一致的 $\epsilon^{-3}$ 倍上界，这里只需在 (1) 用稍大的紧盒和常数倍 $\epsilon$。

若两份测度 $L^{(1)},P$ 有共同正部分，置 $C=L^{(1)}\wedge P$，即相对于两者之和取密度的较小者。取 $a=dC/dL^{(1)}$，它是全样本和位置的可测函数，取值于 $[0,1]$，例如用细化方格上的质量比取极限。则
$$
           B_\epsilon(L^{(1)},P)\ge B_\epsilon(C,C)
                   \longrightarrow L^{(1)}(a^2v)\quad
                     \text{（右侧二次量在一次均值下收敛）}.
$$
最后一步由[随样本分配 (3)](../../nullcone/bridge.md#允许随路径分配占用)，允许增加辅助变量，因为该证明只用 $L^{(1)}$ 的边缘和有界乘子逼近。参考桥同样成立，直接按该页的参考积分和球内时间界即可。故 $\mathbb E L^{(1)}(a^2v)=0$，取穷竭窗得到 (2)。

任意对 $\mathcal C$ 作严格正且可积的换权，只要仍按原条件律独立重抽，(2) 都不变。对 $\mathcal C$ 中再加入本条路径上的额外资料则须重新检查，特别是不能在没有一访联合律时把所保留的磁轴数改成 $N-1$。
