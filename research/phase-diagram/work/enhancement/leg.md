# 任意有限枚分离磁腿都有同一批随机端点系数

研究推导，待复核。取[两平面温带 (A)](interior.md#结论)及[条件二点分解](factor.md#结论)的 $L_x$。写 $\lambda=\lambda_q$，$E_a$ 为给定整份半径后无场全格自由角期望，$E$ 为真实零场期望。$R$ 为充分大的尺度，$u_R=R^{-3}\sum_{Q_R}G_q$。固定 $k=2l$，$\sigma_j=\pm1$ 且 $\sum\sigma_j=0$，记
$$
              H_a(\mathbf x)=E_a\prod_{j=1}^k P_{x_j}^{(\sigma_j)},
                       \qquad H(\mathbf x)=\lambda H_a(\mathbf x).
$$
这里负号表示共轭。取 $\mathbf x$ 各两两距离在 $[R/B,BR]$，$B>1$ 固定。

## 结论

对几乎每个 $0<q<q_*$，同时对固定的这些参数及 $1\le p<\infty$，
$$
     \boxed{\quad
        \left\|H_a(\mathbf x)-H(\mathbf x)\prod_{j=1}^k L_{x_j}
                         \right\|_{L^p(\lambda)}
                                 \le C R^{-\epsilon/p} u_R^l .
        \quad}                                                      \tag{1}
$$
$\epsilon>0$ 可依赖 $k$。这里使用盒单位，没要求先证明每个半径的 $g_q(R)\asymp u_R$。因此同一磁聚点上，任意固定有限批互离磁腿的格点均值在给定整张环境后，只需逐端乘同一随机函数。还可以将固定表上的乘积不等式转成分离尺度极限的不等式，见下文。

## 移动一枚腿

记 $\ell=\lceil R^{1/1000}\rceil$。为移动正腿 $x$，把其余带号位置写成总量 $-1$ 的荷表 $Q$，取 $z$ 距 $x$ 为 $R/(10B)$ 左右的格点。记 $H_i$ 为把该腿移到 $i$ 的条件读数，$i\in X=x+Q_\ell$。令 $K_{iz}=A^a(i,z)/G_q(i-z)$。由[固定表配对](../../../ising-to-o-n/work/loop/overlap.md#极点以内)及[二点的全部正矩](unit.md#结论)，一致有
$$
                 \|H_i\|_p\lesssim_{k,p,B} u_R^l .
$$
事实上每一对的对应真实二点至多为 $C_B u_R$，用[两点的空间比较](interior.md#空间位置)及有限倍盒和即可。以下写 $\kappa=G_q(x-z)\gtrsim_B R^{-2}$。$z$ 到每一原腿的核至多为 $C_B\kappa$，到 $X$ 中各点的核与 $\kappa$ 之比为 $1+O(R^{-1/2}\log^7 R)$，仍用同一位置比较。

在固定表上，对 $i,j\in X,\ i\sim j$，有
$$
       |H_i A^a(j,z)-H_j A^a(i,z)|^2
            \le 2\operatorname{Cov}_a(P_i\cdot P_j,U_{Q+z})
                                         E_a U_{i+j+Q-z}.           \tag{2}
$$
$U$ 表示按标号保留半径的复词实部。将[圆周行列式](../../../ising-to-o-n/work/infrared/sharpness/charge.md#有限图的行列式界)的两张荷表取成 $i-j,Q+z$，第三张为 $i+j+Q-z$。更直接地，在[混合 Gram 式](cross.md#无序半径对上的复指数)取两份同一张固定角图，普通荷表 $d=i-j,f=Q+z$，反对称的两个和差积分用 Cauchy。双角平方中 $2\sin(d\alpha)\sin(f\alpha)$ 与 $\cos((i+j+Q-z)\alpha)$ 配对得到两种磁词分配之差，后者平方范数是对应的荷矩。最后补入全部半径乘积，得到 (2)。

对平方根取 $\lambda$ 平均并用 Cauchy。第一项至多为真实协方差，由两个条件均值的正关联。$Q+z$ 中全部 $k$ 枚腿互离，故按[中性读数 (1)](budget.md#结论)上界为
$$
        C R^{-3}\log^C R\,\kappa u_R^{l-1}.
$$
这里 $Q+z$ 的全部第一坐标磁腿的矩可按配对估计，每对最多 $C u_R$，含 $z$ 的一对最多为 $C\kappa$。第二因子的平均也是对应的真实磁词，按[最强平面配对](../../../ising-to-o-n/work/phase-diagram/slot.md#二切平面与重复度)至多为 $C\kappa u_R^l$。此处 $i,j$ 有相同的正号，不能彼此配对。因而
$$
              \lambda|H_i K_{jz}-H_j K_{iz}|
                               \le R^{-1/2+o(1)} u_R^l .           \tag{3}
$$
确实除以 $\kappa$ 后第一项是 $C R^{-3/2}\log^C R\,u_R^{l-1/2}$，且 $u_R\gtrsim R^{-2}$。更换实际分母的误差由上面的位移界给出。

沿 $X$ 内至 $x'$ 的坐标路对 $H_i/K_{iz}$ 望远镜。完全按照[短端行列式 (5)](factor.md#移动短端的行列式)的截断，舍去概率 $R^{1/1000-1/64+o(1)}$ 后，沿路的分母都不低于 $R^{-1/32}$，且首尾分母至多 $R^{1/32}$。好部分用 (3)，坏部分用 $H_i/u_R^l,K_{iz}$ 的固定阶矩。得到
$$
                \lambda|H_x K_{x'z}-H_{x'} K_{xz}|
                                         \lesssim R^{-1/200}u_R^l .
$$
由[两端分解 (1)](factor.md#结论)将两个 $K$ 分别换成 $L_{x'}L_z,L_xL_z$，仍有正幂误差。因 $L_z$ 有小阶负矩，可以去掉公共因子而保留一个更小的正幂。具体在 $L_z\ge R^{-\eta}$ 部分多付 $R^\eta$，在其余部分用 $\lambda L_z^{-1/2}<\infty$ 和 Cauchy，取 $\eta$ 小于刚得的误差指数。

现在平均 $x'\in X$。因 $\operatorname{Cov}(L_i,L_j)\lesssim(1+|i-j|)^{-c}$，盒平均 $\bar L_X$ 在二阶中与一只差 $O(R^{-c'})$，$c'>0$。因此
$$
                \lambda\left|H_x-L_x\frac1{|X|}\sum_{i\in X} H_i\right|
                                            \lesssim R^{-c''}u_R^l .
$$
在一阶与 $2p$ 阶间插值就有 $p$ 阶上盖，误差指数可取 $c''/(2p)$。负腿将全部符号反向即可。依次使用每一枚腿的相同结论，把得到的 $L$ 的积用 Hölder，故 (1) 只差确定所有端点均已平均后的条件磁词。

## 全部端点都已平均

令 $T$ 为 $H_a$ 在各自 $x_i+Q_\ell$ 中独立均匀平均后的值，$M=\lambda T\lesssim u_R^l$。则
$$
                        \operatorname{Var}(T)
                                     \le R^{-1/1000+o(1)}u_R^{2l}.
                                                                    \tag{4}
$$
对 $T\lambda/M$ 与 $\lambda$ 耦合，先只计 $D=x_1+Q_{\lceil R^A\rceil}$ 内改动数。$M$ 乘期望改动数至多为
$C\sum_{i\in D}\operatorname{Cov}_\lambda(T,a_i)
        \lesssim u_R^l\log^C R$
由[中性响应 (1)](budget.md#结论)逐组使用，$A$ 下文固定充分大。
同一耦合下，全格改动数乘 $M$ 之后的均值至多 $C R^{3k}\log^3 R$，直接由[全格粗预算 (4)](budget.md#固定位置积分)，将其中的分母用一上界。尤其几乎必然只改有限多点。这里逐点使用[有序最大耦合](upper.md#全表上倾斜)中均值差控制改动概率的部分，单独的中性荷表允许用全正 $X$ 乘积预算乘 $2^k$。不需要对 $M$ 作小量下界。

取 $A>20k+20$。给任意小 $\eta>0$、任意大 $J$，除去 $\lambda$ 概率 $O(R^{-J})$，同时有

* 每个离 $x_1$ 不超过 $2R^A$ 的点与每一只窗中每一点的单位角二点，至多 $R^\eta$ 乘对应的真实 $G_q$。
* 离 $x_1$ 至少 $R^A/2$ 的点与每一只窗中每一点的单位角二点，至多 $R^{-A/2}$。

前者由[全部正矩 (1)](unit.md#结论)取充分大阶求和，后者用同一结果及 $G_q(z)\lesssim |z|^{-1}$ 求全尾。

在高表满足这两条时，按[逐星有效改动 (4)](concentration.md#一个改点的效应)，$D$ 内降低单星的代价至多
$$
                       C R^{(l+1)\eta}\ell^{-1}u_R^l .
$$
确实，星边截断由两条从该边分别到一正一负两只窗的二点及余下 $l-1$ 对普通二点之积控制。普通二点均至多 $C R^\eta u_R$。星边距两只窗中至少一只有 $cR$ 之远，故对应项也至多 $C R^\eta u_R$。另一只对窗平均后至多 $C R^\eta/\ell$，由 $1/(1+|z|)$ 的盒平均。若改动触及显式半径，相应代价按普通 $l$ 对算，另乘 $C\ell^{-3}$。在 $D$ 外改动则至多付 $C R^{-A/2}$。若高表未满足两条，整次差直接用一，其乘 $M$ 后的期望至多 $O(R^{-J})$，因 $T\le1$。合并所得改动数上盖，用 $\operatorname{Var}(T)=M E(T^+-T^-)$ 得 (4)。

由[有界插入图](../../../ising-to-o-n/work/ward/flux/chart.md#结论)且如[中性响应的同时移动](budget.md#同时移动有限枚磁腿)，当每个位置在半径 $c_{k,B} R$ 的盒内移动时，$H$ 有次数 $O_k(\log R)$ 的多项式一致逼近，误差至多 $R^{-10k}$。整个格上界为 $C u_R^l$，所以用 Markov 微分不等式将格上界延到连续盒，得到导数上界 $C u_R^l R^{-1}\log^2 R$。特别
$$
                     |M-H(\mathbf x)|
                      \le C u_R^l\ell R^{-1}\log^2 R .
$$
$T/u_R^l$ 在任一固定阶有界，故 (4) 的二阶误差仍可插值到任一固定阶，指数损失至多线性于该阶。结合逐腿移动，得到 (1)。

## 乘积的转移

取同一批互离位置，取若干个由其中各自的互异标签构成的平衡磁词。每个标签 $x_j$ 总共出现 $d_j$ 次，$\sum d_j=2m$。用 (1)、Hölder 及固定阶矩，
$$
       \lambda\prod_\alpha H_a^{(\alpha)}
              = \left(\prod_\alpha H^{(\alpha)}\right)
                          \lambda\prod_j L_{x_j}^{d_j}
                          + O(R^{-c}u_R^m).                          \tag{5}
$$
系数 $\lambda\prod_j L_{x_j}^{d_j}$ 在固定上下界内，且
$$
         \lambda\prod_j L_{x_j}^{d_j}
                  = \prod_j(\lambda L_0^{d_j})+O(R^{-c'}).
$$
证明先将 $L$ 截在 $S=R^\alpha$，任意固定 $\alpha>0$ 均有任意幂尾。乘积作为 $L$ 的函数对第 $j$ 坐标的斜率介于零与 $d_j S^{2m-1}$ 之间。故按关联性拆开各因子时，误差由 $C_m S^{2m}\sum_{j<i}\operatorname{Cov}(L_{x_i},L_{x_j})$ 控制。具体用对应斜率的线性和减去乘积仍递增，两侧各用一次。由[端点协方差](factor.md#结论)，取 $\alpha$ 足够小即得。下界也可直接用关联性及均值为一。

因此固定表上一条读数的多项式不等式，若各项有相同的标签总重数，可直接转为真实磁词的不等式，另付 $O(R^{-c}u_R^m)$。例如从[圆周的逐腿配对](../../../ising-to-o-n/work/loop/overlap.md#极点以内)得
$$
      H(\mathbf x)\le
         \sum_{\pi}\prod_{j:\sigma_j=+1}G_q(x_j-x_{\pi(j)})
                       +O(R^{-c}u_R^l),
$$
$\pi$ 为正号到负号的双射。此处配对常数为一。若用可写成等重多项式不等式的切换式，同样保留原来的相对系数。
