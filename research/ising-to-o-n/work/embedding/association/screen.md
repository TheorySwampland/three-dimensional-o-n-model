# 带磁化权的 Ising 屏蔽不等式

设有限铁磁 Ising 图的无场自旋为 $\sigma_i=\pm1$。耦合 $J_{ij}\ge0$，无度数限制。对任意实场 $u$ 记均值和截断协方差为 $m_i(u),C_{ij}(u)$。取任意两组确定非负场 $H,h$，允许支撑重合。写 $M_i=m_i(H)$。则
$$
      \boxed{\quad
           \sum_j \sinh^2 h_j\, C_{ij}(h) M_j\le M_i .
      \quad}                                                        \tag{1}
$$
这里每项的协方差只在场 $h$ 下算，磁化只在场 $H$ 下算。常数与图、温度、支撑大小均无关。一个带噪报告足以产生它的两个场因子。

## 逐点的后验比较

在零场和 $H$ 场两种先验下用同一通道。给定 $\sigma$ 时独立报告 $\xi_j=\pm1$，令
$$
      \Pr(\xi_j=s\mid\sigma)
              =\frac{e^{s h_j \sigma_j}}{2\cosh h_j}.
$$
记两种报告律的均值算子为 $\mathbb E_0,\mathbb E_H$。后验外场分别为 $h\xi$ 和 $H+h\xi$，乘法逐点进行。由于先验和通道均保序，$H$ 场的报告律随机支配零场报告律。确实对任意递增测试，先对报告取条件期望仍是 $\sigma$ 的递增函数，再用铁磁 Ising 保序性。后者也可由单点更新的同一均匀随机数耦合及有限图收敛得到。

在固定其余报告后，将 $\xi_j$ 从负换成正。零场先验的后验均值 $m_i(h\xi)$ 的增量为
$$
            \int_{-h_j}^{h_j} C_{ij}(h\xi|_{j\mapsto s})\,ds
                  \ge 2\int_0^{h_j} C_{ij}(h|_{j\mapsto s})\,ds.
$$
此处使用[两份不同场的逐项比较](sandwich.md#两份不同场)，保留第 $j$ 个场的绝对值 $|s|$。写 $u=h|_{j\mapsto 0}$，$\alpha=m_j(u)\ge0$。由单点倾斜，
$$
 \begin{aligned}
   m_i(u+s\delta_j)-m_i(u)&=\frac{\tanh s}{1+\alpha\tanh s}C_{ij}(u),\\
   C_{ij}(u+s\delta_j)&=\frac{1-\tanh^2s}{(1+\alpha\tanh s)^2}C_{ij}(u).
 \end{aligned}
$$
故右侧恰为 $2\sinh h_j\cosh h_j(1+\alpha\tanh h_j)C_{ij}(h)$。于是
$$
          m_i(h\xi)-\sum_j \sinh h_j\cosh h_j\, C_{ij}(h)\xi_j
$$
仍递增。由后验均值的单调性及报告的随机序，
$$
 \begin{aligned}
       M_i&=\mathbb E_H m_i(H+h\xi)
                  \ge\mathbb E_H m_i(h\xi),\\
       \mathbb E_H m_i(h\xi)-\mathbb E_0 m_i(h\xi)
          &\ge\sum_j \sinh h_j\cosh h_j\, C_{ij}(h)
                    (\mathbb E_H\xi_j-\mathbb E_0\xi_j).
 \end{aligned}
$$
零场先验下 $\mathbb E_0 m_i(h\xi)=0$，报告均值之差恰是 $M_j\tanh h_j$，证得 (1)。

## 额外的正项

第一行的差也可以保留。在 $h\xi$ 上从零加至 $H$，协方差逐项至少为 $C_{ij}(h+H)$。更精确地按参数 $s\in[0,1]$ 取绝对值上界 $h+sH$，即得
$$
       M_i\ \ge\ m_i(h+H)-m_i(h)
                  +\sum_j \sinh^2 h_j\, C_{ij}(h) M_j .               \tag{2}
$$
因此即使只加一个弱场 $H=\epsilon\delta_k$，在 $\epsilon\downarrow0$ 后，令 $G_{ij}=\langle\sigma_i\sigma_j\rangle_0$，也有逐项的核不等式
$$
 \boxed{\quad
       G_{ik}-C_{ik}(h)\ge
           \sum_j C_{ij}(h)\,\sinh^2 h_j\,G_{jk}.
 \quad}                                                             \tag{3}
$$
也可把右侧两个核的次序互换。未要求它们的逆具有非正的非对角元。由 (3)，只要 $G_{ik}>0$，沿两个给定点间 $\sinh^2 h_j$ 加权的混合卷积除以 $G_{ik}$ 至多为一。

## 外部保留场的推广

给定非负场 $b$。若两先验改为 $b$ 与 $b+H$，同一证明给
$$
 \begin{aligned}
    m_i(b+H)-m_i(b)
      &\ge m_i(b+h+H)-m_i(b+h)\\
      &\quad+\sum_j C_{ij}(b+h)\sinh^2 h_j
                       [m_j(b+H)-m_j(b)] .
 \end{aligned}                                                       \tag{4}
$$
事实上第一份后验的场为 $b+h\xi$，绝对值逐点至多 $b+h$，第二份与它相差 $H$。积分时用 $|b_j+s|\le b_j+|s|$，单点倾斜的起点换成 $u=b+h|_{j\mapsto0}$，仍有 $m_j(u)\ge0$。取 $H=\epsilon\delta_k$ 再趋零，即
$$
      C_{ik}(b)-C_{ik}(b+h)
           \ge\sum_j C_{ij}(b+h)\sinh^2 h_j\, C_{jk}(b).             \tag{5}
$$
任取局部有限图的有限子图穷竭，只要式中各项的局部极限存在，所有不等式都可先将右侧非负和限制到有限集、过极限、再扩大。特别地，(1) 允许 $H$ 来自任意更大区域的全正边界，$h$ 来自当次选定的冻结振幅，不要求在改变振幅时保持不变。

## 允许先验场变号

取任意实 $b$ 和 $B\ge |b|$，令
$$
      d_j=\sinh^2 B_j-\sinh^2 b_j,\qquad
      \Delta^H_i(u)=m_i(u+H)-m_i(u).
$$
则有更强的逐项及矩阵不等式，
$$
 \boxed{\begin{aligned}
      \Delta^H_i(b)&\ge \Delta^H_i(B)+
                   \sum_j C_{ij}(B)d_j\Delta^H_j(b),\qquad H\ge0,\\
      C_{ik}(b)&\ge C_{ik}(B)+\sum_j C_{ij}(B)d_j C_{jk}(b),\\
      C(B)^{-1}&\succeq C(b)^{-1}+\operatorname{diag}(d).
 \end{aligned}}                                                      \tag{6}
$$
最后一行只在有限图上写，外场和耦合有限使自旋律有全支撑，故协方差可逆。孤立点取等号于后两行。

**不对称报告。** 可先设 $B_j>|b_j|$。写 $p_j=\tanh B_j,q_j=\tanh b_j$。给定 $\sigma$ 后独立报告，单点通道为
$$
       \Pr(\xi_j=s\mid\sigma_j=v)=
       \frac{1+s q_j/p_j}{2}\frac{1+s p_jv}{1+q_j v},
             \qquad s,v\in\{-1,1\}.
$$
两概率之和为一。作为 $v$ 的仿射函数，报告均值的斜率为
$$
     a_j=\frac{p_j^2-q_j^2}{p_j(1-q_j^2)}>0 .
$$
故通道仍保序。两先验 $b,b+H$ 的后验场恰为 $B\xi,B\xi+H$，因为分母中的 $1+q_jv$ 抵消了先验场。照 (2) 的证明，后验场变化贡献至少 $\Delta_i^H(B)$。两报告律变化贡献至少
$$
     \sum_j C_{ij}(B)\sinh B_j\cosh B_j\, a_j \Delta^H_j(b).
$$
场系数乘积正是 $d_j$。这给第一行，对 $H$ 求导给第二行。

**线性预测。** 由[协方差的半正定序](hessian.md)有 $C(b)\succeq C(|b|)$，故第三行只需处理 $b\ge0$。先验 $b$ 下，给定报告的条件协方差为 $C(B\xi)\succeq C(B)$。条件期望在均方意义下优于任何仿射预测。将报告居中再各除以 $a_j$，得到 $\sigma-m(b)$ 加一份与自旋正交、逐点互不相关的误差。其方差矩阵为对角矩阵 $D$，其中
$$
 D_{jj}=\frac{(1-q_j^2/p_j^2)(1-p_j^2)}{a_j^2}
          \,\mathbb E_b (1+q_j\sigma_j)^{-2}
       \le \frac{(1-q_j^2/p_j^2)(1-p_j^2)}{a_j^2(1-q_j^2)}
       = d_j^{-1}.
$$
这里条件方差等于两报告概率之积的四倍。因 $m_j(b)\ge q_j\ge0$，将自旋均值降到 $q_j$ 只会增大该期望。于是写 $C=C(b)$，用最优仿射预测得到
$$
 C(B)\preceq C-C(C+D)^{-1}C
     =(C^{-1}+D^{-1})^{-1}
     \preceq (C^{-1}+\operatorname{diag}(d))^{-1}.
$$
取逆即得第三行，等号场坐标用连续性补入。两种序分别给出非负路径权的逐项比较和有符号线性组合的方差比较。
