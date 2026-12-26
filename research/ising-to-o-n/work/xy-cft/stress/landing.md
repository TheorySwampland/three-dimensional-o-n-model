# 平面留一个小方孔的磁词制备

**格点命题，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。令 $\Pi$ 为整个时间零面，$Q_h\subset\Pi$ 为半径 $h$ 的格点方窗。$F$ 为固定个数的实线性磁窗乘积，全部支在严格正时间的有限格点集上。负时间同理。令系数绝对值之和为 $f(x)$，满足
$$
      \widetilde f(x)=\max_{v\in Q_D} f(x-v),\qquad
      \sum_{x,y}\widetilde f(x)G(x-y)\widetilde f(y)\le C_0 ,
      \qquad G(x-y)=E[s_x\cdot s_y],
$$
其中 $D\ge1$。$\widetilde f$ 也可换成更大的非负函数。则任取 $1\le h\le D$ 和 $0<q<1$ 有
$$
   \boxed{\quad
     \|E[F\mid\Pi]-E[F\mid\Pi\setminus Q_h]\|_2
                        \le C_q(h/D)^q .
   \quad}                                                            \tag{1}
$$
常数只依赖 $C_0,q$ 和次数。不需要全格距极限、周期压强界或任意边界的一致影响估计。

## 第一次过面

沿用[面积稀疏真格孔](../separated/aperture.md#首次穿面)的首次落点计数，这里改用全部共同平移的系数包络，以允许同一磁准备中的各窗有不同尺度。

令 $\theta$ 是时间反射，$F_v$ 为将全部磁腿沿平面平移 $v$ 的结果。由[平面 Markov 性](../../ising-ii/plane.md#整层-markov-性)，对于任何 $v\in Q_D$，(1) 左侧的平方都是
$$
    E\operatorname{Cov}\left(F_v,\theta F_v\mid
                   \Pi\setminus(v+Q_h)\right).
$$
先将观测面截为 $S_{K,v}=Q_K\setminus(v+Q_h)$，$K\ge 4D$。在同一有限自由盒上，按[指数源与条件协方差 (2)](../action/source.md#有限图的两份线性源)及其固定阶取系数版本，截断后的右边绝对值至多
$$
      C_q W_{K,v}^{\,q}, \quad
      W_{K,v}=\sum_{x,y}\widetilde f(x)\,\widetilde f(\theta y)
            \,G_{\rm box}(x,y)\,
                    \Pr_{xy}(\gamma\cap S_{K,v}=\varnothing).
$$
这里 $\gamma$ 是同一无场开迹律，$x,y$ 必分别在正、负时间，故路径必过 $\Pi$。单个 $C_0$ 也控制两份互相反射的总源，因自由盒的正二点由全格上盖，交叉项用 Cauchy。

对每条这样的路径取从 $x$ 出发**第一次**到达 $\Pi$ 的格点 $w$。若 $w\in Q_K$，要避开 $S_{K,v}$ 就必须 $w\in v+Q_h$，故至多有 $(2h+1)^2$ 个 $v$ 合用。选首次落点不需对后续再访次数作估计。于是
$$
     \frac1{|Q_D|}\sum_{v\in Q_D} W_{K,v}
         \le C (h/D)^2+
            \sum_{x,y}\widetilde f(x)\widetilde f(\theta y)\,
                 G_{\rm box}(x,y)\,
                        \Pr_{xy}(\gamma\text{ 离开半径 } K-1
                                        \text{ 的三维盒}).
$$
在右边用所有路径经过外壳的上界也可。保持 $F,D,h$ 固定，后一项先送自由体积再送 $K$ 趋无穷时为零。可用[六个远面](../../non-gaussianity/mirror/window.md#穿过窗口与绕开窗口)的估计，或对固定两端直接按[同号预测 (1)](../../continuity/predict-ward.md#一任意共同的观测集)用远壳预测和自由态尾平凡性。有限 $K$ 的观测配对在自由盒极限中收敛，因为仅用有限边缘的条件期望，局部 Gibbs 密度有与该盒无关的上下界及等度连续性。

对所有 $v$ 平均并用 $q$ 次幂的凹性。先送自由体积，后令 $K\to\infty$，条件期望用递增 $\sigma$ 域的二阶收敛。左侧的共同极限由全格平移不变性确定，开平方即 (1)。

## 有固定格点留白的准备

记 $\psi_F=E[F\mid\Pi]$ 为[真平面向量](../action/source.md#只读有限零面并避开直线)，$A$ 为原格一步正转移，$H=-\log A$。若 $F$ 的全部时间至少为 $cD$，则
$$
              \|e^{c'D H}\psi_F\|\le C,\qquad
                     \|\psi_F\|_p\le C_p \quad(p<\infty) .           \tag{2}
$$
第一式选 $c'<c$，把所有测试向零面平移 $\lceil c'D\rceil$ 并用 Wick；小 $D$ 时也可直接取 $\lfloor cD\rfloor$ 的整步下界或减小 $c'$。第二式用 Jensen 与同一配对界。由此对任意 $\rho>0$ 和 $N$，存在仅取决于 $\Pi\setminus Q_h$ 的有界乘子 $Y$，使
$$
          \|Y\|_\infty\le (D/h)^\rho,\qquad
          \|\psi_F-Y\mathbf1\|\le C_q (h/D)^q+C_{N,\rho}(h/D)^N .   \tag{3}
$$
取外部预测截到所示高度即可。

例如有非零全格距磁场极限，$a$ 为格距，$\Delta<\Delta'<1$。每枚归一磁窗由 $a^3 z(a) f_i(ax)$ 作实格系数，$f_i$ 支在任意半径 $r_i\in[aD,1]$ 的球中，$|f_i|\le r_i^{-3+\Delta'}$，各窗可有任意重叠和截断。取各自加宽一倍的无符号常窗作 $\widetilde f$，由[两点幂界及积分](strip.md#积分后的结论)，假设中的 $C_0$ 一致。此时 (1)–(3) 的代价也一致。这些结论只针对有磁准备的端点，不断言所有低能态都能以同样的误差制备。
