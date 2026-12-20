# 强投影磁化必有无界角变差

沿用[无向直线判据](director.md)中的全对齐盒 $\Lambda_n$、中心磁化 $m_n\to0$、投影平方 $t^\theta$ 及后验 $a_\theta=\Lambda_n(s_o\cdot v_\theta\mid t^\theta)$。以下均沿同一列，假定
$$
                         \Lambda_n(a_0^2)\ge c m_n,\qquad c>0.
$$
在本页 $a_\theta$ 作自旋函数时表示 $a_\theta(t^\theta)$，作振幅函数时自变量明确写出。我们将看到，虽然角度变化的**平均带符号漂移**处处有上界，实际轨迹必在固定的强磁化区内任意多次贡献反向变差。结论不使用无向直线后验的上界。

## 逐角公式

取 $v_\theta=(\cos\theta,\sin\theta)$ 和 $w_\theta=(\sin\theta,-\cos\theta)$，其中 $0\le\theta<\pi/2$。写
$$
        s_j=r_j\sigma_j v_\theta+u_j\tau_j w_\theta,\qquad
                 r_j=\sqrt{t_j^\theta},\quad u_j=\sqrt{1-t_j^\theta}.
$$
给定振幅，两色条件独立，第一色的磁化和二点为 $M_j,G^X_{jk}$，第二色的为 $N_j,G^Y_{jk}$。外邻的两色振幅是 $\cos\theta,\sin\theta$，符号为正。下文 $r$ 的偏导保持其余内振幅和两色外振幅不动。定义
$$
       d_j=u_j\partial_{r_j}(r_o M_o),\qquad
       B=-\left.\partial_\theta a_\theta(t)\right|_{t=t^\theta}
                       \quad\text{只改外振幅}.
$$
根据 Ising Griffiths，$d_j\ge0,B\ge0$。各 $d_j$ 都有只依赖 $\beta$ 的统一上界，因为只改动至多六条边，每个导数由有界变量的协方差给出。

固定自旋后，$\theta\mapsto a_\theta$ 连续且分段光滑。除有限多个角外 $\partial_\theta r_j=-u_j\sigma_j\tau_j$。由此
$$
 \begin{aligned}
        a'_\theta &=-B-\sum_j d_j\sigma_j\tau_j,\\
        \Lambda_n(a'_\theta\mid t^\theta)&=-B-\sum_j d_jM_jN_j,\\
        \Lambda_n\left(B+\sum_j d_jM_jN_j\right)&=m_n\sin\theta.
 \end{aligned}                                                       \tag{1}
$$
最后一式由 $\Lambda_n(a_\theta)=m_n\cos\theta$ 微分。固定有限盒，导数有确定的上界，且每个固定角的退化振幅事件概率零，故可逐角求导。

记 $\chi_j=\sigma_j\tau_j$，$\langle\cdot\rangle_t$ 是两色条件期望。对任一固定有限集 $D$，定义
$$
 \begin{aligned}
          S_D &=\sum_{j\notin D}d_j(\chi_j-M_jN_j),\\
          V_D &=\langle S_D^2\rangle_t
            =\sum_{j,k\notin D}d_jd_k
                     (G^X_{jk}G^Y_{jk}-M_jN_jM_kN_k).
 \end{aligned}                                                       \tag{2}
$$
其中的每项非负。可在括号内用 $C^X=G^X-MM^{\mathsf T}$ 和 $C^Y=G^Y-NN^{\mathsf T}$ 展成 $C^X_{jk}C^Y_{jk}+C^X_{jk}N_jN_k+C^Y_{jk}M_jM_k$。

## 任意小角区间中的发散

选充分小的 $\theta_*>0$ 使 $2(1-\cos\theta_*)\le c/2$，取 $\delta=c/8$，记
$$
                          H_\theta=\{\delta\le a_\theta\le2\delta\}.
$$
对每个非退化闭区间 $I\subset[0,\theta_*]$ 和每个固定有限集 $D$，
$$
 \boxed{\begin{aligned}
   \frac1{m_n}\int_I\Lambda_n(\mathbf1_{H_\theta}(a'_\theta)_+)\,d\theta
                                   &\longrightarrow\infty,\\
   \frac1{m_n}\int_I\Lambda_n(\mathbf1_{H_\theta}|S_D|)\,d\theta
                                   &\longrightarrow\infty,\\
   \frac1{m_n}\int_I\Lambda_n(\mathbf1_{H_\theta}V_D)\,d\theta
                                   &\longrightarrow\infty .
 \end{aligned}}                                                       \tag{3}
$$

取 $I$ 内一个角 $\alpha\in\pi\mathbb Q$。可在 $I$ 内选递减角列 $\theta_j=\alpha+\pi/2^{j+j_0}$，任意两个角的差都是 $\pi$ 乘以奇数除以二的至少三次幂。由[两反射的互斥](director.md#两个反射的限制)，对任意固定 $j$ 有
$$
       \Lambda_n(a_{\theta_j}\ge 2\delta,\ a_{\theta_{j+1}}\ge\delta)
                                    =o(m_n).
$$
该证明只用了两个角的差及各自为有理倍角，对两个不同的固定正阈值也适用。又由[各轴的二阶矩](director.md#各轴的二阶矩)，$\Lambda_n(a_{\theta_j}\ge2\delta)\ge c m_n/4$。故以至少 $c m_n/4-o(m_n)$ 的概率，自旋固定时的函数 $\theta\mapsto a_\theta$ 在 $[\theta_{j+1},\theta_j]$ 中从 $\delta$ 以下升至 $2\delta$ 以上或恰好达到 $2\delta$。此时它在 $H_\theta$ 中的正变差至少为 $\delta$，可用截断到 $[\delta,2\delta]$ 的绝对连续函数验证。对任意固定个数的相邻区间相加，先送 $n$ 到无穷，再增加区间数，得到第一式。

由 (1) 和 $d_j$ 的统一上界，$(a'_\theta)_+\le |S_D|+C_\beta|D|$。而 $\Lambda_n(H_\theta)\le m_n/\delta$。这就证明第二式。再对自旋与角的联合积分用 Cauchy–Schwarz，因 $H_\theta$ 只读 $t^\theta$，得到第三式。

## 开簇中的解释

给定振幅，独立抽取两色的接线随机簇，各有一枚正鬼点。对第一、第二色的簇 $A,B'$，定义
$$
         W(A,B')=\sum_{j\in(A\cap B')\setminus D}d_j ,
$$
只计内点。记两鬼簇为 $A_*,B_*$。令
$$
                U_D=\sum_{(A,B')\ne (A_*,B_*)}W(A,B')^2 .
$$
则在 (3) 的第三式中可以把 $V_D$ 换成 $U_D$，期望同时包括开边。

事实上给定开边后，每一对非双鬼簇的符号乘积都有均值零，不同对之间两两正交。这包括只有一端接线的情形。删去固定集 $D$ 后，只对开簇上的独立公平符号取期望，故
$$
  \mathbb E\left[\left.
        \left(\sum_{j\notin D}d_j\chi_j-W(A_*,B_*)\right)^2
                                    \ \right|\ t^\theta,\text{开边}\right]=U_D .
$$
由 (1)，双鬼项以负号进入 $a'_\theta$。因此
$$
       \mathbb E\big[(a'_\theta)_+\mid t^\theta,\text{开边}\big]
                         \le C_\beta |D|+\sqrt{U_D}.
$$
使用 (3) 第一式和同一 Cauchy–Schwarz 论证即可。这里删去 $D$ 只影响权的求和，不改变开边模型。

相反，双鬼项本身的平均始终满足
$$
           \mathbb E W(A_*,B_*)\le m_n\sin\theta.
$$
因此若要用角变差排除强投影磁化，需要控制的恰是双鬼以外的簇所造成的波动。仅控制两色同时接到边界的平均项，不能直接估计这一波动。
