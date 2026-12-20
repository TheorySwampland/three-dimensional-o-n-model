# 开迹可以按路上所需逐边揭示一根空轴

[计数观测](countfuture.md)允许增加各点自环。这里把任意普通边的一部分空轴耦合也作为可选的观测量。时刻和地点都可按已经走过的路决定，只在从一点出发前要求该点的入射边已经揭示完。每一种揭示次序给出**相同的整条位置序列律**，不仅是相同的两端标签律。

## 余图

在[一根空轴的图](halfcount.md)中先取没有自环的有限图，仍以 $D=L,R,H$ 表示标签权。普通边强为 $J$，取逐边参数 $0\le c_{ij}\le J_{ij}$，指 $X$ 坐标已经展开的部分。令
$$
 \begin{aligned}
  U_c(s)&=\tfrac12\sum_{i,j}(J_{ij}s_i\cdot s_j-c_{ij}X_iX_j)
                              +\sum_i(H_i T_i+g_i\cdot V_i),\\
  A_c(n)&=[x^n]\exp(\tfrac12 x^{\mathsf T}c x),\qquad
  C_c^D(n)=[x^n](D\cdot x)\exp(\tfrac12 x^{\mathsf T}c x),\\
  W_c(n)&=Z^{-1}\int X^n e^{U_c}\,d\sigma,\qquad
  B_{i,c}^D(n)=Z^{-1}\int X^n Y_i(D\cdot Y)e^{U_c}\,d\sigma .
 \end{aligned}
$$
$n$ 为一般非负整数表，$Z$ 为原图配分，负次数项均记零。$D=H$ 时省略上标。虽然 $X^n$ 可能变号，给定除 $X,Y$ 符号外的全部坐标后，两组符号独立，分别是耦合 $(J_{ij}-c_{ij})|X_i X_j|$ 和 $J_{ij}|Y_iY_j|$ 的零场 Ising。因此所有这些标量非负。给定 $c=J$ 时 $W_c(n), B_{i,c}^D(n)$ 只支在偶次表上，且
$$
           W_J(2p)=W_p/Z,\qquad B_{i,J}^D(2p)=W_p u_i^D(p)/Z
$$
用前文的 $W_p,u_i^D(p)$。在 $c=0$，有 $B_{i,0}^D(0)=(KD)_i$。

对于一组边增量 $\delta$ 使 $c+\delta\le J$，令 $m$ 为边重数表，
$d(m)_i=\sum_{e\ni i}m_e$，写 $w_\delta(m)=\prod_e\delta_e^{m_e}/m_e!$。直接按指数展开，
$$
 \begin{aligned}
 C_{c+\delta}^D(n)&=\sum_m w_\delta(m)\, C_c^D(n-d(m)),\\
 B_{i,c}^D(n)&=\sum_m w_\delta(m)\, B_{i,c+\delta}^D(n+d(m)).
 \end{aligned}                                                       \tag{1}
$$
$A,W$ 也分别有相同形式。

## 只在出发点完成揭示

状态为 $(i,n,c)$。初始取 $c=0,n=0$，点 $i$ 的质量为 $H_i B_{i,0}(0)$。在当前点允许如下动作。

1. 取任意合法 $\delta\ge0$，按概率
   $$
    w_\delta(m)\frac{B_{i,c+\delta}(n+d(m))}{B_{i,c}(n)}
   $$
   取样边重数。把 $n$ 改成 $n+d(m)$，把 $c$ 改成 $c+\delta$，位置不动。
2. 若所有入射 $i$ 的边都有 $c_{ij}=J_{ij}$，按下列概率停止或移动，
   $$
   \begin{array}{c|c}
     \text{动作}&\text{概率}\\ \hline
     \text{在 $i$ 停止}&
        H_i W_c(n+2e_i)/[(n_i+1)B_{i,c}(n)]\\[1mm]
     \text{到 $(j,n+2e_i,c)$}&
        J_{ij}B_{j,c}(n+2e_i)/[(n_i+1)B_{i,c}(n)] .
   \end{array}                                                       \tag{2}
   $$

两类动作都只在正质量状态使用。第一类由 (1) 归一。为验证 (2)，在第 $i$ 点转动 $X_i,Y_i$，取 $X_i'=-Y_i,\ Y_i'=X_i$。对 $X^{n+e_i}(D\cdot Y)e^{U_c}$ 分部给出
$$
 \begin{aligned}
 (n_i+1)B_{i,c}^D(n)
 +\sum_j(J_{ij}-c_{ij})B_{i,c}^D(n+e_i+e_j)
   =D_i W_c(n+2e_i)+\sum_j J_{ij}B_{j,c}^D(n+2e_i).
 \end{aligned}                                                       \tag{3}
$$
入射边已经全部揭示时第二项为零，取 $D=H$ 得 (2)。在 (1)、(3) 中另取 $D=L$，就知道
$$
                     b(i,n,c)=B_{i,c}^L(n)/B_{i,c}(n)
$$
是对上述两类动作的鞅，停止时补上真实标签。

## 揭示次序不改路律

动作的选择及第一类增量只许依赖已知资料和独立随机化。要求每次停在某个位置准备下一次普通动作时，几乎必然在有限次揭示后实施 (2)。则过程几乎必然停止，并且整条位置序列的律与初始立即全部揭示相同。

**证明。** 固定当前状态。先比较“完成全部揭示，再作 (2)”和“分两次完成揭示，再作 (2)”。由 (1) 两次概率相乘时中间的 $B$ 消掉，给定第二次后的合并重数，两批重数逐边作二项分配。故只看最后 $n$ 时两次操作等于合并成一次。对根据过去所定的第一批增量，这一结论仍逐历史成立。

若已可作 (2)，则任何余下揭示的增量皆不含入射 $i$ 的边。可将该揭示与当前的 (2) 交换。以移动到 $j$ 为例，两种顺序给出相同的联合概率
$$
         \frac{w_\delta(m)J_{ij}
            B_{j,c+\delta}(n+2e_i+d(m))}
                    {(n_i+1)B_{i,c}(n)}
$$
因为 $d(m)_i=0$。若停止，对应项的和只须对 $W$ 用 (1)。

为处理自适应规则，对任一规定的有限位置前缀（允许末次为停止），以当前状态出发立即全部揭示时，该前缀发生的概率作为函数。对前缀长度作归纳。等候 (2) 的每一次揭示都保持此有界函数的条件均值，故可停于实施 (2) 以前。由上面的交换公式，在该处先作 (2)，再对下一个状态立即全部揭示，保持前缀的概率；余下的较短前缀由归纳处理。这证明位置前缀律相同。初始立即全部揭示后若只保留 $n$，得到
$H_i A_J(n) B_{i,J}(n)$，所以随后的过程正是[逐次增加的开迹](halfcount.md#一步增加一次)。该过程几乎必然停止，结论随之成立。

记 $\xi,\eta$ 分别为起止位置在左侧的指示，$\Delta b$ 为任意一步的预测增量，包含最后揭示终点标签。于是
$$
 \boxed{\quad
       \int(b_{\rm init}-\xi)^2+\int\sum_{\text{揭示及普通动作}}(\Delta b)^2
             =\int(\eta-\xi)^2=2\gamma .
       \quad}                                                       \tag{4}
$$
取每次只揭示当前位置尚未展开的入射边也可。这样首次到达新点时，所有从未接触过的远处边仍处在真实积分中。亦可在任意首次到达时将指定区域的一批边全部加入 (4) 的观测。

## 一条边的两侧预测

还可固定要标记的有向边 $i\to j$，在不要求先揭示其入射边的条件下看一份单独的加权律。令
$$
 P_c(k)=J_{ij} C_c(k) B_{j,c}(k+e_i),\qquad
 a_c(k)=\frac{C_c^L(k)}{C_c(k)},\qquad
 b_c(k)=\frac{B_{j,c}^L(k+e_i)}{B_{j,c}(k+e_i)} .
$$
其余为零质量的项略去。固定 $c$ 时求和还原
$$
  \sum_k J_{ij} C_c^D(k) B_{j,c}^E(k+e_i)
          =J_{ij}\mathbb E[X_i(D\cdot X)Y_j(E\cdot Y)] .               \tag{5}
$$
特别 $P_c$ 的总质量、两预测各自的一次和及其乘积和都不依赖 $c$。按 (1) 给 $k+e_i$ 作揭示，就得到这一份律从 $c$ 到 $c+\delta$ 的耦合。$a$ 是反向鞅，$b$ 是正向鞅。

取正边 $e=uv$，置 $\epsilon_e=e_u+e_v$。在各正边均满足 $0<c_e<J_e$ 时，
$$
 \begin{aligned}
  -\partial_{c_e}\sum_k P_c(k)a_c(k)^2
    &=\sum_k J_{ij} C_c(k) B_{j,c}(k+e_i+\epsilon_e)
                    [a_c(k+\epsilon_e)-a_c(k)]^2,\\
   \partial_{c_e}\sum_k P_c(k)b_c(k)^2
    &=\sum_k J_{ij} C_c(k) B_{j,c}(k+e_i+\epsilon_e)
                    [b_c(k+\epsilon_e)-b_c(k)]^2 .
 \end{aligned}                                                       \tag{6}
$$
求导时 $\partial_{c_e} C_c^D(k)=C_c^D(k-\epsilon_e)$，
$\partial_{c_e} B_{j,c}^D(n)=-B_{j,c}^D(n+\epsilon_e)$。与[自环导数](countfuture.md#固定一条有向边)相同，分子不超过分母，系数及其一次移位的绝对和有局部一致上界。因为 $c_e$ 和 $J_e-c_e$ 都严格为正，两处移位需要的正分母由直接增加一次边副本保证。因此逐项计算成立。

## 固定揭示量下的过去预测能量

以下的 $k$ 仍是上节的单一表，位置另记为 $i$。把 $C_c(k)$ 简写成 $C(k)$。定义
$$
 \begin{aligned}
 I_i(k)&=\mathbf1_{\{k_i>0\}}H_i A_c(k-e_i)B_{i,c}(k-e_i),\\
 O_i(k)&=H_i C(k) W_c(k+e_i),\\
 E_{ij}(k)&=c_{ij} C(k) B_{j,c}(k+e_i),\\
 F_{ij}(k)&=(J_{ij}-c_{ij}) C(k) B_{j,c}(k+e_i).
 \end{aligned}
$$
从 $(i,k)$ 出发，$E_{ij}(k)$ 去 $(j,k+e_i+e_j)$，$F_{ij}(k)$ 去 $(j,k)$。在固定 $c$ 的计算中两者都作为有向质量使用，**没有**把上面按路揭示过程的标号轨迹逐步识别为这张图上的 Markov 链。

在此图上入量加 $I$ 与出量加 $O$ 逐点相等，而且 $a_c(k)$ 等于按各入量加权的上一步 $a$ 和本点开始标签的平均。事实上，位于 $k_i>0$ 的开始项加上来自 $E$ 的入量为
$$
     k_i C(k) B_{i,c}(k-e_i).
$$
这由对 $(H\cdot x)\exp(x^{\mathsf T}c x/2)$ 求偏导直接得到。若 $k_i=0$，上述入量及此项均为零。再加上来自 $F$ 的入量，由 (3) 取 $n=k-e_i$ 即得守恒。对 $k_i=0$ 的情形，只须在 (3) 的分部中用 $X^k(D\cdot Y)$，没有次数导数项，给出同一结论。将这里 $C$ 的上标改成 $L$，把 $I$ 中 $H_i$ 改成 $L_i$，第二条即得。

由此有
$$
 \boxed{\begin{aligned}
      &\sum_{k,i,j} E_{ij}(k)
                   [a_c(k+e_i+e_j)-a_c(k)]^2\\
      &\quad+\sum_{k,i} (I_i(k)+O_i(k))
                              (a_c(k)-\lambda_i)^2=2\gamma .
 \end{aligned}}                                                       \tag{7}
$$
确实对每个点的入量作上述预测均值的平方展开，$F$ 移动不改变 $a$。由质量守恒，首行及 $I$ 项之和是
$\sum I_i(k)\lambda_i^2-\sum O_i(k)a_c(k)^2$。再加 $O$ 项，结果只含端点一次和。对这些和，
$$
 \sum_k I_i(k)=H_i(KH)_i,\quad
 \sum_k O_i(k)=H_i(KH)_i,\quad
 \sum_k O_i(k)a_c(k)=H_i(KL)_i .
$$
第一式直接合并指数；后两式合并指数后用空轴 $X$ 二点。故结果为 $2\gamma$。各非负质量可和由 (5) 及这三个式子可见。

当 $c=0$，$a_c$ 在有权的状态上只读最初那一条场腿，第一行为空。当 $c=J$，(7) 还原[二部电网的过去预测能量](halfcount.md#每个次数表上的电网)。在任意中间值，(7) 只对已经展开的那一份边强计费，而 (6) 对每一条边上的观测增量给出了独立的公式。这些平方差还没有控制两端传输所需的有向质量差。
