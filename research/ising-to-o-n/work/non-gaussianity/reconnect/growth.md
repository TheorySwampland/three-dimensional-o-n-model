# 联合预测增大时每份有序差的相对变化

**研究推导，待复核。** 沿用[两张面的创新](../slow/noise.md)。把隐藏表逐枚揭示，给每一步的有序差配一份非负连续鞅。由这些鞅的终点平方或二次变差取权，都能检验联合预测是在什么条件下增长的。每份相对变化率可写成两张后验表在一份正偏置下的信号变化。这里只给必要条件。

## 有序的两份后验

取[创新方程 (1)](../slow/noise.md#有序的条件试验)的有界有限信号 $q$、有界隐藏表 $H=(H_1,\ldots,H_m)$、中心化有界递增测试 $A$，联合律有格条件。实报告强度 $v_i(s)\ge0$ 有界确定，固定终点为 $t$。可以先在有限表、正密度的情形使用，允许有限图上的连续振幅。记 $U$ 为与 $H$ 独立的标准布朗创新。写
$$
 \begin{aligned}
     f(s;H,U)&=\mathbb E[A\mid H,\mathcal Y_s],\\
     m_i(s;H,U)&=\mathbb E[q_i\mid H,\mathcal Y_s],\\
     c_i(s;H,U)&=\operatorname{Cov}(A,q_i\mid H,\mathcal Y_s).
 \end{aligned}
$$
物理报告由 $(H,U)$ 按创新方程生成。因而
$$
            df=\sum_i v_i c_i\,dU_i .
$$
这里 $U$ 是共同输入，更换 $H$ 后物理报告也跟着改变。

对 $f,c_i$ 都取给定整个 $U$ 和 $H_1,\ldots,H_l$ 的条件均值，记作 $f_l,c_{l,i}$。此步只按先验补抽隐藏表余下的坐标，故在各个 $s$ 都只用到截至 $s$ 的创新。固定前 $l-1$ 个值，把第 $l$ 个值按条件律独立抽两次，以大值减小值记这一步的差。置
$$
       D_l(s)=\Delta_l f_l(s),\qquad
           u_{l,i}(s)=v_i(s)\Delta_l c_{l,i}(s).
$$
对前缀和两值的期望记为 $\mathbb E_l$，它不包括 $U$。由有序性和鞅公式，
$$
           D_l(s)\ge0,\qquad dD_l=u_l\cdot dU .                    \tag{1}
$$
因各坐标有界，先验平均可与随机积分交换。差为零的鞅以后恒为零，规定所有相对变化率在零处为零。

对于每份差都有下述正表示。条件于已选的两个前缀，用有序耦合补全 $H^+\ge H^-$。共同 $U$ 下，报告的累计参数保持有序。固定 $s$，给定这两份隐藏表和共同 $U$，从两套后验独立抽取 $q^+,q^-$。记 $A^\pm=A(H^\pm,q^\pm)$，以 $\mathcal O$ 表示两份隐藏表及各坐标的无序对 $\{q_i^+,q_i^-\}$。令
$$
          L=\mathbb E[A^+-A^-\mid\mathcal O,U] .
$$
则 $L\ge0$。事实上，低侧后验记作 $\mu_-$，高侧后验对它的密度比是递增函数。格条件给隐藏表变化时的这一性质，累计参数的增加只再乘逐点递增指数，似然中的二次项相同。先从 $\mu_-$ 独立抽两次，给定无序对，选择符号的律有格条件且同时反号不变，见[交换符号](../discovery/gap.md#一张非负密度)。用上述密度比给第一份再加权，只会使 $A(H^-,q^+)-A(H^-,q^-)$ 的条件均值增加。再把第一份的 $H^-$ 改成 $H^+$，即给所需符号。对无序对直接比较两种排列的乘积权也可允许密度在支撑外为零，此处只用共同正支撑的情形。

用 $\langle\cdot\rangle$ 表示给定前缀、两值和 $U$ 后，对补全及后验抽样的平均，则 $\langle L\rangle=D_l(s)$。当 $D_l(s)>0$ 时，
$$
 \boxed{\quad
       \frac{u_{l,i}(s)}{D_l(s)}
           =v_i(s)
              \frac{\langle L(q_i^++q_i^- -m_i^+-m_i^-)\rangle}
                        {\langle L\rangle} .
       \quad}                                                       \tag{2}
$$
确实在固定两张完整表后，右边分子中用 $A^+-A^-$ 替代 $L$ 不变，交叉项为零，保留的两项给出协方差之差。特别地 $|u_{l,i}|\le2v_i\operatorname{osc}(q_i)D_l$，其中振幅范围的长度为 $\operatorname{osc}(q_i)$。这条逐项界只保证在每张有限表上的有界性。

## 按终点或增长取权

令
$$
 \begin{aligned}
     B(s)&=\mathbb E_U\operatorname{Var}_H f(s;H,U)
          =\tfrac12\sum_l\mathbb E_l\mathbb E_U D_l(s)^2 ,\\
     T_l(s)&=\int_0^s\frac{|u_l(r)|^2}{D_l(r)^2}\,dr .
 \end{aligned}
$$
第一式由逐枚揭示的鞅差正交得到，$H$ 仍用先验。由 (1) 有两份正测度
$$
 \begin{aligned}
      \nu_{\rm end}(G)
         &=\tfrac12\sum_l\mathbb E_l\mathbb E_U
                                      [D_l(t)^2 G_l(t)],\\
      \nu_{\rm inc}(G)
         &=\tfrac12\sum_l\mathbb E_l\mathbb E_U
                   \int_0^t |u_l(s)|^2 G_l(s)\,ds .
 \end{aligned}
$$
总量分别为 $B(t)$ 和 $B(t)-B(0)$。两式中的测试都可使用 $l$、前缀、所抽两值及截至当时的创新。对 $b\ge1$ 和 $L_0>0$，都成立
$$
 \boxed{\quad
  \begin{array}{ll}
    \nu_{\rm end}\{D_l(s)\le bD_l(0)\}\le bB(0),&
    \nu_{\rm inc}\{D_l(s)\le bD_l(0)\}\le 2bB(0),\\[2mm]
    \nu_{\rm end}\{T_l(s)\le L_0\}\le e^{L_0} B(0),&
    \nu_{\rm inc}\{T_l(s)\le L_0\}\le (e^{L_0}-1) B(0).
  \end{array}
  \quad}                                                            \tag{3}
$$
下标 $\mathrm{end}$ 时一概取 $s=t$。

首项只用鞅的均值。第二项取 $K=bD_l(0)$，对 $x\ge0$ 用凸函数 $x^2-(x-K)_+^2\le 2Kx$。其 Itô 漂移为 $\mathbf1_{\{D_l<K\}}|u_l|^2ds$，固定水平处的二次变差为零，也可先稍增 $K$ 再下降取极限。

对后两项在 $D_l(0)>0$ 的部分写 $w_l=u_l/D_l$。由 (2) 这份可预测向量有界，(1) 给
$$
          D_l(s)^2=D_l(0)^2
              \exp\left(2\int_0^s w_l\cdot dU-2T_l(s)\right)
                                  e^{T_l(s)} .
$$
括号所成的指数因子为均值一的鞅。故在 $T_l$ 首次达到 $L_0$ 或终点停下，平方的均值至多 $e^{L_0} D_l(0)^2$。在 $T_l=L_0$ 的时段，$dT_l$ 不收质量，因而用停下以前的平方增长也得到最后一项。初值为零的部分在两份测度下均没有质量。

例如令 $r=B(t)/B(0)\to\infty$，把两份测度各自归一，则对每个 $0<\epsilon<1$，除去 $O(r^{-\epsilon})$ 的质量，同时有
$$
             D_l(s)>r^{1-\epsilon}D_l(0),\qquad
                    T_l(s)>(1-\epsilon)\log r .                   \tag{4}
$$
所以要给 $B(t)$ 上界，可以在增长测度下检验 (2) 的积分，允许丢掉固定比例的增长。在三维最近邻 $N=3,4$、[偶周期磁化率端点](../../continuity/endpoint.md)及[两张平面](../slow/noise.md#从两张平面到低阶混沌)的几何与纪录下，对单窗 $\bar A_i$，$B(0)\lesssim n^{-2\rho\sigma_y}$。而 $B(t)$ 与完整联合预测的方差只差至多 $C n^{-2\rho\sigma_x}$，由所引页 (2)。因此若联合预测的方差不能取得负幂，沿相应子列 (4) 要求的相对二次变差为 $\log n$ 量级的下界。

## 可按两份差的变化方向配合创新

对每一项 $l$、每份前缀和所抽两值，可单独选一对布朗运动 $U,U'$，要求对同一过滤各自为布朗运动，且
$$
        \left\|\frac{d[U,U']_s}{ds}\right\|_{\rm op}\le\theta,
                              \qquad 0<\theta<1 .
$$
相关矩阵可适应。即使不同项选用不同的联合律，仍有
$$
      \tfrac12\sum_l\mathbb E_l\mathbb E_{U,U'}
              D_l(t;U)D_l(t;U')
         \le B(0)^\beta B(t)^{1-\beta},\qquad
                         \beta=\frac{1-\theta}{1+\theta}.          \tag{5}
$$
为证设 $D,D'$ 是两枚终值，$r_0=1/(1+\theta)$。令 $M,N$ 分别为 $D^{1+\theta},(D')^{1+\theta}$ 在各自布朗过滤下的预测。各自都是共同过滤下的连续鞅，表示为对本侧布朗运动的积分。故
$$
              d[M,N]\le \theta\sqrt{d[M]\,d[N]} .
$$
对 $(MN)^{r_0}$ 用 Itô 公式，漂移非正，因为 $r_0-1+\theta r_0=0$。可先在 $M,N$ 上各加正常数，再令常数趋零。由此 $\mathbb E DD'\le(\mathbb E D^{1+\theta})^{2/(1+\theta)}$。插值到一次与二次矩，再按 $l$ 和前缀作 Hölder 就得到 (5)。

特别可用
$$
      \frac{d[U,U']_s}{ds}
       =\theta\,
           \frac{u_l(s;U)}{\varepsilon+|u_l(s;U)|}\,
           \frac{u_l(s;U')^{\mathsf T}}{\varepsilon+|u_l(s;U')|} ,
                      \qquad \varepsilon>0 .
$$
这有适应的实现。令第二份噪声为第一份乘转置矩阵，再用独立噪声补足协方差。直接解这个方程即可，对于固定有限表和 $\varepsilon$，累计参数方程的漂移、协方差及正则化方向均对参数有界且 Lipschitz，补足用的协方差矩阵的最小特征值至少 $1-\theta^2$。具体地，把 $\int v_i\,dU_i$ 的路径作为输入，累计参数用有界 Lipschitz 漂移加上这条输入，故对输入的过去上确界范数 Lipschitz，常数对各个补全的隐藏表一致。平均仍保留这一性质，联合方程可用逐次逼近。若 $v_i(s)$ 随时间变化，按精确时间系数使用，取测度意义的确定有界版本即可。

由两份 (1) 的乘积公式，对这样的耦合记
$$
             b_\varepsilon(x)=x^2/(\varepsilon+x),\qquad x\ge0 .
$$
于是
$$
    \frac{\theta}{2}\sum_l\mathbb E_l\mathbb E_{U,U'}
       \int_0^t b_\varepsilon(|u_l(s;U)|)
                         b_\varepsilon(|u_l(s;U')|)\,ds
                \le B(0)^\beta B(t)^{1-\beta}-B(0) .
$$
从而在两份变化方向按上式配合时，变化量的模也须很少同时变大。这里并未把两份变化量的乘积换成单份平方。若增长集中在稀有的创新记录上，这两项可以差很多。
