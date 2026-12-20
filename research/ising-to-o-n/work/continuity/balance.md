# 在磁源处消去带权总量

采用[有序三维 XY 的两色标记势](scalar-variance/potential.md)。温度固定，取磁化 $m(1,1)/\sqrt2$ 的零场纯态，$m>0$。本页构造一个只依赖于磁源附近的随机修正。它几乎不改变磁窗与有限预测的配对，但能把[外壳能量衰减](scalar-variance/shell.md)用在核的另一端。

记
$$
      P_{ij}=K^1_{ij}-a_i a_j C^\sigma_{ij}=P_{ji}\ge0,\qquad
      U_i(g)=R^{-2}x_i^{-1}\sum_j P_{ij}g_j,
$$
$R$ 为正整数。取 $g$ 光滑紧支，$\int_{\mathbb R^3}g=0$。先设支撑在 $(-1,1)^3$ 内，$g_i=g(i/R)$，$Q=Q_R$，$h_i=\mathbf1_{\{i\in Q\}}$。允许使用其它固定倍的盒，只改常数。$D_e$ 为[六路电阻](stem.md#四邻边的并联绕路)。

## 结论

存在只读 $Q_{3R}$ 中象限角的一致有界实系数 $\alpha_R,\gamma_R$，在所有有限阶范数中趋于 $1,0$，定义
$$
                    V_i=\alpha_R U_i(g)-\gamma_R U_i(h).
$$
则以下三项成立。

* 在任意固定倍 $R$ 的盒内，$V-U(g)$ 在格点计数乘 $R^{-3}$ 与角律的乘积测度下，在所有有限阶范数中趋零。
* 对给定全部象限角的条件期望记作 $\lambda_t$。若 $G_R=\lambda_t H_R$，其中 $H_R$ 为光滑有界的有限真自旋读数，$\sup_R\|H_R\|_p<\infty$ 对每个有限 $p$ 成立，则
$$
 \begin{split}
 R^{-1/2}\sum_i \mu[v_iV_i\partial_i G_R]
     &=\sqrt2\,\nu[G_R\Phi_R(g)]\\
     &\quad-R^{-1/2}\sum_i\mu\!\left[
       N_i(\alpha_R c_i(g)-\gamma_R c_i(h))\partial_i G_R\right]+o(1),
                                                        \tag{1}\\
 c_i(g)&=R^{-2}\sum_j a_j C^\sigma_{ij}g_j,\qquad
       \Phi_R(g)=R^{-5/2}\sum_i g_iY_i,\quad
       Y_i=(s_i^2-s_i^1)/\sqrt2 .
 \end{split}
$$
* 以边长 $R$ 的半开格点立方体 $B$ 平铺，对 $L_0\le L\le R^{2+1/100}$，记 $\mathscr B_L$ 为接触 $LR\le |i|_\infty\le2LR$ 的盒子。$L_0$ 充分大且固定。存在 $\delta>0$ 使
$$
       \boxed{\qquad
          \sum_{B\in\mathscr B_L}
             \mu\left|R^{-3}\sum_{i\in B}x_i V_i\right|^2
                                      \le C L^{-\delta}.
       \qquad}                                                       \tag{2}
$$
该结论对外壳半径乘固定常数不变。在 (1) 中第二行的短程项对[截面预测](scalar-variance/slice.md)可略去，具体见下文的应用。

## 选择系数

在 $Q_{2R}$ 内用正符号边界，即将所有外邻的两色符号钉正，振幅保留原值。把由此得到的量记上横线，特别有 $\bar x_i\ge x_i,\bar y_i\ge y_i$。令 $\bar D_e$ 同样按六条路径取最小的串联电阻再加一。记
$$
           \bar a=R^{-3}\sum_Q \bar x_i,\qquad
           \bar b=R^{-3}\sum_Q g_i\bar x_i,\qquad
           \bar d= R^{-3}\sum_{e\subset Q}\bar D_e ,
$$
并以 $a,b,d$ 表示不用钉扎的三项平均，仅在本节使用这三个无下标的字母。取固定的 $c>0$ 充分小、$C_0$ 充分大。用光滑函数 $0\le\psi\le1$，要求在 $\bar a\ge 2c,\bar d\le C_0$ 时为一，在 $\bar a\le c$ 或 $\bar d\ge2C_0$ 时为零，导数有界。置
$$
      \alpha_R=\psi(\bar a,\bar d),\qquad
      \gamma_R=\psi(\bar a,\bar d)\,\bar b/\bar a .
                                                                    \tag{3}
$$
零分母按零延拓。只需考虑 $R$ 足够大。按[正钉扎和条件协方差](scalar-variance/field.md#正钉扎的代价)，$Q$ 及其固定步邻域内 $\bar x_i-x_i,\bar y_i-y_i$ 的一阶范数都是 $O(e^{-c'R^{1/4}})$。同一区域内 $0\le D_e-\bar D_e\le D_e$。其一阶范数也有这种尾界，常数可变。确实，先限制最小串联电阻的未钉扎值至多 $M$ 并且所有候选电导的改变量至多 $M^{-3}$。钉扎后使最小值达到的每条路上各电导至少 $1/M$，故这一条路上前后电阻差至多 $C/M$。补集由 $D_e$ 的稍高于一次的矩和电导差的一阶矩控制，取 $M=e^{c''R^{1/4}}$ 且 $c''$ 充分小即可。

由遍历性，$a$ 趋于 $8m/\sqrt2$，$b$ 趋于零，$d$ 趋于有限常数。因而 (3) 有所需极限，且若用 $a,b,d$ 替代，系数在所有固定阶范数中的改变量比任意负次幂小。第一项结论现在由[单点任意阶矩](scalar-variance/shell.md#一两种空间梯度及局部高矩)及 Hölder 得到。

## 角度分部积分中的代价

有某个 $p>1$ 使
$$
    \|a_k b_k\,\partial_k\alpha_R\|_p
       +\|a_k b_k\,\partial_k\gamma_R\|_p
             \le C R^{-3}\mathbf1_{\{k\in Q_{3R}\}} .              \tag{4}
$$
对 $\bar x_i,\bar y_i$ 用[局部导数尾 (5)](sensitivity.md#二局部导数及其尾)的证明即可。其证明适用于钉正边界，因为有限内区的符号截断二点由全格截断二点支配，$\bar x_i,\bar y_i$ 的小值事件也只会变小。对接触外邻的角度求导时，固定正号使得分只读相应内邻。特别
$$
      \|a_k b_k\,\partial_k\log\bar x_i\|_q+
      \|a_k b_k\,\partial_k\log\bar y_i\|_q
                 \le C_q e^{-c_q |i-k|^{1/4}}
$$
对每个固定 $q<\infty$ 成立。对一条路的串联电阻取对数微分，上界只需这条路上各点两种对数导数绝对值之和。取有限条路的最小值保留同样的弱导数估计，故
$$
        \|a_k b_k\,\partial_k\bar D_e\|_p
                       \le C e^{-c'\operatorname{dist}(k,e)^{1/4}}
$$
由 $\bar D_e\le D_e$ 的高于一次的矩及 Hölder 得到。求和证明 (4)。

对 $B=g,h$，原输运速度 $T_i(B)=v_i U_i(B)+N_i c_i(B)$ 满足
$$
       \sup_{R,i}\|T_i(B)/(a_i b_i)\|_q<\infty
                                   \qquad(1\le q<\infty).
$$
除单点势矩和 $M_i\le C a_i,\ N_i\le C b_i$ 外，只须用
$$
       \|c_i(B)/a_i\|_q\le
             C_q R^{-2} e^{-c_q\operatorname{dist}(i,Q)^{1/4}}.
$$
对 $j\ne i$，有 $C^\sigma_{ij}\le C a_i$，这是对第 $i$ 点按邻居作条件期望，用单点平均至多 $6\beta a_i$ 的绝对值界。再按 $a_i$ 小于或大于 $e^{-\epsilon |i-j|^{1/4}}$ 分开，小值用单点密度界，另一部分用符号协方差的尾，得到 $C^\sigma_{ij}/a_i$ 的任意阶范数关于距离可和。对角项在 $c_i$ 中自带 $a_i$。

将[标记势 (3)](scalar-variance/potential.md)分别用于 $\alpha_R G_R,\gamma_R G_R$，两式相减。导数落在系数上的总代价由 (4) 及速度界至多为 $C R^{-1/2}$，这里对 $G_R$ 用一个充分大的固定阶矩。磁窗有一致四阶界，故右边可将系数改为其极限值，证明 (1)。

说明分部公式在此处的使用。对固定 $R$，系数只用有限组角，在开角盒中局部 Lipschitz 且有界，可以先在所有端面附近作截断再光滑逼近。截断层的导数代价由 $T_i/(a_i b_i)$ 的矩及单点密度有界趋于零。对紧内区使用普通 Sobolev 逼近，在给定其余角时有限组角有上下一致的密度界，常数可依赖 $R$。$G_R$ 可按[短程扣除的末段](scalar-variance/potential.md#五零场的实际标记路)用钉正符号的有限柱函数逼近，对固定 $R$ 其导数在支撑远处可和。因而乘积的公式也成立。

## 在源槽使用空间能量

由前述替换界，证明 (2) 时可用未截断的 $a,b,d$ 计算两个系数，记所取的系数为 $\alpha,\gamma$。因此在二者不同时为零时，有
$$
      \sum_{j\in Q} x_j(\alpha g_j-\gamma)=0,\qquad
                   \sum_{e\subset Q} D_e\le 2 C_0 R^3 .             \tag{5}
$$
对每个 $B$，令 $u^B_j=U_j(\mathbf1_B)$，仍取同样的 $R^{-2}$ 定标。核对称性给
$$
 \begin{aligned}
    R^{-3}\sum_{i\in B} x_i\,(\alpha U_i(g)-\gamma U_i(h))
          &= R^{-3}\sum_{j\in Q}x_j(\alpha g_j-\gamma)u^B_j\\
          &= R^{-3}\sum_{j\in Q}x_j(\alpha g_j-\gamma)
                                       (u^B_j-\langle u^B\rangle_Q).
 \end{aligned}
$$
$\langle\cdot\rangle_Q$ 是普通算术平均。用立方盒的一阶 Poincaré 不等式，绝对值至多
$C R^{-2}\sum_{e\subset Q} |\nabla_e u^B|$。这条初等不等式直接对两点差取平均，并沿三个坐标的最短路计数即得。按 (5) 及[绕路估计](stem.md#四邻边的并联绕路)，它的平方至多
$$
                    \frac C R\sum_{e\subset Q_{R+2}}
                                      c_e |\nabla_e u^B|^2 ,
     \qquad c_e=\beta(x_i y_j+x_j y_i)\quad(e=\{i,j\}).
$$
取期望，将每个 $B$ 平移回同一个参考盒，再对所有 $B\in\mathscr B_L$ 求和。平移后的能量窗在距参考盒 $LR$ 的固定倍外壳内，重数有绝对上界。于是由[外壳能量 (2)](scalar-variance/shell.md)得到 (2)。恢复系数 (3) 的误差可忽略，因为盒数至多为 $C L^3$，只按 $R$ 的固定幂增长。

这里若只取确定的零和 $g$，并不能在使用核对称性后减去第二行的常数。正是 $x$ 加权的精确消去使得估计仅需外壳能量。
