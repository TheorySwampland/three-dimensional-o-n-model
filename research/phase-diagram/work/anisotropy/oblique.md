# 斜轴下的一次撤点与二值探针

**研究推导，待复核。** 在[斜轴](tilt.md)中直接用[一次撤点](../center/leave.md)，一阶项改为预测两条互相垂直的轴的乘积。再用[二值探针](../center/probe.md)给这个读数作频率分解。对三维最近邻单位球面、任意 $N\ge3$、正紧逆温区间、$0<h\le1$ 有
$$
 \boxed{\begin{aligned}
       0\le M_\beta(h)^{23/3}-m_\beta^{23/3} &\le C h^{1/3},\\
           |m_{\beta'}^{13/3}-m_\beta^{13/3}| &\le C|\beta'-\beta|^{13/59}.
 \end{aligned}}                                                       \tag{1}
$$
这里 $M_\beta(h)$ 是正场体磁化，$m_\beta=M_\beta(0+)$，允许独立选择两处逆温及是否有序。特别地，
$$
     M_\beta(h)-m_\beta\le C h^{1/23},\qquad
           |m_{\beta'}-m_\beta|\le C|\beta'-\beta|^{3/59}.
$$
本页没有给出变化的符号。

## 两种角度及一个后验量

下文先在有限偶周期立方图，$\mu$ 为齐次场 $hX$ 下的律，$V$ 是体积。$X,Y,W$ 是三条互相垂直的单位轴，写 $M=\mu X_i$，$A=\mu(X_i^2-Y_i^2)$。取
$$
 \begin{array}{c|cccc}
       & U&T&g&c\\ \hline
   \text{斜轴}&(X+Y)/\sqrt2 &(X-Y)/\sqrt2 &h/\sqrt2&A/(\sqrt2 M)\\
   \text{横轴}&Y&X&h&0
 \end{array}
$$
两者的隐轴场都是 $gT$。令 $\bar m=\mu T_i$，$Q_i=T_i U_i$，则 $\mu Q_i=c\bar m$，$0\le c\le M$。事实上在斜轴时 $Q=(X^2-Y^2)/2$，并有 $M^4\le A\le M^2$，见[单点谐波下界](modulus.md#有限体积的目标)。

各点独立按密度 $p$ 取集合 $S$，在入选点读 $R_i=U_i+\sigma\xi_i$，噪声是独立标准实高斯，$\sigma$ 取[二值探针](../center/probe.md#记录)允许的充分大常数。尖括号表示给定记录，$m_i=\langle T_i\rangle$，$q_i=\langle Q_i\rangle$。下文 $o_V(1)$ 在 $h,p$ 各自属于正紧区间时一致消失。给定 $0<r\le1$ 有
$$
 \begin{aligned}
     \mathbb E(m_i-\bar m)^2&\le C\sqrt p+o_V(1),\\
     \mathbb E(q_i-c\bar m)^2
           &\le C(p/r+M^2 r+r^2)+o_V(1)
                                             &&(r\ge\sqrt p),\\
     \Pr(m_i<\bar m/2)&\le Cp M^{-4}\log(2/p)+o_V(1)
                     &&(\sqrt p\log(2/p)\le M^2).
 \end{aligned}                                                       \tag{2}
$$

说明输入。$U^k,T,Q$ 的梯度高斯支配按[单点高次幂](../center/probe.md#球面单点幂)及[二次梯度](../center/dilate.md)取。$U^k$ 即使是斜轴也可在[真实场的单符号投影 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#有实际场的单符号投影)中隐掉 $T$，全图和的方差至多 $k^2V/g$。$T$ 的同一估计用纵横比较。$Q$ 的常数模式在斜轴时把 $X^2$ 换成一减所有横向平方之和，仍用单符号投影，横轴时用 $0\le\mu(X_iY_i X_jY_j)\le\mu(Y_iY_j)$，可先给定绝对值看符号。故探针要求的零频参数可取 $C/(hV)$，包括 $N=3$。

由[探针平方根界](../center/probe.md#记录)即得 (2) 第一项。$Q$ 在两种角度的两点协方差都满足
$$
   \operatorname{Cov}_\mu(Q_i,Q_j)
             \le M^2 K_{ij}+K_{ij}^2,\qquad K_{ij}=\mu(Y_iY_j).
$$
横轴情形用[同一平面两点式 (1)](../center/product.md#同一强平面中的两点二次谐波)。斜轴情形还用[同号单项式的协方差](mixed.md#斜轴的块方差)，将 $X^2-Y^2$ 的两点协方差上估成四倍 $XY$ 的对应二点。故边长约为 $1/r$ 的块平均方差至多 $C(M^2 r+r^2)+o_V(1)$，同[频率求和](../center/product.md#后验的交叉项)。预测的块平均用条件 Jensen。块内差用探针 (3)，按点平均后用平移不变性，即得 (2) 第二项。最后仿照[低尾的推导](../center/precision.md#有限图方差)，块边取 $\lceil C M^{-2}\log(2/p)\rceil$，在块内差用探针，块平均减全图平均用梯度高斯支配的次高斯尾，得到 (2) 第三项。以上右侧在特意不抽点 $i$ 时最多乘二，只需 $p\le1/2$。

## 一次撤点

取 $t=g/p\le M$，只在 $i$ 以外独立抽 $S$，令
$$
      a=g\mathbf1+t\mathbf1_{S\cup\{i\}},\qquad
      b_i=\langle W_i W_a\rangle,\qquad d_i=\langle U_i W_i W_a\rangle,
      \qquad B_{ii}=\langle Z_i W_i Z_a W_a\rangle .
$$
这里 $W_a=\sum_j a_j W_j$，$Z$ 仅指[配对标签](virtual.md#条件图和一对标签)。有
$$
 \begin{aligned}
  B_{ii}&\ge \max(m_i^4,c_0 t b_i),\qquad
      b_i\ge m_i,\qquad |d_i|\le b_i,\\
  \mathbb E[(b_i-2m_i)^2+(d_i-2q_i)^2]&\le C t M .
 \end{aligned}                                                       \tag{3}
$$
同[稀疏抽样 (5)、(6)](../center/leave.md#稀疏抽样)，给定平面 $T,W$ 以外坐标后，这个平面是非负场 $gT$ 的圆周图。特别 $g\sum_j\langle W_iW_j\rangle=m_i$，乘 $U_i$ 后右边变成 $q_i$。这里对角下界所用点 $i$ 尚未测量，真实 $U$ 场有界。关于 $S$ 的抽样误差先在完整的平面外表上计算，再用条件 Jensen，故记录的噪声方差改变不影响 (3)。

令 $F=\sum_j(U_j^2/2-c U_j)$。由[固定其余记录](../center/leave.md#固定其余记录)得到
$$
      \frac{hM}V\operatorname{Var}_\mu F
               \le C M\,\mathbb E\left[t\frac{b_i^2}{B_{ii}}
                             +\frac{(d_i-c b_i)^2}{b_i}\right].
                                                                        \tag{4}
$$
为说明适用范围，记录算子取[斜轴 (2)](tilt.md#记录边缘同时保留一阶和二阶控制)，它允许真实 $U$ 场并覆盖三分量。方差 $\sigma^2$ 固定，平方中关于噪声的高斯分部与一维权界只改变常数。测试在抽样集上改成 $\sum_{j\in S}(R_j^2/2-c R_j)$，所以一阶配对为 $\sum_{j\in S}\mathbb E[(R_j-c)b_j\partial_j\psi]$。仅对 $R_j$ 积分，常数部分给撤点后的 $d_j-c b_j$，其余部分是与 $R_j$ 的一维协方差，$c$ 消失。按上述固定其余记录的证明，一维高斯混合比值用 $e^{\pm C(1+|R_j|)}$，仍可积分。最后用方差凸性、按 $p^{-1}$ 还原抽样集并用 $h/(pt)\le\sqrt2$，便得 (4)。

在 $m_i\ge\bar m/2$ 时，(3) 使 (4) 第一项的期望至多 $C t/M$，具体地先用 $b_i^2\le 8m_i^2+2(b_i-2m_i)^2$。第二项利用
$$
  d_i-c b_i=(d_i-2q_i)-c(b_i-2m_i)+2(q_i-c\bar m)-2c(m_i-\bar m).
$$
在 $m_i<\bar m/2$ 时，两项合计至多 $C M b_i$，再用 $b_i\le C[M+(b_i-2m_i)^2/M]$。故 (2)–(4) 给出
$$
   \frac{hM}V\operatorname{Var}_\mu F
          \le C\big[t/M+p/r+M^2r+r^2+M^2\sqrt p
                             +pM^{-2}\log(2/p)\big]+o_V(1).
$$
若 $M\ge h^{1/14}$，置 $p=(h/M^2)^{2/3}$，$r=\sqrt p/M$。此时小 $h$ 满足全部限制，$r\le M^2$，而 $p M^{-2}\log(2/p)/(M\sqrt p)\le C h^{1/14}\log(2/h)$。于是两种角度都有
$$
           \frac{hM}V\operatorname{Var}_\mu F
                             \le C(hM)^{1/3}+o_V(1).
$$

## 提取纵向与变温

在斜轴式中对 $Y$ 反射取偶部，用横轴式支付球面恒等式留下的横向平方，按[斜轴的纵向提取 (11)](tilt.md#二次梯度与纵向方差)，有
$$
         \frac{A^2}{M}\, h\partial_h M\le C(hM)^{1/3}+o_V(1).
$$
$A\ge M^4$，所以 $h M^{20/3}\partial_h M\le C h^{1/3}+o_V(1)$。在 $M<h^{1/14}$ 时，左侧至多 $M^{23/3}\le h^{23/42}$，也有同一上界。对场积分后送体积，再送下端场趋零，得到 (1) 首行。

在有限图用[全温区键能方差 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#结论)，
$$
      |\partial_\beta M^{13/3}|
           \le C h^{-1/3} M^{10/3}\sqrt{\partial_h M}
           \le C h^{-2/3}+o_V(1) .
$$
在固定正场积分后送体积。前一撤场界给 $M_\beta(h)^{13/3}-m_\beta^{13/3}\le C h^{13/69}$，比较两温度时选 $h=|\beta'-\beta|^{69/59}$，即得 (1) 次行。
