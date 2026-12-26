# 经验热密度与磁通平方的联合序

**研究推导，待复核。** 取[任一周期候选](selection.md)，允许形成它的二次源趋零。记为 $\nu$，所在质量为 $b$。取一组周期平移 $G=2D\mathbb Z^3$，$\mathcal I$ 是其不变信息。$R$ 为负热场的经验密度，含因子 $1/(2e)$。对紧支光滑实矢量窗 $h_1,\ldots,h_d$，写
$$
       W_j=\mathbb E_\nu[Y(h_j)^2\mid\mathcal I],
            \qquad X=(R,W_1,\ldots,W_d).
$$
本页的 $d$ 只计测试数。可在一个周期内选不同位置、不同方向的窗，也可取其非负线性组合。特别取八种反射位置的等权平均并除以物理盒体积，即是[次梯度约束](face.md#空间平均的约束)中的磁分量。

## 结论

$X$ 的各分量有界。对任意 $\theta\in\mathbb R^{d+1}$ 取
$$
            \nu_\theta
                =\frac{\exp(\theta\cdot X)}
                       {\mathbb E_\nu\exp(\theta\cdot X)}\nu .
$$
若 $\theta_1\ge\theta_0$ 逐坐标成立，则 $\nu_{\theta_1}$ 与 $\nu_{\theta_0}$ 按该次序保持[带和权的两副本正核](fiber.md#任意非负和权)，允许再作同向的局部质量改权。特别所有 $\mathbb E_{\nu_\theta}X_j$ 逐参数不减，亦即
$$
               \operatorname{Cov}_{\nu_\theta}(X_i,X_j)\ge0.
$$
还有严格形式。若 $L=\ell\cdot X$，$\ell\ge0$，则
$$
     \boxed{\quad \operatorname{Cov}_{\nu_\theta}(R,L)=0
          \quad\Longleftrightarrow\quad L
                            \text{ 在 }\nu\text{ 下为常数} .\quad}   \tag{1}
$$
特别若磁通平方的经验读数不是常数，它与 $R$ 的协方差在**每一份**有限实倾斜中都严格正。这里不声称 $R$ 有涨落就必有某个磁通平方有涨落。关于实际支持集的端点，见[同步选择](extreme.md)。

## 两副本的经验交叉项

$R$ 有界已见[经验密度的压力约束](face.md#空间平均的约束)。固定 $h$，对互离的 $k$ 枚平移 $h_x$，由[真实磁通次高斯界](../gauge/source.md#极限和全阶界)及独立标准高斯线性化，
$$
       \mathbb E_\nu\exp\big(u\sum_xY(h_x)^2\big)
          \le (1-2u\|h\|_2^2)^{-k/2}
$$
对充分小的 $u>0$ 成立。趋零周期二次源下也有此式，因为[改变矩阵的上界](quadratic.md#正定-maxwell-项)在极限回到单位阵。对周期平移的大盒平均，按固定间距分成互离各色，用 Hölder 得小 $u$ 时的每项对数上界 $u\|h\|_2^2+O_h(u^2)$。平均取 $L^2$ 极限，Chernoff 界给 $0\le W_h\le\|h\|_2^2$ 几乎处处。

以下可在两份独立周期候选上应用。对同一窗写 $Y_{j,x}=Y_j(\tau_x h)$，副本下标 $j=1,0$。$\Gamma$ 为 $G$ 内增长的立方。则
$$
     \frac1{|\Gamma|}\sum_{x\in\Gamma}Y_{1,x}Y_{0,x}
                              \longrightarrow0\quad\text{于 }L^2.   \tag{2}
$$
事实上每一份的协方差矩阵算子范数至多 $C_h$。对任意实系数表 $a$，测试 $\sum_x a_x\tau_x h$ 的 $L^2$ 范数平方至多 $C_h\sum a_x^2$，源的二阶界即得。两份场反号对称且独立，(2) 左边的二阶矩是两矩阵积的迹除以 $|\Gamma|^2$，至多 $C_h^2/|\Gamma|$。于是
$$
 \begin{aligned}
   W_{h,1}+W_{h,0}
       &=\lim_\Gamma |\Gamma|^{-1}\sum_x S(h_x)^2
         =\lim_\Gamma |\Gamma|^{-1}\sum_x D'(h_x)^2,\\
   W_{h,1}-W_{h,0}
       &=\lim_\Gamma |\Gamma|^{-1}\sum_x S(h_x)D'(h_x),
 \end{aligned}                                                       \tag{3}
$$
$S=Y_1+Y_0,\ D'=Y_1-Y_0$。各式在任意固定有限次矩成立，由 $L^2$ 收敛和高阶矩一致有界即得。取共同的几乎处处版本，局部等价改权后各式仍成立。

## 联合和权及有向差权

以 $X_1,X_0$ 表示同一套窗在两副本的经验向量。对原[有序正核 (2)](fiber.md#任意非负和权)，可以同时加入
$$
            B(T_1+T_0,X_1+X_0)\prod_i (X_{1,i}-X_{0,i})^{k_i},
                     \qquad B\ge0,\quad k_i\in\mathbb Z_{\ge0}.     \tag{4}
$$
先看和权。$R_1+R_0$ 由和热场测得。每个 $W_{j,1}+W_{j,0}$ 由 (3) 在 $S$ 与 $D'$ 上都是同一个可测函数。故其非负有界函数可把平方根分别乘至正核两槽，再近似一般联合非负函数。热坐标的一次差权是热场差插入的正平均极限。磁坐标的一次差权由 (3) 第二式，对同一平移把一次线性函数各乘一槽。乘任意多次都可逐项操作，用矩收敛传递。这就证明 (4)。

在 $\nu\otimes\nu$ 上分解
$$
      e^{\theta_1\cdot X_1+\theta_0\cdot X_0}
       =e^{(\theta_1+\theta_0)\cdot(X_1+X_0)/2}
          e^{(\theta_1-\theta_0)\cdot(X_1-X_0)/2}.
$$
后项按非负系数展开，$X$ 有界保证绝对求和，故得 $\nu_{\theta_1}\otimes\nu_{\theta_0}$ 的结论，且保留 (4)。特别取相同 $\theta$，用两份一次差权和常函数得 $2\operatorname{Cov}_{\nu_\theta}(X_i,X_j)\ge0$。

在[可微点作为另一副本](fiber.md#以可微点作另一副本)的比较中，该参考侧的整个经验向量是常数，由[混合性](../gauge/ergodic.md#结论)得到。因此对 $\nu$ 侧可按任意非负函数 $B(X)$ 选择。所有 $\nu_\theta$ 及按 $X$ 的几乎所有条件律都处于同样的两端比较中，允许共同局部改权。局部指数矩因而有不依赖 $\theta$ 的参考上界。[质量零回归](fiber.md#改回零质量差)也同时适用。

## 严格性的证明

写 $\mu=\nu_\theta$。设 $\operatorname{Cov}_\mu(R,L)=0$。对任意非负热窗 $u$ 用 (4) 的一次组合差权 $L_1-L_0$，再用热差权 $T_0(u)-T_1(u)$，取常函数，得
$$
                        -2\operatorname{Cov}_\mu(T(u),L)\ge0 .
$$
在整个周期平均时由假设取等，因为 $L$ 平移不变。故对周期内任一非负子窗都取等，进而对全部非负窗成立。核中还可乘任意非负热和权，故按[和权的零测度论证](fiber.md#任意非负和权)，任意共同改权 $\mu_v=\mathcal L_v\mu$ 下也有
$$
  \operatorname{Cov}_{\mu_v}(T(u),L)=0,\qquad
                         \mathbb E_{\mu_v}L=\mathbb E_\mu L=:m .
$$
第二式沿 $v$ 的实线段积分第一式。

在同一个正核中取第一槽常函数一，第二槽 $e^{D'(k)}$。常函数是零向量。由两份独立性、$L$ 在反号下不变，得到
$$
  \mathbb E_{\mu_v}[L T(u)e^{Y(k)}]\ \mathbb E_{\mu_v} e^{Y(k)}
    =\mathbb E_{\mu_v}[L e^{Y(k)}]\ \mathbb E_{\mu_v}[T(u)e^{Y(k)}].
$$
故沿所有实热方向有
$$
       \mathbb E_{\mu_v}[L e^{Y(k)}]
                  = c(k)\,\mathbb E_{\mu_v} e^{Y(k)} ,
$$
$c(k)$ 对周期平移不变，与 $v$ 无关。将 $e^{Y(k)}$ 换成任意有限组周期平移的平均 $A$，有
$$
        |c(k)-m|\,\mathbb E_{\mu_v}A
                       \le 2\|L\|_\infty\sqrt{\operatorname{Var}_{\mu_v}A}.
$$
先以 $v=-b\mathbf1_\Lambda$ 耗尽空间，得到有隙基线上的同一均值和标准差。再增大平移平均范围，标准差由基线遍历性趋零，均值至少一。故 $c(k)=m$。乘回任意局部热源的归一因子，$L-m$ 与全部联合 Laplace 字符正交。指数矩与有限维唯一性给 $L=m$ 几乎处处。因 $\mu$ 与 $\nu$ 等价，证明 (1)。
