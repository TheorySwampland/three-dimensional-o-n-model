# 任意分量的单槽删除和两份正谱

研究推导，待复核。将[坐标列与热列](../thermal/vacancy.md)的温度式和逐根矩阵推广到所有固定整数 $N\ge2$。保留该页的场归一 $y=h^2/4$。这里只需逐个球面因子附上一根辅助轴，另给第一份谱与删去该因子后的**其它点**响应的等式。不需要特殊维数的行列式表示。

## 从独立的二次因子开始

有限连通铁磁图，边强 $\beta J_{ij}$，齐次场 $hX$，体积 $V$。写
$$
  F(y)=\mathbb E_0\exp\left[
      \beta\sum_{\{i,j\}}J_{ij}(1+s_i\cdot s_j)+h\sum_iX_i\right],
  \qquad M=V^{-1}\sum_i\langle X_i\rangle ,
$$
其中 $\mathbb E_0$ 是独立球面先验。记 $\alpha=N/2$，取[单球面分解](../thermal/vacancy.md#行和列)
$$
       \Phi(u)=\sum_{n\ge0}\frac{u^n}{n!(\alpha)_n}
                         =\prod_{a\ge1}(1+u/v_a),\qquad v_a>0 .
$$
把每处的一枚因子称为一槽，记 $b=(i,a),\ v_b=v_a$。令 $Y_i\in\mathbb R^N$ 为中心高斯，各内轴独立，协方差
$$
           C=\frac{\beta}4(\operatorname{diag}(J\mathbf1)+J).
$$
它是非负向量的秩一阵之和，每条边给一项。以 $e$ 为场方向，记
$$
        W_i=Y_i+\sqrt y\,e,\qquad
        Q_b=v_b+W_i\cdot W_i,\qquad
        F(y)=\mathbb E\prod_b Q_b/v_b .                             \tag{1}
$$
末式先按点用 $\Phi(W_i\cdot W_i)=\mathbb E_{s_i}\exp(2W_i\cdot s_i)$，再积高斯即可。点积在复化时仍是双线性。下文先在每点只保留前 $d$ 枚因子，对有限乘积用相同的 $F$ 记号。

对 $y>0$ 以 (1) 的乘积重权高斯后取期望 $\mathbb E_*$。定义
$$
           q_b=\mathbb E_*\frac{v_b}{Q_b},\qquad
       l_b=\mathbb E_*\frac{W_i\cdot e}{\sqrt y\,Q_b}.
$$
$q_b$ 是展开乘积时本槽选择常数的概率。复变量处把分母抵消再按分子分母的解析延拓理解。删去一槽 $b$ 后，协方差不变，其余槽按相同规则计算的量用 $-b$ 上标。则
$$
 \boxed{\begin{gathered}
     l_b\ \text{为 Stieltjes 函数},\qquad
       \sum_b l_b=\partial_y\log F,\\
     A_b:=\frac{q_b}{l_b}
         =\frac{v_b}{1+2\sum_{c=(j,d')\ne b} C_{ij} l_c^{-b}},
     \qquad
     B_b:=\frac{1-q_b}{l_b}=\frac1{l_b^{\,0}} .
 \end{gathered}}                                                     \tag{2}
$$
这里 $l_b^{\,0}$ 是将 (1) 的 $Q_b$ 中 $v_b$ 改成零，保留 $W_i\cdot W_i$ 及外部常数归一后，再计算相同的 $l_b$。因此两比都有形式
$$
               c_0+c_1 y+\int_{(0,\infty)}\frac{y}{y+r}\,d\nu(r)
$$
其中系数与测度非负，$\int (1+r)^{-1}d\nu(r)<\infty$，且 $A_b\le v_b$。对完整球面，$\sum_a l_{ia}=\langle X_i\rangle/\sqrt y$。这与所引页 (3)–(4) 的量相同。

## 多一根辅助轴

在每槽单独给变量 $t_b$ 和 $a_b$，把 $Q_b$ 改写成
$$
         a_b^2+(Y_i+\mathrm i t_b e)\cdot(Y_i+\mathrm i t_b e).
$$
先把其它 $N-1$ 根真实轴上的均值也列为变量。在积分前的单槽先验式中，时间方向为 $t_b$，空间方向为其它 $N-1$ 根真实轴和 $a_b$，起始式是这些空间坐标的平方和减去 $t_b^2$。按[标记高斯的波算子](../../../ising-to-o-n/work/infrared/wave-root.md#标记高斯多项式的根与新增一点)实现 (1) 的高斯积分。热作用只沿 $N$ 根真实轴，不沿辅助轴，作用时每一槽的系数由 $C$ 的非负秩一分解读取，同一处各槽共用。这样仍满足[锥管闭包的球条件 (1)](../../../ising-to-o-n/work/continuity/cone-heat.md#陈述)。每槽的两条方向 $\partial_{t_b}\pm\partial_{a_b}$ 因此都是闭锥方向。这里未用 $C$ 的可逆性或逆矩阵的符号。

设所得实多项式为 $P$，恢复 $a_b=\sqrt{v_b}$，其它真实空间均值取零，全部 $t_b=t$。此时 $P=F(-t^2)$，而且
$$
    (\partial_{t_b}\pm\partial_{a_b})\log P
            =-2t\,l_b(-t^2)\pm 2q_b(-t^2)/\sqrt{v_b}.                \tag{3}
$$
每个左端在 $\operatorname{Im}t>0$ 有非正虚部。确实沿该闭锥方向再加一个变量 $w$，当 $\operatorname{Im}w\ge0$ 时仍在无零区，按 $w$ 的根在零处取对数导数即可。故作为 $t$ 的实有理函数，它只可有一阶极点，留数非负。

$F$ 的根均在负实轴，由 $P$ 的实根及 $F(0)>0$ 得到。对每根 $-s$，记 $l_b,q_b$ 的留数为 $\mu_b(s),c_b(s)$，消去的极点取零。式 (3) 给
$$
        \mu_b(s)\ge0,\qquad
        |c_b(s)|\le\sqrt{s v_b}\,\mu_b(s).
$$
在无穷远处 $y l_b\to1,\ q_b\to0$，故 $l_b$ 是 Stieltjes 函数，且有更强的矩阵式
$$
 \boxed{\qquad
        \begin{pmatrix}1-y l_b&q_b\\q_b&v_b l_b\end{pmatrix}
          =\sum_s\frac1{y+s}
              \begin{pmatrix}s\mu_b(s)&c_b(s)\\
                              c_b(s)&v_b\mu_b(s)\end{pmatrix},
          \qquad
              \begin{pmatrix}s\mu_b(s)&c_b(s)\\
                              c_b(s)&v_b\mu_b(s)\end{pmatrix}\succeq0 .
         \qquad}                                                    \tag{4}
$$
有限积允许重根。$\sum_b l_b=\partial_y\log F$ 由同时改变均值直接得到。

在 (2) 的 $A_b$ 式中，消去 $Q_b$ 后对 $Y_i\cdot e$ 作高斯分部即得。删去一槽后同样满足上述锥条件。$B_b$ 的公式只用消去原槽分母时，$l_b$ 的未归一分子不含该槽的常数。将该常数置零仍有同一锥条件，必要时 $l_b^{\,0}$ 允许在零处有极点。由正简单分式之和的倒数即得两份正谱，极限取法与[两份正谱 (4)](../thermal/vacancy.md#同一行上的三个比)一致。

## 温度与极限

有限积和完整球面都有
$$
       \beta\partial_\beta\log F
           =\sum_b(1-q_b)-y\partial_y\log F.                          \tag{5}
$$
因为同时把 $\beta,y$ 乘 $t$，在每一槽只把 $W_i\cdot W_i$ 乘 $t$。以 $r$ 表示按正系数 $[y^k]F$ 乘 $y^k$ 归一后的阶数。于是对于完整球面
$$
   \boxed{\qquad
       \beta\partial_\beta\log M
          =-\frac{\operatorname{Var}r+\sum_b y\,\partial_y q_b}
                   {\mathbb E r},
       \qquad
       0\le\operatorname{Var}r\le\mathbb E r=V\sqrt y M .
          \qquad}                                                   \tag{6}
$$
方差界先对有限积按实根分解为独立 Bernoulli 和。式 (2) 的两比相加恰得 $1/l_b$，故[谱平均的差 (5)](../thermal/vacancy.md#正谱如何给出实际变温的两项)同样给 $y\,\partial_y q_b$。

说明完整球面的传递。分子含有限个指定槽插入时，(1) 在 $y$ 的复紧集上均可用高斯乘 $\exp(C\sum_i |Y_i|)$ 及固定次数多项式作支配，先在 $\sqrt y$ 上一致收敛再用偶性。求和 $\sum_b l_b$ 与 $\sum_b(1-q_b)$ 还可逐项用 $1/v_b$，其和有限。因此带 $F$ 的各分子均在复紧集上一致收敛。$y$ 趋正无穷时有 $y l_b\to1$，确实重权高斯是均值有界、协方差不变的高斯混合，由放回单位自旋即知，故在 $|Y_i|\le\sqrt y/2$ 上直接取极限，外部用高斯尾。$l_b$ 是 Stieltjes 极限，因此无常数项且正谱总质量为一。矩阵 (4) 也完整保留。具体地，有限积的 $\mu_b$ 总质量一，其极限由 $y l_b\to1$ 不丢质量，弱收敛和 $|c_b(s)|\le\sqrt{s v_b}\mu_b(s)$ 可逐个处理各项，有限位置的支撑和留数用小圆积分识别。

完整球面在连通图上仅有[单根](../../../ising-to-o-n/work/phase-diagram/simple.md)。故 $\sum_b \mu_b(s)=1$，在 (5) 取留数得到
$$
          \boxed{\qquad
             \beta\partial_\beta\log s
                         =1-\frac1s\sum_b c_b(s) .
              \qquad}                                               \tag{7}
$$
这是[逐根矩阵界 (7)](../thermal/vacancy.md#逐根的矩阵界)的全分量版本。即使只对首根，尚需把右侧的一次 $\sqrt s$ 量级损失降到 $s$ 或控制温度积分。

## 删去一槽后的零场读数

用 $F_{-b}$ 表示不含该槽的 (1)，并令 $L=\partial_y\log F,\ L_{-b}=\partial_y\log F_{-b}$。有 $q_b=F_{-b}/F$。由 (5) 在原点再微分得
$$
       (1+\beta\partial_\beta)L(0)
                =\sum_b q_b(0)\big(L(0)-L_{-b}(0)\big).
$$
真实图上 $L(0)=2V\chi/N$，$\chi$ 是点积磁化率。删去一槽未删去整点，也未改变底图的高斯协方差。

在有限截断下可将此比较写成单个积和式。取槽矩阵
$$
          A_{bc}=C_{ij}+\frac{v_b}N\mathbf1_{b=c},
                \qquad b=(i,a),\ c=(j,d').
$$
按高斯配对或[积和式公式 (3)](../../../ising-to-o-n/work/infrared/radial-sign.md#积和式的逆导数)，
$$
    F(0)=\frac{2^{dV}\operatorname{per}_{\alpha}(A)}{\prod_b v_b},
 \qquad
    L(0)=\frac1N\,\partial_{\mathbf1\mathbf1^{\mathsf T}}
                           \log\operatorname{per}_\alpha(A).
$$
第一式也可在每个 $Y_i$ 上另加方差 $v_b/N$ 的独立槽高斯，给定旧高斯积分即还原 $Q_b$。第二式在全部槽同时加方差 $t$ 的公共高斯，一阶平均给 $N F'(0)$，即得第二式。删去 $b$ 对应去掉第 $b$ 行和列。即便对这种最近邻重复行的矩阵，还没有证明删槽的差逐项非负。
