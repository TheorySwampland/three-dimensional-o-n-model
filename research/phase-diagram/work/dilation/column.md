# 重复标记的物理列与逐系数判据

研究推导，待复核。在[反对称积和式](skew.md)的对角判据中，可把所有系数检验限制在原格点的单点和近邻对两种列上，只需一种次数极限。极限中还可去掉大部分逐系数要求。下面说明它与真实温导数的关系。末节给出离开这个极限后五个标记的反例。

## 删除一枚与体温导数

有限基本点集 $B$，整数 $N\ge2$，$\alpha=N/2$。给每点 $i$ 放 $m_i$ 枚标记，$T$ 表示按这些次数重复各行。给 $B$ 上的非负对称阵 $A$，令
$$
   p_m(A)=\operatorname{per}_\alpha(T A T^{\mathsf T}),
   \qquad s_m(A)=\partial_{\mathbf1\mathbf1^{\mathsf T}}p_m(A)
$$
按加法方向求导，常量列在重复前后都取值一。令 $m=l\mathbf1$，$m^-=m-e_i$。置
$$
    B_i(A)=p_{m^-}s_m-p_m s_{m^-}.
$$
这是[反对称式 (1)](skew.md#积和式)的 $Q_{bb}/\alpha$，$b$ 为删去的标记，$U=\mathbf1$。事实上 $P_{bb}=\alpha p_{m^-}$。二次微扰 $W_b$ 强制一圈穿过 $b$，擦去 $b$ 后把一条有向弧换成权一，因此 $D^2_{W_b}p_m=-2s_{m^-}$。两圈不能都使用 $b$。

取三维最近邻周期，设 $J$ 是邻接阵乘 $\beta$，体积 $V$，点积磁化率 $\chi=\chi_L$。考虑直接给出的列分解
$$
   A_l=\frac1{2l}I+
        \sum_{e=xy}\frac{\beta}{4l^2}
                     (e_x+e_y)(e_x+e_y)^{\mathsf T}.
$$
此处与精确格林阵不同，**不需要任何非近邻列**。有
$$
      \boxed{\quad
      \lim_{l\to\infty}
      \frac{B_i(A_l)}{2l\, p_m(A_l)p_{m^-}(A_l)}
                =\chi+\beta\chi' .
      \quad}                                                        \tag{1}
$$
极限先固定有限周期。因而左侧非负已足以使发散集为上区间并排除重入。确实 $\beta\chi_L$ 逐盒不减，取上确界或取[整盒自旋极限](../../../ising-to-o-n/work/phase-diagram/loop.md#局部与整盒的磁化方向)中 $\chi_L/V$ 的极限即可。仍须另证阈值重合。

## 给每一张物理列计数

设
$$
    A=\operatorname{diag}(u)+
         \sum_{e=xy}v_e(e_x+e_y)(e_x+e_y)^{\mathsf T},\quad u_i>0 .
$$
用独立单位球面先验 $\mathbb E$，定义
$$
   F(z)=\left|\sum_i\sqrt{z_i}\,s_i\right|^2,\qquad
   L_e(z)=\left|\sqrt{z_x}s_x+\sqrt{z_y}s_y\right|^2,\qquad
   W(z;v,t)=\mathbb E \exp\left(\sum_e v_e L_e(z)+tF(z)\right).
$$
积分后只含 $z_i$ 的整数幂。写 $a_i^{\underline d}=a_i(a_i-1)\cdots(a_i-d+1)$，空积为一，非负整数 $a_i<d$ 时取零。则
$$
 \frac{p_m(A+t\mathbf1\mathbf1^{\mathsf T})}
      {\prod_i(\alpha)_{m_i}u_i^{m_i}}
    =\sum_{a\ge0}\prod_i
           \frac{m_i^{\underline{a_i}}}{u_i^{a_i}}\,
                                       [z^a]W(z;v,t).                \tag{2}
$$
确实左侧分子是协方差为 $A+t\mathbf1\mathbf1^{\mathsf T}$ 的独立 $N$ 列中心高斯行向量 $X_i$ 上 $\prod_i(|X_i|^2/2)^{m_i}$ 的期望。把每行独立噪声以外的部分写成 $Y_i$，由高斯二次指数取系数，先平均独立噪声再除以左侧的归一化因子，在 $i$ 处得到
$$
       \sum_{a\ge0}\frac{m_i^{\underline a}}{u_i^a}
                            \frac{(|Y_i|^2/2)^a}{a!(\alpha)_a}.
$$
末项正是 $\mathbb E_{s_i}\exp(\sqrt{2z_i}Y_i\cdot s_i)$ 的 $z_i^a$ 系数。把共同高斯积回即得 (2)。平方根为零的边界可直接按多项式延拓。

取独立变量 $z,z'$，令 $D_i=z_i\partial_{z_i}-z_i'\partial_{z_i'}$。对边数表 $k$ 和点数表 $d$，定义
$$
 \begin{aligned}
 P_i(d,k)={}&[z^d v^k]\left.
          D_i\big(\partial_t W(z;v,0)\, W(z';v,0)\big)
                                     \right|_{z'=z},\\
 P_i^{(l)}(d,k)={}&
    \sum_{a+b=d}(a_i-b_i)
      \prod_x\frac{l^{\underline{a_x}} l^{\underline{b_x}}}{l^{a_x+b_x}}
       [z^a(z')^b v^k]\partial_t W(z;v,0)\,W(z';v,0).
 \end{aligned}                                                      \tag{3}
$$
这里 $\partial_t W(z;v,0)$ 表先求导再置零。两式只需 $|d|=|k|+1$。由 (2) 和 $(l-1)^{\underline a}=(1-a/l)l^{\underline a}$，有
$$
 \frac{B_i(A)}{\prod_x(\alpha)_{m_x}(\alpha)_{m_x^-}u_x^{m_x+m_x^-}}
           =\frac1l\sum_{d,k}P_i^{(l)}(d,k)
                       \prod_x(l/u_x)^{d_x}\prod_e v_e^{k_e}.       \tag{4}
$$
所以若问逐系数正号，可以只问每份固定 $d,k$ 在 $l\to\infty$ 的常数项 $P_i(d,k)$。对 (1) 更只需在每个 $k$ 先把所有 $d$ 和所有根 $i$ 相加的读数非负。下一节给出这个合并量。

## 只在一张近邻多重图上比较

用两份独立先验，撇表示第二份。写 $F=F(\mathbf1)$，$C_e=s_x\cdot s_y$，$R_e=2+C_e+C'_e$。令
$$
 \mathcal B(k)=
 \mathbb E\left[
 F\prod_e R_e^{k_e}
   +\frac{F-F'}2\sum_e k_e(C_e-C'_e)
                         R_e^{k_e-1}\prod_{f\ne e}R_f^{k_f}
          \right],                                                 \tag{5}
$$
$k_e=0$ 的项一律略去。直接由共同伸缩，
$$
    \sum_{d,i} P_i(d,k)=\frac{2^{|k|}}{\prod_e k_e!}\mathcal B(k).
$$
第一项来自 $F$ 自身的一次齐性，第二项来自对两份边权作相反伸缩，再由交换对称性平均。

取 $u_x=1/(2l),\,v_e=\beta/(4l^2)$。将 (4) 右侧除以 $2l$ 后权只剩 $(\beta/2)^{|k|}$。在每个固定 $k$ 上 $P_i^{(l)}\to P_i$，逐项绝对值的和可用 (3) 去掉下降阶乘比并将 $a_i-b_i$ 换成 $1+|k|$ 控制。所有被取的系数非负，因为每个边点积展开后的单坐标奇次矩为零、偶次矩非负。故主控级数由 $F\le V^2$ 和 $0\le R_e\le4$ 收敛。两个普通配分的归一化极限同理都是
$Z=\mathbb E\exp(\beta\sum_e(1+C_e))$。由周期平移，
$$
   \lim_l\frac{B_i(A_l)}{2l\,p_m(A_l)p_{m^-}(A_l)}
       =\frac{1}{V Z^2}
                \sum_k\frac{\beta^{|k|}}{\prod_e k_e!}\mathcal B(k)
       =\chi+\beta\chi',
$$
末步直接对 (5) 求和。这也证得 (1)。

在 $N=2$ 时 (3) 的每份 $P_i(d,k)$ 都非负。把每一列分为单点平方项和两点交叉项。单点项在两份间的差在 $z'=z$ 后消失，$D_i$ 落到公共列的交叉项就留下正系数乘 $C_e-C'_e$，与 $F-F'$ 配对。$D_i$ 落到 $F$ 产生正系数乘常数或两点项。未微分列只含单点项及 $C_e+C'_e$。二负号项用[双角平方](../../../ising-to-o-n/work/infrared/sharpness/flow.md#平方恒等式)即可，且按单项分别成立。一般 $N$ 在每个有贡献的交叉项子图添入测量边后各双连通块圈秩都至多十时，也可用[低圈秩结果](../../../ising-to-o-n/work/dimer-hit/parity.md)作相同推论。未证任意 $N\ge3$ 上 (5) 的符号或足够的平均下界。

## 五个标记的反例

即使 $\alpha=1$，若对每个有限次数都要求 $B_i$ 关于任意指示列外积的系数非负，一般也不成立。取五个单标记点，删末点。按 $1,2,4,8,16$ 给五个点编号。下列十进制数按二进制位给出八张指示列的支撑，
$$
                       17,\ 10,\ 24,\ 15,\ 25,\ 3,\ 25,\ 4 .
$$
相同的列仍有不同编号。以 $D$ 表这八列加上最后一列全一的矩阵，令 $A=\sum_{j=1}^8 x_j D_j D_j^{\mathsf T}$。则
$$
                    [x_1\cdots x_8]B_i(A)=3164-3172=-8.             \tag{6}
$$
确实 $\operatorname{per}(D\operatorname{diag}(x)D^{\mathsf T})$ 在五个不同编号上的系数是相应方阵积和式的平方，直接展开即得。删行后同理。于是只需遍历五列集 $T$，取
$\operatorname{per}(D_T)^2\operatorname{per}(D_{-i,T^c})^2$
按末列是否在 $T$ 内作差。下列整数递推可以复算两个和。

~~~python
from itertools import combinations

columns = [17, 10, 24, 15, 25, 3, 25, 4, 31]

def count(indices):
    if not indices:
        return 1
    bit = 1 << (len(indices) - 1)
    return sum(count(indices - {j}) for j in indices if columns[j] & bit)

universe = set(range(9))
total = [0, 0]
for selection in combinations(universe, 5):
    subset = set(selection)
    total[8 in subset] += (count(subset) * count(universe - subset)) ** 2
assert total == [3172, 3164]
~~~

(6) 只排除任意列的有限次数逐系数加强。它不否定 $B_i$ 在正参数上的符号。特别在同一个分量数，固定物理列数再取重标极限的符号已由 (3) 得到。
