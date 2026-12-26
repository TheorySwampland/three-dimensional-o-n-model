# 由绕数的尺度比例选取共同守恒流

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY。第一节固定任意正逆温。沿用[周期压强与正弦模](../current/average.md)的记号，
$$
 \begin{gathered}
          m=2^j,\qquad
          P_j=1+m^3(p_m-p_\infty),\qquad
          J_m=m^{-1}\sum_{t,x,y}I_0(t,x,y)b_m(x)b_m(y),\\
          b_m(x)=\sin(2\pi(x+1/2)/m),\qquad
          D_j=\min\{D\ge1:\log\mathbb E_m e^{J_m/D}\le1\},\qquad
          a_j=\log_2 D_j .
 \end{gathered}
$$
立方环面只提供估计。写
$$
        d(X)=\inf_{K<\infty}\liminf_{N\to\infty}
             \frac1N\#\{2\le j\le N:X_j>K\}.
$$
则
$$
                 \boxed{\qquad d(P+D)\le 2d(P).\qquad}                \tag{1}
$$
结合[同尺度回代 (3)](return.md#单个零绕数概率已经足够)，右边的 $P$ 可换成热迹对数、零绕数概率的负对数或实扭角 $\pi/2$ 的代价。用[尾部下密度相同](../current/density.md#相同的尾部下密度)还可换成标准柱固定端曲率或化学势读数。

## 好步与坏步各按接近一半的速度计算

固定 $K\ge1$，称 $P_j\le K$ 为好步，其余为坏步。令 $0<\lambda<1/2<\mu$。存在只依赖 $K,\lambda,\mu$ 及温度的常数 $C_*$，对**每个**前缀有
$$
   \#\{2\le j\le N:P_j\le K,\ a_j>C_*\}
          \le (\mu/\lambda)\#\{2\le j\le N:P_j>K\}.                   \tag{2}
$$
这是[按坏步数计费](../current/density.md#以坏步数代替压强之和)的变体，仅选当前周期的压强和指数半径，不追求全历史的幂包络。

任一好步 $i=j-u$，$u\ge8$，有
$$
    a_j\le a_i+u/2+C_K .
$$
若另有 $u\le B'$，则
$$
      D_j\le\max\{1,\ 32\cdot 2^{-u}D_i,\ C_{B',K}\sqrt{V_j}\},
                  \qquad V_j=\operatorname{Var} J_{2^j}.
$$
对任一好步 $l=j-v$，$v\ge9$，还有
$$
      V_j\le C_{v,K}+ C K 2^{-v} D_l^2 .
$$
前两式是所引文章 (4)–(5)，后一式用[基本模改用更早的一个尺度 (5)](../current/average.md#基本模改用更早的一个尺度)，取 $h=v-8$，$P_{l+3}\le8^3 K$。最后的 $C$ 不依赖 $v$。这是选择任意接近 $1/2$ 的下降率的关键。

先取整数 $B\ge9$ 使 $32\cdot2^{-u}\le2^{-\lambda u}$ 于 $u\ge B$。取 $B'>B$ 充分大，使对每个 $w>B'$ 都有
$$
                  \mu(w-B)-\lambda B\ \ge\ w/2+C_K .                \tag{3}
$$
然后取 $H>B'$ 使 $C_{B',K}\sqrt{2 C K}\,2^{-v/2}\le2^{-\lambda v}$ 于 $v\ge H$，再选 $H'>H$ 使 (3) 换成 $H,H'$ 也成立。记
$$
            c_j=\begin{cases}-\lambda & (P_j\le K),\\
                              \mu & (P_j>K).
                   \end{cases}
$$
除固定初段外，每一步都有
$$
       a_j\le\max\left\{C_*,
               \max_{2\le i<j}\left(a_i+\sum_{h=i+1}^j c_h\right)
                     \right\}.                                     \tag{4}
$$

确实，若两个窗口 $[j-B',j-B]$ 和 $[j-H',j-H]$ 各有一个好步，分别取 $i,l$。上述三式直接给
$$
             a_j\le\max\{C_*,a_i-\lambda u,a_l-\lambda v\},
$$
将 $v\le H'$ 时有限个 $C_{v,K}$ 的贡献收进 $C_*$。若第一窗全坏，取不超过 $j-B$ 的最近好步 $i$。则 $w=j-i>B'$，在 $(i,j]$ 至少 $w-B$ 个坏步，由 (3) 和第一式得 (4)。第二窗全坏同样用 $H,H'$。若过去无好步，可先扩大 $K$ 只在 $j=2$ 的比较中把它列为好，常数使用 $\max(K,P_2)$。也可令全部初段满足 $a_j\le C_*$。改好第一步只减少计算用的坏步数。

为计数令 $b_1=0$，$b_j=\max(0,b_{j-1}+c_j)$。由 (4) 归纳，$a_j\le C_*+b_j$。若某好步有 $a_j>C_*$，必有 $b_j>0$，于是该步把 $b$ 恰好减去 $\lambda$。其它好步不增加，坏步各加 $\mu$。由 $b_N\ge0$ 得 (2)。令 $\mu/\lambda$ 任意接近一，沿给定门槛的下极限前缀取值，最后放大门槛得 (1)。

## 同列的非高斯磁场

现在取 $\beta=\beta_\chi$。写
$$
       p_-=\liminf_{j\to\infty}j^{-1}\log_2 X_{2^j},
       \qquad X_R=\sum_{|x|_\infty\le R}\langle z_0\bar z_x\rangle .
$$
则
$$
       \boxed{\qquad d(P)<p_-/4 \qquad}                              \tag{5}
$$
足以推出[稀疏波形定理 (1)](sparse.md#一个频率假设)，从而有非高斯磁场、非零局域流、强局域的共同实时间场、所有多流响应的重叠接触及两端谱指数一，且同列可升温。由[磁盒和的严格三半增长](../../../ising-to-o-n/work/xy-cft/axis/strict.md)有 $p_->3/2$。因此单个绕数实角代价在某个固定门槛内的上密度只须严格大于 $1-p_-/4<5/8$。这是充分条件，尚未证明临界模型满足。相比[全历史包络](../current/density.md#同一列的磁场与守恒流)，本页没有要求或得到共同纪录列上磁二点局部强 $L^2$ 收敛。

**证明。** 取 $\rho$ 使 $d(P)<\rho<p_-/4$。按 (1)，存在固定 $K$ 及一列前缀 $N\to\infty$，其中 $P_j+D_j\le K$ 的步数至少 $(1-2\rho)N$。称这些步为选中步。取 $\epsilon>0$ 使 $2\rho+4\epsilon<p_-/2$。将选中步统一右移一个固定量 $h$，使除至多 $\epsilon N+O_h(1)$ 步外，在新步 $i=j+h$ 有标准柱固定端曲率 $\mathcal T_{2^i}$ 的共同上界。具体地，由 $\Pr(W_{2^j}=0)\ge e^{-K}$，使用[从一枚好绕数回到柱](../current/density.md#相同的尾部下密度)中的荷扇区论证。先限制
$$
              \max\{1,(1+\mathcal T_{2^{i-3}})/(1+\mathcal T_{2^i})\}
                        \le A .
$$
由[曲率的下跌 (3)](../../../ising-to-o-n/work/continuity/charge-frequency.md#曲率的下跌)，所删步数至多 $CN/\log A$，对固定平移的前缀边界另付 $O_h(1)$。取 $A$ 足够大，随后按该荷扇区论证取 $h$，可要求 $h\ge8$。于是留下的步有 $\mathcal T_{2^i}\le C_{K,A,h}$。同时，由[正弦尺度比较 (2)](../current/average.md#指数矩的两种递推)取 $k=1$，有 $L_i(1/K)\le 2^{3h}K$，此处 $L_i(s)=\log\mathbb E_{2^i}e^{sJ_{2^i}}$。故[波形压强](wave.md)在这些步也有
$$
               2^{3i}\Gamma_{2^i}(1/K)\le C_{K,h},
$$
因为 $P_i\le 2^{3h}K$。

最后按[磁盒质量增量](../current/coverage.md#平稳极限中只须删去白噪声)，
$$
           u_i=\log_2(X_{2^{i+1}}/X_{2^i})\ge0,\quad
                     \limsup_i u_i\le2 .
$$
它在前缀的平均下极限是 $p_-$。取固定 $\delta>0$ 足够小，每个充分大前缀中 $u_i\ge\delta$ 的比例至少 $p_-/2-\epsilon$。与上面的平移选中步相交还剩正比例。在这些步上的任意磁聚点，其盒位移测度在 $Q_2\setminus Q_1$ 有正质量，因而分离二点非零。结合 $\mathcal T_{2^i}$ 有界，由[两源四阶界与盒指标](../bound/selection.md#只测标准柱的充分条件)即有统一 $d_i\ge\delta'>0$。这一段只需分离磁窗严格为正，不用磁平方积分。遂得所需联合频率。

## 允许只在指定前缀使用增长量

证明最后一步可以保留实际前缀增量。若某个固定 $K$ 有
$$
  \limsup_{N\to\infty}
  \left[\frac{\log_2 X_{2^N}}{4N}
             -\frac1N\#\{2\le j\le N:P_j>K\}\right]>0 ,
$$
也得同一结论。事实上 (2) 沿每份前缀成立，而 $h$ 固定，右移改变前缀总增长量至多 $O_h(1)$。这允许在盒和增长较快的前缀使用较低的好绕数比例。
