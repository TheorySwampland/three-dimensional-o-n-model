# 一条热源波与任意两条自旋波

沿用[整个基本盒上的角流余项](inverse.md)，三维最近邻单位球面铁磁，$N\ge2$，有序紧区间 $J$。$h=R^{-2}$，纵向为 $T$。记 $E_v(x)=s_x\cdot s_{x+\mathbf e_v}$，$U_v(q)=\sum_x e^{\mathrm i q\cdot x} E_v(x)$，$Z(k)$ 为自旋某个坐标的 Fourier 和。体量中的每点累积量按[相对位置求和](cascade.md#体量与有限图)定义。以下为研究推导，待复核。

## 结论

取 $q+k+l=0$ 模对偶周期，频率任意。对每个 $\epsilon>0$，有
$$
 \boxed{\qquad
        V^{-1}|\kappa(U_v(q),Z(k),Z(l))|
                             \le C_\epsilon R^{5/2+\epsilon} .
          \qquad}                                                   \tag{1}
$$
这里及下文的每点估计同时适用于体量及 $L\asymp R^{1+\delta}$ 的周期格频率，$V=L^3$，$\delta>0$ 按 $\epsilon$ 选得充分小。横向分量 $Z=Y$ 有更精确的估计，$P(k)=R^2/(1+R|k|)^2$，
$$
    V^{-1}|\kappa(U_v(q),Y(k),Y(l))|
           \le C_\epsilon R^\epsilon\big(
                P(k)+P(l)+R^{1/2}\sqrt{P(k)P(l)}\big).              \tag{2}
$$
在此之前只需要真实温度导数，即 $q=0$。当前允许一个任意位置频率的热扰动。

## 两个频率各自扣去角流中的自旋

$k,l$ 都非零时，用[角流扣除式 (3)](residual.md#两个-ward-恒等式)的 $F(k),F(l)$。需要
$$
      V^{-1}|\kappa(F(k),F(l),U_v(q))|
                                    \le C_\epsilon R^{1/2+\epsilon}. \tag{3}
$$
为此在[整个基本盒的迭代](inverse.md#用本阶的场导数控制显式系数)中取表
$$
       \mathcal J=(F(k),F(l),U_v(q),X_{n_1},\ldots,X_{n_a}),
$$
$X_n$ 一律零动量。说明变化。

* 总动量仍为零。$U_v(q)$ 的任意固定阶矩照[近邻能量矩](heat.md)，按实虚部分开即可。两枚角流的实轴矩各自独立使用[任意波的涨落](wave.md)。额外两枚自旋腿的递推只移去 $X$，仍有三枚标签留到最后。$X$ 的二次显式导数消失，因为两条额外波的动量相反，见[扣除均值的递推](cascade.md#在真实倾斜中始终扣除均值)。
* 插入大块平方后，两组若各有一枚角流，对应的单腿频率由各组总动量确定。对含 $F(k)$ 的组，单腿若为 $Y(k')$ 而 $k'\ne-k$，它还含有 $U_v(q)$。按[一枚角流的估计 (5)](residual.md#一枚角流和一枚自旋)，只须以 $k'$ 倾斜，保留 $U_v(q)$，删去各 $X$ 时频率仍为 $k'$。所以[任意频率的两种界 (2)](inverse.md#用本阶的场导数控制显式系数)同时成立，取 $P(k')$。若组中没有 $U_v(q)$，递推终点是 $F(k),Y(-k)$ 的正交性。含 $F(l)$ 的组同理。两枚角流同组时由反射仍只需纵向二阶矩。
* 求真实场导数时，显式项含 $h\partial_h u(k)$ 或 $h\partial_h u(l)$，其中 $F(k)=J(k)-u(k)Y(k)$。现在[整个基本盒的场导数 (1)](inverse.md#结论)已证得，故 $|h\partial_h u(k)|\le C_b s(k)R^{-b}$，$s(k)^2=4\sum_i\sin^2(k_i/2)$，$b<1$ 任意。与上一条的 $\sqrt{P(k)}$ 相乘一致有界于 $C_b R^{-b}$。
* 对高阶余项积分时保持 $k,l$ 固定。频率插值按[频率比较的细节](residual.md#频率比较的细节)分别对 $k,l$ 作，用 $q=-k-l$，先乘去各自的 $s$。每个变量沿原点附近射线可用同一除法延拓，因为另一枚角流与其无关，$U_v(q)$ 的系数本来光滑。

故同一逐阶迭代给 $|C_h(\mathcal J)|\le C_{r,b}R^{-b}$ 对任意 $b<1$，直接取 $r=3$ 即为 (3)。

## 任意边强下的矩阵恒等式

在固定有限图用真实的近邻边强 $\beta_e$，保留各点相同的 $h>0$。写 $D$ 为从点到正格边的前向差分，$M$ 为点对角阵 $M_{xx}=\mu T_x$，$Q=\operatorname{Cov}(Y,Y)$，$j_e=\beta_e(T_xY_y-Y_xT_y)$，$K=\operatorname{Cov}(Y,j)$，$P_j=\operatorname{Cov}(j,j)$，$\Theta$ 为边对角阵
$$
             \Theta_{ee}=\beta_e\mu(T_xT_y+Y_xY_y).
$$
向量按列，$Q$ 正定，因为任意非零线性和在有正密度的球面乘积律中都非常数。由逐点转动分部，
$$
             K D=M-h Q,\qquad P_j D+h K^{\mathsf T}=\Theta D.
$$
记 $j^\circ=j-K^{\mathsf T}Q^{-1}Y$，则
$$
      \boxed{\quad
      M Q^{-1}M=hM+D^{\mathsf T}
                           [\Theta-\operatorname{Cov}(j^\circ,j^\circ)]D .
             \quad}                                                 \tag{4}
$$
确实 $\operatorname{Cov}(j^\circ,j^\circ)=P_j-K^{\mathsf T}Q^{-1}K$，代入前两式即可。在齐次边模型中，沿归一化的波梯度测量 $j^\circ$ 正好是 $F(k)$，只在这里才用平移不变性。

## 对非齐次边求导

在齐次模型上，沿方向 $v$ 的格边系数增加 $t e^{\mathrm i q\cdot x}$，其余不动。以下的点为 $t=0$ 的导数，复系数按实虚部分别应用。先有
$$
                    \max_x|\dot M_{xx}|+\max_e|\dot\Theta_{ee}|
                                         \le C_\epsilon R^\epsilon .
                                                                  \tag{5}
$$
说明此处只需小幂。由[能量的空间衰减](kernel.md#结论)及[纵向二点界 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/tail.md)，隔开 $E_v(x)$ 和一个 $T$ 的坐标镜面上作反射 Cauchy，得
$$
            |\operatorname{Cov}(E_v(x),T_0)|
                \le C_{\epsilon'}(1+|x|)^{-3+\epsilon'}
                         e^{-c\log^2(2+|x|/R)} .
$$
对接触项内的局部测试，先在固定纵轴的正交群上平均，按[局部微分](local.md#从正场撤回)减掉一份有界系数的 $T$。其余项由[固定窗估计 (4)](kernel.md#固定窗的协方差)绝对可和。以上得到 (5) 于体量，送至有限图按[近远比较](cascade.md#体量与有限图)。纵向尾的常数在有序紧区间内一致，其证明中的二次块逼近、位移尾和转移差分使用同一紧区间上的界。

因 $\operatorname{Cov}(j^\circ,Y)=0$，求导 $\operatorname{Cov}(j^\circ,j^\circ)$ 时，显式的 $K^{\mathsf T}Q^{-1}$ 导数均消失。把导数矩阵用两份归一化的波梯度收缩，概率导数是 (3)，显式的 $\dot j$ 项至多为常数，由[角流的齐次次高斯界 (3)](../../../ising-to-o-n/work/continuity/ordered-current.md#空间谱)及正交投影即可。故 (4) 中的方括号求导后在此两方向上的矩阵元至多 $C_\epsilon R^{1/2+\epsilon}$。频率为零时对应梯度消失，该项不需估计。

在 (4) 求导后左右各乘 $Q$，此时 $M$ 为常数阵。以 $V^{-1/2}e^{\mathrm i k\cdot x},V^{-1/2}e^{\mathrm i l\cdot x}$ 作两侧测试，$\dot Q$ 给出 (2) 左边。$\dot M$ 的三项至多付
$$
       C_\epsilon R^\epsilon [P(k)+P(l)+h P(k)P(l)],
$$
方括号导数则至多付 $C_\epsilon R^{1/2+\epsilon}s(k)s(l)P(k)P(l)$。这便是 (2)。纵向 $Z=T$ 时由[磁窗谱界](bias.md#纵向谱的费用)及[近邻能量矩](heat.md)，两枚纵向读数需更高矩时可直接用[任意权磁窗](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/window.md)于全图，中心化和的四阶范数至多 $C L^2$。于是每点累积量至多 $C V^{-1}\sqrt V L^4=C L^{5/2}$，取 $\delta$ 足够小，得到 (1)。两种分量不同的情况由横向反射为零。
