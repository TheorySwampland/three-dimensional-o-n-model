# 零绕数概率直接控制整盒模长缺口

研究推导，待复核。沿用[四段路径与反集中](spread.md)的任意偶边长周期盒、$N\ge2$、$\beta>0$、时间轴、$M,B,b,W$。令
$$
       p_q=\Pr(W=q),\quad
       d_L=\frac{\widehat G(2\pi e_1/L)}{\chi_L},\qquad
       \nu(a)=\mathbb E\min\big(1,(B/a-1)^2\big).
$$
$p_0$ 在这里是概率。显然 $p_0=\max_q p_q$，因为其 Fourier 变换是实角偏移的正配分比。

## 结论

对任意 $a>0$，有
$$
 \boxed{\begin{aligned}
          p_0^2 &\le C_N\big(d_L+\Pr(B<b/4)\big),\\
          d_L+\Pr(B<b/4)&\le C_N\sqrt{\nu(a)} .
 \end{aligned}}                                                       \tag{1}
$$
因此[首根和首驻点缺口](gap.md)有更强的统一下界
$$
 \boxed{\qquad
      \min\!\left(\Delta_L,E_L,\frac{\operatorname{Var} B}{b^2}\right)
          \ \ge\ c_N p_0^4
          \ \ge\ \frac{c_N'}{(1+\mathbb E W^2)^2}.
        \qquad}                                                     \tag{2}
$$
第一步用[单球面曲线 (4)](gap.md#单球面曲线)并在三项中分别取 $a=q_1^2/(V r_1)^2,\ p_1^2/(V u_1)^2,\ b$，这里前两个分子分别为单球面首根和正驻点的平方，符号 $p_1$ 只在该处按所引页解释。第二步用二阶矩与 $p_q\le p_0$。对于 $\Delta_L$，若先得到 $\Delta_L/(1-\Delta_L)\ge c_N p_0^4$，再用 $p_0\le1$ 即可。实际有序温度上由[绕数局部极限](../thermal/winding.md)及[缺口展开 (3)](gap.md#任意温度的下界)，三项都与 $p_0^4$ 同阶。故 (2) 左侧的幂次不能再减小。

## 用半环和控制四段方向

先证 (1) 第二行。只需考虑 $\nu(a)$ 充分小。由[四阶矩界](spread.md#最低非零格频)及 Cauchy，
$$
                  |b-a|\le C_N(a+b)\sqrt{\nu(a)} ,
$$
故 $b/a$ 接近一，且 $\Pr(B<b/4)\le C_N\nu(a)$。给定两个对置自旋层，半环向量 $X,Y$ 条件独立同分布，$X+Y=M$。再条件独立取一份 $Z$。由
$$
                   2X=(X+Y)+(X+Z)-(Y+Z)
$$
得 $\mathbb E|X|^4\le C_N b^2$ 和 $\Pr(|X|>3\sqrt a)\le 3\nu(a)$。令 $X'=X\mathbf1_{\{|X|\le3\sqrt a\}}$，同样取 $Y'$。则
$$
          \mathbb E (|X'+Y'|^2-a)^2\le C a^2\nu(a) .
$$
在上述端点下，记 $D$ 为 $X'$ 的条件协方差矩阵。将 $X',Y'$ 分别中心化，模平方中的混合项与单变量项条件正交，因此其条件方差至少为 $4\operatorname{tr}(D^2)\ge 4(\operatorname{tr}D)^2/N$。由此 $\mathbb E|X'-Y'|^2=2\mathbb E\operatorname{tr}D\le C_N a\sqrt{\nu(a)}$。删去的部分用四阶矩和概率界，得到
$$
                    \mathbb E|X-Y|^2\le C_N b\sqrt{\nu(a)} .
$$
半环差在第一个时间频率的归一 Fourier 系数模为 $2\cot(\pi/L)/L$，一致离零。按谱非负即得 $d_L\le C_N\sqrt{\nu(a)}$。

再用[四段路径](spread.md#从四段路径检测绕数)的向量 $Q_j$，写 $n_j=Q_j/|Q_j|$，零点任意定义，因为该事件概率为零。归一化 $4Q_j-M$ 的时间权重均值零且有界，故同该页末节的谱比较有 $\mathbb E|4Q_j-M|^2\le C b d_L$。当 $B\ge b/4$，归一化为单位向量后至多付 $C/\sqrt b$ 的 Lipschitz 因子，故
$$
       \delta:=\max_{j,l}\mathbb E|n_j-n_l|^2
                         \le C(d_L+\Pr(B<b/4)).                     \tag{3}
$$
剩下证明 $p_0\le C_N\sqrt\delta$。下面使用全部 $N$ 个方向坐标，避免直接除以某一二维投影的长度。

## 四段核的一次向量插入

用[四段核 (5) 的证明](spread.md#从四段路径检测绕数)中空白段核 $A$。对两端层空间的直和写
$$
       T=\begin{pmatrix}0&A\\ A^*&0\end{pmatrix},\qquad
       D_i=\begin{pmatrix}0&F_i\\ F_i^*&0\end{pmatrix},
                  \qquad 1\le i\le N .
$$
$F_i$ 是在从第一层空间到另一层的相同四分之一段上插入方向第 $i$ 分量的核。反向路径按时间反射给出伴随。若两层空间相同也取直和。$T$ 为这里的四段算子，逐点非负，不需要作为算子半正定。写 $Z_*=\operatorname{Tr}T^4=2 Z$，$\Pi_q$ 为直和上的荷投影。因 $A$ 交织整体转动，$\|\Pi_q T^2\|_2^2=Z_* p_q$。本节范数下标二指 Hilbert–Schmidt 范数。

令 $B_0=\sum_i D_i^2$。有
$$
 \begin{aligned}
       \|T^2-B_0\|_2^2&\le C\delta Z_*,\\
       \sum_i\|[T,D_i]\|_2^2&\le C\delta Z_*,\\
       \|D_1D_2-D_2D_1\|_2^2&\le C\delta Z_* .
 \end{aligned}                                                       \tag{4}
$$
事实上 $|B_0(x,y)|\le T^2(x,y)$，因路径积分中被积量为相邻两段单位方向的点积。故第一项至多 $2\operatorname{Tr}T^2(T^2-B_0)$，即相邻方向的均方差乘 $Z_*$，取两种起点平均。第二行左侧是
$$
       2\operatorname{Tr}T^2 B_0-2\sum_i\operatorname{Tr}T D_i T D_i .
$$
第一迹至多 $Z_*$，第二个迹和为 $Z_*$ 乘相对两段方向的平均点积。最后一行在两段上插入相邻方向的平面行列式，模不超过方向差。平方迹按两份对面半环上的行列式乘积计算，Cauchy 即得。

## 带荷分量

置 $D_+=D_1+\mathrm iD_2,\ D_-=D_+^*$，选荷正号使 $D_+$ 升一荷。定义
$$
      b_q^+=Z_*^{-1}\|\Pi_q T D_+\|_2^2,\qquad
      b_q^-=Z_*^{-1}\|\Pi_q T D_-\|_2^2 .
$$
两列的总和都至多二，因为 $\sum_i\|T D_i\|_2^2=\operatorname{Tr}T^2 B_0\le Z_*$。有
$$
   \sum_q |b_q^+-b_{q-1}^-|+\sum_q|b_q^+-b_q^-|\le C\sqrt\delta .
                                                                    \tag{5}
$$
首和比较 $\Pi_q TD_+$ 与 $\Pi_q D_+T$，后一核的范数等于 $\|\Pi_{q-1}TD_-\|_2$，用 (4) 次行及 Cauchy。第二和对每项取绝对值的符号 $\varepsilon_q$，按迹写成
$$
        Z_*^{-1}\operatorname{Tr}
                    \left(\sum_q\varepsilon_q\Pi_q\right)
                       T^2(D_+D_- -D_-D_+).
$$
此处括号内算子范数至多一，故 (4) 末行足够。由 (5) 的总变差界，$b_0^\pm\le C\sqrt\delta$，从而
$$
      \sum_{i=1,2}\big(\|\Pi_0 T D_i\|_2^2+\|T D_i\Pi_0\|_2^2\big)
                                          \le C Z_*\sqrt\delta .     \tag{6}
$$
右乘 $\Pi_0$ 的部分也可由取伴随后用 (4) 的交换子界得到。

## 零荷上的其余分量

对任一 $a\ge3$，限制到内轴 $1,2,a$ 的 $SO(3)$。三个算子 $C_i=T D_i$ 按向量变换，且 $C_a$ 保持平面荷。证明
$$
           \|\Pi_0 C_a\|_2^2
              \le C\sum_{i=1,2}
                   \big(\|\Pi_0 C_i\|_2^2+\|C_i\Pi_0\|_2^2\big).     \tag{7}
$$
将层空间按此紧群分成正交不可约副本，逐对副本计算。源与目标的角动量分别为整数 $l,k$，以 $|l,m\rangle$ 等表示沿 $a$ 轴的标准荷基。使用基本升降式
$$
               J_+|l,m\rangle=
                    \sqrt{l(l+1)-m(m+1)}\,|l,m+1\rangle .
$$
记 $L_*=\sqrt{l(l+1)},\ K_*=\sqrt{k(k+1)}$，并写
$$
     x=\langle k,0|C_a|l,0\rangle,\qquad
     y=\langle k,1|C_a|l,1\rangle,
$$
若正一荷不存在取 $y=0$。当 $l=k$ 时，绕第一轴转 $\pi$ 使两个零荷向量均乘 $(-1)^l$，而 $C_a$ 变号，故 $x=0$。若 $l\ne k$，用向量关系 $[J_\pm,C_a]=\mp(C_1\pm\mathrm i C_2)$，得到
$$
 \begin{aligned}
       K_* x-L_* y&=-\langle k,1|C_1+\mathrm iC_2|l,0\rangle,\\
       K_* y-L_* x&= \langle k,0|C_1-\mathrm iC_2|l,1\rangle .
 \end{aligned}
$$
缺失的基向量仍取零。因 $|K_*-L_*|\ge1$，两式相加相减即可将 $|x|^2$ 控制在右端两个模平方和的常数倍内。对所有副本对相加得 (7)。只在有限维表示间使用生成元，没有对无限维核求无界算子导数。

由 (6)、(7)，
$$
 \begin{aligned}
      p_0 &= Z_*^{-1}\operatorname{Tr}\Pi_0 T^4\\
           &\le Z_*^{-1}\sum_i\|\Pi_0 T D_i\|_2^2
                       + Z_*^{-1}\|\Pi_0 T^2\|_2\,\|T^2-B_0\|_2
             \le C_N\sqrt\delta .
 \end{aligned}
$$
$N=2$ 时直接跳过 (7)。合用 (3) 证明 (1)。以上估计均为同一真实格盒内的有限尺度式，没有用到零磁化或有序相假设。
