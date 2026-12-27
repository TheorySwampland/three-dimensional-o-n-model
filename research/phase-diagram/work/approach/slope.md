# 有序点的易面临界斜率与临界线外侧的真实磁化率

研究推导，待复核。三维最近邻，$N=3,4$。用[真实磁化剖面](profile.md)记号，$\kappa\to\beta$，$m=m_*(\beta)>0$，$b=b_1(\beta)>0$，$u=0$。场 $h Z$ 在被动轴上，活动场为零。取任意 $h\downarrow0$、$q=\gamma-\kappa\ge0$ 满足 $q/h\to v$ 非负有限，写 $\chi_L=E[X_0\sum_x X_x]$。结论是
$$
     \boxed{\qquad
          \lim_{h\downarrow0}\ \lim_{L\to\infty} h\chi_L
                  =
                   \begin{cases}
                    m^2/(m-6bv),& 6bv<m,\\
                    +\infty,& 6bv\ge m .
                   \end{cases}
                \qquad}                                           \tag{1}
$$
内极限可以分别读成上、下极限，外极限后结果相同。若 $6bv<m$，则对所有充分小的 $h$ **实际无序**，$\mathcal M(\kappa+q,\kappa,0,h)=0$。因此活动键临界线满足
$$
                   \boxed{\qquad
           \lim_{\kappa\to\beta,\ h\downarrow0}
                         \frac{Q_h(\kappa)}h=\frac{m}{6b}.
                              \qquad}                              \tag{2}
$$
若 $Q_h$ 定义只取 $\gamma\ge\kappa$，此式正适用。极限在有序紧区间一致，(1) 的有限值情形另需与 $6bv=m$ 有固定间隔。两式均不要求[易面假设 (A)](gate.md)。对任意固定 $N\ge3$，在不用 $Q_h$ 的单调性时，关于磁化率的证明同样只用两根共同最强的轴和下列各向同性输入。

## 先在 $h\chi_L$ 有界的序列上识别极限

固定一列 $(\kappa_n,h_n,q_n)$ 满足上述条件，先设 $6bv\le m$。每个 $n$ 允许取 $L\to\infty$ 的一列偶周期，并在该列中把 $q_n$ 换成趋于 $q_n$ 的 $q_{n,L}\ge0$。取沿此列 $h_n\chi_L\to s_n$，假设 $s_n$ 有共同有限上界。缩取局部聚点 $\pi_n$。将证明
$$
                     (1-6bv/m)s_n=m+o(1).                          \tag{3}
$$
特别在等号情形根本不存在这样的列。

由[变分选向](profile.md#任意固定比例的极限)，$\pi_n$ 的局部极限必为 $\beta$ 处沿 $+Z$ 的纯态 $\nu$。等号时方向最大值仍唯一。各向同性参考图 $\kappa_n,h_n$ 的极限同为 $\nu$。因此[场路熵 (2)](entropy.md#结论)给出
$$
        \lim_{A\to\infty}\limsup_n\limsup_{L\to\infty}
              h_n\sum_{|x|_\infty>A/\sqrt{h_n}} E X_0X_x =0 .       \tag{4}
$$
这里各内极限总沿已选列。另对 $i$ 置
$$
                  U_i=X_i\left(\frac16\sum_{j\sim i}Z_j-b/m\right).
$$
给定所有非 $X$ 分量，$X$ 符号为零场铁磁 Ising，故
$$
    |E U_i X_j|+|E U_i U_j|\le C E X_iX_j .                         \tag{5}
$$
相同的界也可对任一固定有限个平移求平均。

## 把旋转导数相消传到整个扩散尺度

记 $U^{(l)}$ 为中心在零、半径 $l$ 立方体内 $U_i$ 的平均。在 $\nu$ 中各共同旋转一阶均值为零，因将 $X$ 转向 $Z$ 后第一项的一阶均值为 $b$，第二项为 $-b$，其余转动方向由横向反号得到。因此
$$
                       \|\ U^{(l)}\ \|_{L^2(\nu)}\le C/l            \tag{6}
$$
由[两阶旋转涨落 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md)的第二行。只需此处严格好于 $l^{-1/2}$。

各固定 $n$ 上 $K_n(x)=\pi_n X_0 X_x$ 非负，行和至多 $s_n/h_n$。由 (5)，$U^{(l)}$ 与 $X_0$ 各自的相关函数均绝对可和，因而可用[整层预测 (2)](../../../ising-to-o-n/work/continuity/prediction.md#结论)给
$$
       |\pi_n U^{(l)}X_x|
               \le C\frac{\sqrt{l}}{|x|_\infty}
                              \|U^{(l)}\|_{L^2(\pi_n)}
                          \qquad (|x|_\infty\ge 8(l+2)) .           \tag{7}
$$
说明适用条件。周期极限有三族反射正性、立方对称与[同一联合谱锥](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)。所引整层预测的混合条件只用于使每个所读反射量的能量零原子消失，见[空带边缘](../../../ising-to-o-n/work/continuity/prediction.md#空带边缘的一个正测度)。此处两量都关于各坐标反射偶，(5) 与行和即够。取近反射面距离分别为 $l+2$ 和一，反射平方由普通二阶矩支付。没有对 $\pi_n$ 的全体局部量假设混合。

由平移不变性，$h_n\sum_x E U_0 X_x$ 可把 $U_0$ 换为 $U^{(l)}$。固定 $A,l$，先对 $|x|_\infty\le A/\sqrt{h_n}$ 取体极限，再用 (7) 求和，最后在 $n$ 上取上极限。绝对值至多 $C A^2\sqrt l\,\|U^{(l)}\|_{L^2(\nu)}$，固定内域项消失。尾部由 (4)、(5) 支付，固定 $l$ 时可将尾部起点改成 $A/(2\sqrt{h_n})$，常数与 $l$ 无关。先送 $l$ 至无穷用 (6)，再送 $A$ 至无穷，得到
$$
                 \limsup_n\limsup_{L\to\infty}
                            h_n\left|\sum_x E U_0 X_x\right|=0 .
$$
代回[真实 Ward 式 (3)](../stream/torque.md#带有方向的-ward-式)
$$
            (h_n-6q_{n,L}b/m)\chi_L
                       = E Z_0+6q_{n,L}\sum_x E U_0 X_x
$$
就证得 (3)。

## 不预设行和有界

若 $6bv<m$，取 $B>\max\{1,m^2/(m-6bv)\}$。若沿子列有 $\limsup_L h_n\chi_L>B$，在每个超过 $B$ 的周期上从 $q=0$ 连续升到 $q_n$。初值 $h_n\chi_L=E_0 Z_0\le1$，故在某个中间 $q_{n,L}$ 恰取 $B$。先在每个 $n$ 取体积子列使中间参数收敛，再在 $n$ 上缩取极限比 $v'\le v$。上节给 $B=m^2/(m-6bv')$，矛盾。故两次极限中的行和有界，再用 (3) 即得 (1)。由[活动场割线](../stream/torque.md#保留被动场和撤去被动场)，固定充分小的 $h$ 时 $\limsup_L\chi_L<\infty$ 已推出 $\mathcal M=0$。

$6bv=m$ 时任一有界子列都会与 (3) 矛盾。$6bv>m$ 时[剖面 (1)](profile.md#任意固定比例的极限)给实际磁化有固定正底，故任一足够小的 $h$ 上 $\liminf_L \chi_L=\infty$，仍由同一割线。最后让 $v$ 从两侧趋于 $m/(6b)$ 即得 (2)，这里使用三、四分量的活动键单调性。

这是关于正场临界线的一阶式。它不控制有序点趋于零磁化时所需的 $h$ 多小，也没有给出逆温度导数的符号。
