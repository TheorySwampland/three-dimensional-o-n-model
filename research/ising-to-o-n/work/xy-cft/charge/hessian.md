# 实稳定源表的协方差矩阵按振幅相对变化

**研究推导，待复核。** 设 $P$ 是有限个变量的非零齐次实稳定多项式，系数非负。按任意正实点的单项式权归一抽取次数向量 $N$。以下记 $V=\operatorname{Cov}N$，$V_t$ 表按 $e^{t\cdot N}$ 改权后的协方差。对实表 $c$ 写 $\operatorname{osc}c=\max c_i-\min c_i$。则对任意实表 $a,b,c,t$，
$$
  \boxed{\begin{aligned}
    |\kappa(a\cdot N,b\cdot N,c\cdot N)|
        &\le (\operatorname{osc}c)
                (a^{\mathsf T}Va)^{1/2}(b^{\mathsf T}Vb)^{1/2},\\
     e^{-\operatorname{osc}t}V &\preceq V_t\preceq e^{\operatorname{osc}t}V .
  \end{aligned}}                                                     \tag{1}
$$
没有支撑、正负号、变量数或总次数的损失。常数一由 $P=x_1+x_2$ 在一个坐标趋零时可见。证明保留对数坐标微分中的对角项，得到在两条腿相同或相近时比[三个割面](triple.md)更适合抵消的界。

## 同时分解三阶量

把初始正实点乘进各变量，以下在 $\mathbf1$ 处求通常的方向导数。记
$$
     L=D\log P,\qquad H=-D^2\log P,\qquad B=D^3\log P .
$$
先取两条腿同为 $b$，且 $0\le c_i\le1$。因 $\sum N_i$ 确定，给 $b$ 加常数无影响，故可取 $b_i>0$。考察方向 $b$ 的根，写
$$
  P(\mathbf1+s b)/P(\mathbf1)=\prod_l(1+s\lambda_l)^{m_l},
$$
各 $\lambda_l>0$ 不同，$m_l$ 为重数。对每个坐标 $i$，有
$$
  (D_i\log P)(\mathbf1+s b)
          =\sum_l\frac{w_{li}}{1+s\lambda_l},\qquad
  w_{li}\ge0,\qquad
  \sum_i w_{li}=m_l,\qquad
  \sum_i b_i w_{li}=m_l\lambda_l .                                   \tag{2}
$$
事实为左端在 $\Im s>0$ 的虚部非正。固定其它变量，关于第 $i$ 个变量的根均在下闭半平面，读对数导数即可。故实极点简单，留数非负，无穷远因齐次性及 $P(b)>0$ 衰减到零。后两个和分别取 $D_{\mathbf1}$、$D_b$ 后读根得到。

记 $R_c=B(c,b,b)/2=\sum_{li}c_i w_{li}\lambda_l^2$，有
$$
                         R_c\le H(c,b^2).                            \tag{3}
$$
这里 $b^2$ 是逐点平方。为证，反过来取
$$
             f(s)=(D_c\log P)((\mathbf1+s b)^{-1}),
$$
括号内逐点取倒数。$\Im s>0$ 时全部坐标都在下半平面，故 $\Im f(s)\ge0$。这是实有理函数，其极点全在严格负实轴，均简单且留数为负，在无穷远至多一次。于是 $f''(0)\le0$。链式法则给 $f''(0)=B(c,b,b)-2H(c,b^2)$，即为 (3)。

现在改为对数变量求导，(2) 给
$$
     b^{\mathsf T} V b=L(b^2)-H(b,b)
                       =\sum_{li}w_{li}(b_i-\lambda_l)^2.
$$
而三阶累积量为
$$
 \begin{aligned}
     \kappa(b\cdot N,b\cdot N,c\cdot N)
        &=L(b^2c)-2H(b,bc)-H(b^2,c)+B(b,b,c)\\
        &=\sum_{li}c_i w_{li}(b_i-\lambda_l)^2
                                     -[H(b^2,c)-R_c] .
 \end{aligned}                                                       \tag{4}
$$
由 (3) 至多为方差，换 $c$ 为 $\mathbf1-c$ 得负方向。换算一般 $c$，把 $b$ 的二次型比较极化，得到 (1) 首式，允许奇异 $V$。沿 $s t$ 积分 $0\le s\le1$，得第二式。$c=b$ 时也可直接在首行把三阶量写成 $\sum w_{li}(b_i-\lambda_l)^3$。

## 线性读数只付自身方差

令 $F=b\cdot(N-\mathbb EN)$，$A=\operatorname{osc}b$，$\sigma^2=\mathbb E F^2$。若 $A=0$ 则 $F=0$。其余情形
$$
 \log\mathbb E e^{sF}
       \le \sigma^2\frac{e^{A|s|}-1-A|s|}{A^2}
             \quad(s\in\mathbb R),\qquad
 |\kappa_k(F)|\le C k!\,\sigma^2 A^{k-2}
             \quad(k\ge2).                                          \tag{5}
$$
首式把 (1) 沿 $s b$ 积分两次。复 $s$ 且 $|\Im s|<\pi/A$ 时，各坐标相位在同一开半圆内，齐次性及稳定性保证母函数非零。取原点为零的对数，在 $|s|=1/A$ 上实部由首式至多为 $C\sigma^2/A^2$。故每个非常数 Taylor 系数乘 $A^{-k}$ 的模至多为这个上界的两倍，因可用非负的上界减实部取 Fourier 系数。由此得第二式。特别在 $A/\sigma\to0$ 时，$F/\sigma$ 的全部固定阶矩趋于标准正态的矩。

## 三维 XY 的用法

有限铁磁 XY 图上允许普通边有任意实流偏移，每个外场边端点记独立变量。按[二值外槽](packet.md#一步位移在任意荷集上的代价)清分母后抽指定内部幂，应用上述齐次实稳定多项式比较。于是 (1)、(5) 对全部外场**净源数**同时适用，给第 $x$ 个净源赋系数 $b_x$ 时，所用的正、负源外槽的系数均为 $b_x$（也可统一反号）。总次数中的固定平移不影响中心化结果。去掉截断只用有限阶指数矩收敛。按点把实纵场乘 $e^{t_x}$ 时，两种源外槽系数取相反号，因此协方差矩阵两向的比较常数为 $\exp(2\max|t_x|)$。

例如[割面](flow.md)在任意有限时间组 $n_i$ 取实测试 $\sum_i f_i q_{n_i}$。其 $A$ 可以取 $f_i$ 在时间轴上的部分和的最大值减最小值，部分和包含空和。只要这个量一致有界，(5) 就只需真实方差发散，无须用单割面方差支付不同时间之间的抵消。无限时间柱对有限组读数和有限个额外偏移由长柱取极限，齐次纵场倍率变化的比较则先在同样长度的两根有限柱使用。常数不需要时间长度上界。
