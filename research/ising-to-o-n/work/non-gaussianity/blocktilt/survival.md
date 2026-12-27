# 任意弱二荷在有号报告后的最高磁阶

**研究推导，待复核。** 取[有号高斯回归](../forecast/complex.md#结论)的三维最近邻零场球面，固定整数 $N\ge3$，原温度偶周期热力学极限，W 及 $3/2<\rho<2$ 的宽二荷纪录。这里把外插入换成按自身二阶磁响应归一的量，允许这份响应非常小。只需它的初始二阶张量有界，逐记录的整张高阶收敛不是输入。

## 结论

内尺度 $r$，$n=r^3$，$z_i=s_i^1+\mathrm i s_i^2$，$S_i=z_i/\sqrt{g_r}$，$g_r=\pi[z_0\bar z_{r e_1}]$，$K_{ij}=\pi[S_i\bar S_j]$。用 $S(f),\bar S(f)$ 表直接格点和。取任意非零非负有限窗 $W$，不要求在固定内盒中。给定 $\lambda>0$，可随格距趋零。置
$$
      V=-\mathrm i S(W),\qquad F=V^2/\lambda,\qquad
      D(f,h)=\frac1{2\lambda}\pi[S(W)^2\bar S(f)\bar S(h)] .
$$
在固定倍数内盒 $I$ 上假设
$$
                       n^{-2}\sum_{i,j\in I} D(i,j)^2\lesssim1,    \tag{1}
$$
其中 $D(i,j)$ 取两个单位点质量。用[不对称报告 (2)](unbalanced.md#允许两根轴的复报告)的两份非负有界权 $c^\pm$，支于 $I$。即报告信号为
$$
     \mathcal V_i=\mathrm i(c_i^+\bar S_i-c_i^- S_i)/\sqrt{2n},
   \qquad
     \Gamma_t=I_{\rm mat}+\tfrac t{2n}(c^+Kc^-+c^-Kc^+).
$$
假设 $\Gamma_1\succeq c I_{\rm mat}$，$c>0$ 固定。$c^\pm$ 也表示对角阵。对 $I$ 中任意非负窗 $f,h$，只要求 $n\sum_i(f_i^2+h_i^2)\lesssim1$，有
$$
  \boxed{\quad
        \liminf_r D(Tf,Th)\ge0,\qquad
           T=I_{\rm mat}-\frac1{2n}c^+\Gamma_1^{-1}c^- K .
          \quad}                                                    \tag{2}
$$
此式是相对的，未放大 $\lambda$。不同于[小剂量定理](reach.md)，不再需要关于 $c_i^\pm$ 的小量条件。

## 保留一份负的均值

令 $U$ 为 $I$ 上的两轴列 $(-\mathrm i\sqrt2\,s^1,\sqrt2\,s^2)/\sqrt{n g_r}$，$A=\pi[UU^\top],\ \mathcal V=B U$，则 $B$ 为一致有界实矩阵。沿剂量 $0\le t\le1$，使用[有号回归中的参考数据](../forecast/complex.md#留下每阶的匹配-wick-误差)
$$
  m_t=\sqrt t\, A B^\top\Gamma_t^{-1} y,\quad
  C_t=A-tAB^\top\Gamma_t^{-1}BA,\quad
  H_t=I_{\rm mat}-tAB^\top\Gamma_t^{-1}B.
$$
$\sup_t(\|C_t\|_{\rm op}+\|C_t-A\|_{\rm HS})<\infty$ 一致于格距。对给定记录的归一有号泛函 $\nu_t$，在配分非零处记
$$
      J_{L,k}(t)=\nu_t\big[L\,{:}(U-m_t)^{\otimes k}{:}_{C_t}\big],
                             \qquad L=1,F .
$$
配分及这些张量都是实的。$1-\tau F$ 可分解为两个实一次因子
$(1-\sqrt{\tau/\lambda}\,V)(1+\sqrt{\tau/\lambda}\,V)$，所以可将 $-F$ 当作[可加常数的插入](../forecast/signal.md#允许有限枚插入)。

设 $w_f^\top U=\mathrm i\bar S(f)$，同样定义 $w_h$。两列范数有界。先假定断言 (2) 失败。由总荷筛选，$J_{F,0}(0),J_{F,1}(0)$ 为零，$J_{F,2}(0)$ 的二阶范数由 (1) 控制。且
$$
       \langle J_{F,2}(0), H_1^\top w_f\otimes H_1^\top w_h\rangle
                                   =2D(Tf,Th).
$$
这里取双线性缩并。确实每一腿只有 $\mathrm i\bar S$ 分量有用，其窗从 $f$ 扣掉的恰为 $c^+\Gamma_1^{-1}c^-K f/(2n)$，见[外腿的线性项](unbalanced.md#允许两根轴的复报告)。在失败子列上，上式左端小于固定负数。

把 $[0,1]$ 分成固定的充分短小步。对一步 $t\to t+s$ 写
$$
      R_s=I_{\rm mat}+s B C_t B^\top,\quad
      D_s=\sqrt{s}\, R_s^{-1/2}B,\quad
      P_s=I_{\rm mat}-C_t D_s^\top D_s .
$$
则 $H_{t+s}=P_s H_t$，由矩阵求逆公式直接得到。令 $u_t,v_t$ 是从最后的 $w_f,w_h$ 逐步向前分别乘 $P_s^\top$ 得到的确定列，即 $u_t=P_s^\top u_{t+s}$，$v_t$ 同样。有限个列的一切范数上界只需固定在这份分步内。

归纳选择一列记录，使在每次初端

1. 对各个固定 $k\ge1$，$\|J_{1,k}(t)\|_{\rm HS}\to0$。
2. 对每个固定 $k$，$\|J_{F,k}(t)\|_{\rm HS}$ 有界。
3. $\langle J_{F,2}(t),u_t\otimes v_t\rangle$ 有一个严格负的统一上界。
4. $w_f^\top m_t,w_h^\top m_t$ 有界。

初值第一条由[固定阶磁 Wick 界](../fock/cumulant.md#结论)给出，第二条的高阶部分由下述几何尾同时得到。每个初端用 $-F$ 插入及[全阶界 (5)](../forecast/signal.md#允许有限枚插入)，
$$
        \|J_{L,k}(t)\|_{\rm HS}^2\le M_t\,k! C_*^k
                          \quad (L=1,F).
$$
$C_*$ 可统一于全部步骤和初端选择，因为只用参考协方差的固定误差球和稳定坐标。$M_t$ 允许依赖所选历史的零至二阶上界。选择步长时只要求 $R_s\succeq(3/4)I_{\rm mat}$ 及 $C_*\|D_s\|_{\rm op}^2\le1/2$。

按[一步 Hermite 恒等式 (1)](../forecast/signal.md#恒等式)取新标准噪声和真实值域中的新记录，合成总剂量的记录。新归一因子与匹配参考的密度比记作 $\Lambda$。对每个固定 $k$，$\Lambda J_{L,k}(t+s)$ 的范数在这一步的标准噪声下二阶有界。由第一条和几何尾，$\Lambda\to1$、$\Lambda J_{1,k}(t+s)\to0$（$k\ge1$）均为二阶收敛。第四条进入下步时只加两个方差有界的高斯增量。特别下步的全部固定阶张量紧。取 Hermite 恒等式中新噪声的零次，
$$
   E\big[\Lambda\langle J_{F,2}(t+s),u_{t+s}\otimes v_{t+s}\rangle\big]
            =\langle J_{F,2}(t),u_t\otimes v_t\rangle .
$$
左侧被积项二阶有界，故在正底概率的记录上仍小于某个固定负数。可以同时要求 $1/2\le\Lambda\le2$，对各固定次数和两份均值给出有限截断，所有失败概率之和小于该正底的一半，再使第一条的误差按对角趋零。这样就可选出下步记录满足四条，负上界可逐步改变。只用有限步，没有将所有步的似然乘积断言为一致可积。

## 最后一步

若 $f$ 或 $h$ 为零，原断言直接成立。否则在选记录时可同时要求最后的 $M_j=\nu_1[V^j e^{t_1 w_f^\top U+t_2 w_h^\top U}]$ 对 $j=0,1,2$ 不恒为零。确实未归一系数关于记录解析，其中一窗的 $j$ 次系数按真空噪声作未归一积分后严格正，故零集为零测集。在逐次选取中按 Fubini 先删除那些使后续坏集有正测度的历史。所有参考新噪声的协方差均严格正定，零测集不受影响。

取 $w=t_1w_f+t_2 w_h$ 及 $q=w^\top m_1+w^\top C_1 w/2$。对角抽取使所有固定阶的缩并系数收敛。四条给出[条件最高项 (1)](leading.md#结论)的前提，其中归一化为 $\lambda$。实稳定性来自[逐点闭锥](boost.md#实锥)，一份权为零时也可逼近。于是在 $e^{-q} M_2/\lambda$ 上 $t_1t_2$ 的极限系数非负，恰与第三条矛盾。这证明 (2)。
