# 嵌套盒中的二访指数下尾

**研究推导，待复核。** 继续用[逐级删路](delay.md)及[本格折扣](block.md)的三维自由 XY，取 $\beta_\chi$。用最大范数，$B_0$ 是边长 $s_0$ 的格块。从大向小逐级细分，$B_j(i)$ 是含 $i\in B_0$ 的第 $j$ 级格块，边长 $s_j$。端权 $f\ge0$ 与 $B_0$ 相距至少 $100 D s_0$，$D$ 为[弱腿上包络 (2)](inherit.md#传递上界)的固定常数。令
$$
   H_0=g_{s_0} b_{s_0}\|f\|_1^2,\qquad
   X_j(i)=T(B_j(i))/\Gamma_{s_j},\qquad
   T(B)=\sum_{w\in B} T_w .
$$
$T$ 是一份质量 $G(f,f)$ 的普通复桥 $\mu_{ff}$ 的真实时间。$g_s=s^{-3}\sum_{Q_s}G_\infty(0,z)$，$b_s$ 是二荷轴值平方根，$d_s=b_s/g_s$。$f$ 取有限支撑即可。

## 结论与尺度条件

取[条件延迟](delay.md#嵌套格块)所允许的半径 $s_0>s_1>\cdots>s_n$ 及中间的 $s_{j-1}>r_j>s_j>t_j$。固定 $0<\eta<1$。假设
$$
 \begin{gathered}
       d_{r_j}/d_{s_j}\le e^{-L},\qquad
       r_j/s_{j-1}\le e^{-L},\\
       \log(d_{s_n}/d_{s_0})\le(2-\eta)Ln,                          \tag{1}\\
       d_{s_j}/d_{t_j}\le\epsilon_*,\qquad
                              t_j/s_j\ge\lambda_* >0 .
 \end{gathered}
$$
先固定模型和纪录常数，取 $\epsilon_*>0$ 充分小，再给任意固定 $\lambda_*>0$。$L$ 充分大时，有 $c,C>0$ 与列长和格距无关，使
$$
 \boxed{\quad
       \sum_{i\in B_0}\int T_i \exp\!\left(-\sum_{j=1}^n X_j(i)\right)
                   d\mu_{ff}\le C |B_0| H_0 e^{-cn} .
 \quad}                                                             \tag{2}
$$
于是对充分小的 $\epsilon>0$，$\sum_j X_j(i)\le\epsilon n$ 的带标记质量有同样的指数上界，常数可变。每一项 $X_j(i)$ 只在一座格块内计，因而放大到以 $i$ 为中心的半径 $s_j$ 盒仍成立。

[非零全格距磁极限](../normalization.md)下，取 $s_j=2^{-Mj}s_0$，其中 $M$ 为充分大的固定整数，$s_n$ 充分大，则总可用 (2)。事实上写 $\alpha=D_2-2\Delta\in(0,1/2)$，取
$$
          r_j=2^{-\lfloor M\alpha/(1+\alpha)\rfloor}s_{j-1}.
$$
$d_r$ 的正则变化指数为 $-\alpha$。因此对固定的
$\alpha/2<\sigma<\alpha/(1+\alpha)$，
可取 $L=\sigma M\log 2$，再取固定小 $\eta>0$ 满足 $(2-\eta)\sigma>\alpha$。在每级先固定 $t_j/s_j$ 为充分小的二进比值，继而选 $M$，最后令 $s_n$ 充分大。普通二点、二荷的固定倍率比较及向内幂界使[引理中的半径输入](delay.md#按后代格块计入删路的局部误差)均成立。

不假设全列时，(1) 允许不等距的联合纪录，但仍须检查其中的累计荷比条件。下文证明把这项条件只用在最后的质量上界。

## 每格共同的比较量

在充分大的自由有限盒作，设 $\|f\|_1>0$。给每个 $i\in B_0$ 按相应的格块列取删路过程。从平方振幅 $q_1=1$ 开始，第 $j$ 步在 $B_j(i)$ 以速率 $\mathbf1_{B_j(i)}/\Gamma_{s_j}$ 运行时间一，结果为 $q_{j+1}$。此处按[时间衰减 (1)](damping.md#有场的随机削弱)的速率记法，点钟另乘当前平方振幅。速率全已固定。属于同一格块的 $i$ 在该步及以前使用相同的随机过程。分到不同子块以后用独立条件副本即可。

记 $H_{j,i}=C_{q_j}(2i-2f)$。则
$$
 \mathbb E H_{n+1,i}
     =2\int T_i\exp\!\left(-\sum_j X_j(i)\right)d\mu_{ff}.           \tag{3}
$$
沿每份记录有 $0\le H_{j+1,i}\le H_{j,i}\le C H_0$。最后一步由[一枚远腿 (2)](../drift/occupation.md#本地数据)，把两枚端点各按 $f$ 求和并用历史比的向外下降。又
$$
          P_i(s_0;q_1)\le C_0 g_{s_0}\|f\|_1=:p_0
$$
由同一单远腿估计，$P_i$ 用 (2) 所引[弱腿包络](inherit.md#传递上界)。

固定
$$
             1-\eta/2<\zeta<1,\qquad 0<\xi<1-\zeta.
$$
给每个第 $j$ 级格块，在 $q_j$ 上取[传递估计 (5)](inherit.md#传递上界)的分位数 $m$。递推一个全格块共同的标量 $p_j$，以 $N_j^+$ 记到当前为止的增加次数，
$$
 p_j=\begin{cases}
      e^{\xi L} p_{j-1},&m\ge e^{-\zeta L}p_{j-1},\\
      e^{-\zeta L}p_{j-1},&m<e^{-\zeta L}p_{j-1}.
     \end{cases}                                                    \tag{4}
$$
$N_j^+$ 和 $p_j$ 均在本步删路以前确定。下文把两种情形简称为增加和下降。它们不要求实际磁矩有相应变化。

## 单点的历史误差

固定 $i$，称第 $j$ 步有效，若[条件延迟](delay.md#条件延迟)中的 $D_j(q_j;i)$ 至多 $\delta$，否则称为失效。$\delta$ 将按[本格折扣 (1)](block.md#局部条件及结论)及传递估计取小。置
$$
              R_0=P_i(s_0;q_1)/p_0,\qquad
              R_j=P_i(s_j;q_j)/p_j .
$$
初始 $R_0\le1$。在增加步总有 $R_j\le e^{-\xi L}R_{j-1}$，在失效下降步至多有 $e^{\zeta L}R_{j-1}$，均由逐图单调。在有效下降步，由[传递估计 (5)](inherit.md#传递上界)及 (1)，
$$
                    R_j\le C+C e^{-(1-\zeta)L}R_{j-1}.              \tag{5}
$$
所有常数与级差无关。故取充分大固定 $C_1$，$L$ 充分大，对
$J_j=L^{-1}\log_+(R_j/C_1)$ 有
$$
     J_0=0,\qquad
     J_j\le
     \begin{cases}
          (J_{j-1}-\xi)_+,&\text{有效},\\
          J_{j-1}+\zeta,&\text{失效}.
     \end{cases}                                                    \tag{6}
$$
零比值的正对数取零。记 $\mathcal D_{j,i}$ 为本步失效或 $J_{j-1}>0$。在增加步而 $\mathcal D_{j,i}$ 不发生时，$A_i=G_{q_j}(i,f)\gtrsim m\ge e^{-\zeta L}p_{j-1}$。由[传递估计 (3)](inherit.md#传递上界)有
$$
         P_i(s_j;q_j)
           \le C A_i+C e^{-L} C_1 p_{j-1}\le K A_i .
$$
取 $K$ 固定充分大，与 $L$ 无关。因而 $i$ 进入[本格折扣](block.md#局部条件及结论)的 $I$。这些选择的次序可先固定传递估计的常数及 $K$，再取 (1) 所需的 $\epsilon_*$，给定 $\lambda_*$ 后将 $\delta$ 缩小到同时保证两篇中的局部输入，最后增大 $L$。缩小误差门槛不会增加所需的 $K$。

由 (6)，在 $\mathcal D_{j,i}$ 上，某一以 $j$ 结尾的非空连续区间内至少固定比例的级失效。确实若本步有效，从 $j-1$ 向前取到上一次 $J$ 为零的时刻之后。该段内维持正值所需的失效数至少是段长的 $\xi/(\xi+\zeta)$，再添一级只损失常数。以 $N_k$ 记[条件延迟 (2)](delay.md#条件延迟)的整数，则必有某个 $\ell<j$ 使
$$
                 \sum_{k=\ell}^{j-1}N_k\ge c_0(j-\ell) .           \tag{7}
$$
取该段各失效级的记录来源中最早的 $\ell$。整数和至少为失效数，又至少为 $\ell$ 到段首的正距离，故得 (7)。固定 $\ell$ 后，给定第 $\ell$ 步以前的全部历史，(7) 事件概率至多
$e^{-c_2 L(j-\ell)}$。事实上各 $N_k$ 的条件指数矩在 $\sigma L/2$ 处至多 $1+C e^{-\sigma L/2}$，逐次条件化后用指数 Markov 即得。这里根 $i$ 固定，估计不需要不同根独立。

## 以增加次数改权

取小固定 $\omega>0$，定义
$$
          F_j=\sum_{i\in B_0}\mathbb E
                            [e^{\omega N_j^+}H_{j+1,i}]
                      \qquad(0\le j\le n).
$$
对每个增加格块，先给定本步以前的历史，用 (3) 的一步形式及[本格折扣 (1)](block.md#局部条件及结论)，有
$$
     \sum_{i\in B_j} \mathbb E[H_{j+1,i}\mid\mathcal F_{j-1}]
      \le (1-c_3)\sum_{i\in B_j}H_{j,i}
                   + C\sum_{i\in B_j}\mathbf1_{\mathcal D_{j,i}} H_{j,i}.
$$
即使整格误差过大，该式亦由右侧第二项支付。取 $\omega$ 使 $e^\omega(1-c_3)\le1$。下降格块只用单调性。因为历史权在同格中相同，求和后得到
$$
     F_j\le F_{j-1}
        +C\sum_{i\in B_0}\mathbb E[
                e^{\omega N_{j-1}^+}\mathbf1_{\mathcal D_{j,i}} H_{j,i}]
       \le F_{j-1}+C\sum_{\ell<j}
                    e^{-(c_2 L-\omega)(j-\ell)}F_{\ell-1}.          \tag{8}
$$
末步用 (7)，先将 $H_{j,i}$ 放大到 $H_{\ell,i}$，指数权的代价至多 $e^{\omega(j-\ell)}$，再按第 $\ell$ 步以前的历史取条件概率。由 (8) 归纳，
$$
                        F_n\le e^{\epsilon_L n}F_0,\qquad
                       \epsilon_L\longrightarrow0\quad(L\to\infty).
$$
所以对任意预定小 $\theta>0$，$L$ 足够大时 $N_n^+\ge\theta n$ 的贡献已满足 (2)，由 $F_0\lesssim |B_0| H_0$ 即可。

## 下降多的记录

对固定根，失效总数至多 $\sum_{k<n}N_k$。由相同条件指数矩，失效多于 $\theta n$ 步的概率至多 $e^{-c_\theta L n}$，直接乘初始 $C H_0$ 上界。剩余记录有 $N_n^+<\theta n$ 且至多 $\theta n$ 步失效。设 $j$ 为最后一个有效级，则 $j\ge(1-\theta)n$。该级有普通二点 $G_{q_j}(i,y)\gtrsim g_{s_j}$，$|y-i|\asymp s_j$ 且不超过 $D s_j$。同号三角同[本格中加探针](block.md#第一根附近加另一条探针)，给
$$
 H_{n+1,i}\le H_{j,i}
       \lesssim d_{s_j} P_i(s_j;q_j)^2
       \lesssim d_{s_n} p_j^2 e^{2\zeta L\theta n}.
$$
最后一步由 (6) 及[历史单向比较](../virial/ratio.md#真实荷比下两侧同号腿的统一尺度代价)。由 (4)，
$$
        p_j\le p_0 \exp\!\big[-\zeta L n+(2\zeta+\xi)L\theta n\big].
$$
由于 $d_{s_0}p_0^2=C_0^2 H_0$，(1) 的累计条件现在给
$$
          H_{n+1,i}
               \lesssim H_0 \exp\!\big[
                  (2-\eta-2\zeta+2(3\zeta+\xi)\theta)Ln\big].
$$
先固定 $\theta$ 使括号为负，再选足够大的 $L$ 使 (8) 的增加部分可用。这样得到 (2)。以上每次取条件期望都只在给定有限图上进行。固定尺度和端窗，普通桥的[步列紧性](../drift/image.md#不损失的方向)及有限处实际时间密度允许送自由穷竭，或对 (3) 右侧直接逐步列用 Fatou。

这项下尾针对总和。若要推出有固定比例的单级同时满足 $X_j\gtrsim1$，可以对删去少数级后仍满足 (1) 的子列作并界。并界需要相应的参数余量，不能由总和的下界本身推出。
