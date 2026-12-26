# 真实角流的 Wick 指数与全阶内部 Ward 等式

**条件定理，研究推导待复核。** 取[原格内部旋转的共同生成泛函](../screen/source.md)中的三维自由 XY、$\beta_\chi$、标准柱曲率界和格边线积分 $a_e(A)$。写 $b_e=\beta_\chi E\cos D_e\theta$，注意它与磁单位 $b_L=(L^3 X_L)^{-1/2}$ 不同。取
$$
    M_L(f)=b_L\sum_x f(x/L)\cdot s_x,\quad
    \mathcal W_L(A,f)= E\exp\left[
         M_L(f)+\sum_e a_e(A)j_e-\tfrac12\sum_e b_e a_e(A)^2
                             \right].
$$
系数可为复数，平方是双线性的。设 $\mathcal Z_L$ 是该文用 $\cos(D_e\theta-a_e(A))$ 定义的相位泛函。则在支撑固定、$\|A\|_{C^1}+\|f\|_\infty$ 有界的集合上，
$$
                  \boxed{\quad
            |\mathcal W_L(A,f)-\mathcal Z_L(A,f)|\le C L^{-\epsilon}
                        \quad}                                      \tag{1}
$$
其中 $\epsilon>0$ 可取[磁二点严格幂](../../large-charge/magneticpower.md)的增益。每个固定阶的混合方向导数也有同阶误差。这里没有先选格距子列。

由此沿[相位泛函的共同子列](../screen/source.md#两种源)，以真实角流的**普通乘积**和一项确定的同键二阶减法即得相同的混合分布。具体地对标号为 $1,\ldots,k$ 的流窗，记
$$
                J_i=\sum_e a_e(A_i)j_e,\qquad
                B_{il}=\sum_e b_e a_e(A_i)a_e(A_l).
$$
可把相位导数中的流词换为
$$
      \boxed{\quad
           \sum_{P}\ \prod_{\{i,l\}\in P}(-B_{il})
                               \prod_{i\notin V(P)}J_i ,
          \quad}                                                     \tag{2}
$$
其中 $P$ 取全部部分匹配。允许同时乘任意固定多个重叠磁窗。$B$ 只减去同键项，不减去相隔两键的真实协方差。因而所得二阶极限一般不为零。这一替换给[含接触的内部 Ward 等式](../screen/source.md#任意重叠时的内部-ward-等式)及[联合重构](../screen/reconstruction.md)相同的核。本文没有将 (2) 断言为未取期望时的紧随机变量。

## 复相位与重数

先用有限自由图，令 $J_e$ 为原耦合并取本图 $b_e=J_e E\cos D_e\theta$。把磁源各点的指数展开为两种荷腿，系数逐项取模后由同向正场
$$
                 h_x=b_L(|f^1(x/L)|+|f^2(x/L)|)
$$
的相应系数上盖。无偏移时以此正场的有向边展开归一成概率，记原键的总次数为 $N_e$，两向次数之差为 $I_e$，方向按 $\exp(\mathrm i D_e\theta)$ 记为正。$Z(h)/Z(0)\le C$ 由 Wick。角变量积分后保留各点的守恒约束，场腿也计入。

取 $a=a_e(A)$，充分大 $L$ 时 $|a|\le C/L$。插入 $\exp(a j_e)$ 后，两种方向的系数分别乘以 $1-\mathrm i a$ 及 $1+\mathrm i a$，即
$$
                1\mp\mathrm i a
                   =\exp[q(a)\mp\mathrm i\phi(a)],
     \qquad q(a)=\tfrac12\log(1+a^2),\qquad \phi(a)=\arctan a
$$
取原点的解析支。相位偏移则分别乘 $e^{\mp\mathrm i a}$。故
$$
 \begin{aligned}
   |\mathcal W_L(A,f)-\mathcal Z_L(A,f)|
      &\le C E_h\left[e^{\sum_e\Im a_e I_e}|e^U-1|\right],\\
   U&=\sum_e(q(a_e)N_e-b_e a_e^2/2)
                           -\mathrm i\sum_e(\phi(a_e)-a_e) I_e .
 \end{aligned}                                                       \tag{3}
$$
第一式中 $a_e=a_e(A)$。$E_h$ 为上述计数概率。关键在于先保留净流符号，再对磁源腿系数取模。

## 次数与净量的误差

任取实表 $w$，支在同一盒上，$|w_e|\le C/L^2$。对 $|t|\le c L^\epsilon$ 有
$$
       E_h\exp\left[t\sum_e w_e(N_e-b_e)\right]\le C' .             \tag{4}
$$
事实上次数倾斜把边强改成 $J_e e^{tw_e}$。令 $u_e=J_e(e^{tw_e}-1)$，则
$$
           \left|\sum_e(u_e E C_e-tw_e b_e)\right|
                                  \le C t^2/L\le C',
             \qquad C_e=\cos D_e\theta .
$$
在原角积分里对中心化能量及正场指数用 Cauchy，并用[能量行列式界 (4)–(5)](compensation.md#无符号限制的键能量指数矩)。$c$ 足够小即可。分母 $Z(h)/Z(0)$ 至少一。此处没有用改变耦合后模型的临界估计。

另对实表 $v$，$|v_e|\le C/L^3$，按角积分直接取模得
$$
            E_h e^{t v\cdot I}
                     \le \exp\sum_e J_e(\cosh(tv_e)-1)
                     \le C' \qquad (|t|\le L^{3/2}).
$$
确实 $\Re\cos(D_e\theta-\mathrm i t v_e)=\cos D_e\theta\cosh(tv_e)$。因 $q(a)=a^2/2+O(|a|^4)$，$\phi(a)=a+O(|a|^3)$，对实虚部分别使用以上两个估计，得
$$
                      \|U\|_{\psi_1(E_h)}\le C L^{-\epsilon}.
$$
从而 $\|e^U-1\|_{L^2(E_h)}\le C L^{-\epsilon}$。在 (3) 只剩一项正场净流的指数矩，按[允许重叠的流压强 (1)](../screen/touch.md#结论)一致有界。Cauchy 给出 (1)。固定 $L$ 后送自由极限，所有比较均保留。沿任意固定多个方向取复参数，在稍大的有界集用 Cauchy 积分即得导数版本，以及 (2)。

若所有 $a_e$ 都是实数，(3) 右端的第一因子为一，无需柱曲率或格差上界。这时甚至有[整张自旋表的变分](compensation.md)。若 $\Im a_e$ 是某个实格函数 $\xi$ 的梯度，且 $\|\xi\|_\infty$ 有界，同样无需柱曲率。由守恒，$\Im a\cdot I$ 只剩场腿上的带号 $\xi$ 之和，其两倍指数矩可由把 $h$ 乘 $e^{2\|\xi\|_\infty}$ 后的配分比上盖，仍由 Wick 控制。特别纯梯度方向的任意固定阶内部荷恒等式可这样单独传递。
