# 让外腿随报告线性变化，在同一割内检验四阶

**研究推导，待复核。** 给[最小割报告](cheap.md)的预定带外窗加一份沿报告产生的带内线性窗。选其导数，使后验三阶漂移中最难控制的带内三阶项精确抵消。这个选择同时给原始带外窗的预测平方一个非负余量。在同一时刻得到一份穿带流和一份割内四阶检验。与[高斯回归](ridge.md)相比，四阶中只用线性磁腿，代价是所取时间和流由试验选择，且只要求割内的总平方。

## 任意可预测速率

设 $q$ 是有界的有限维实信号，$U$ 是另一有界实变量，$\mathbb E U=0$。用 $[0,t]$ 的高斯报告
$$
                dY_s=\sqrt{\Lambda_s}\,q\,ds+dB_s ,
$$
$B$ 为独立标准布朗运动，$\Lambda$ 为可预测对角阵，$0\le\Lambda\le I$。$\mathbb E_s$ 为给定报告的条件均值。取
$$
 \begin{gathered}
     C_s=\operatorname{Cov}_s(q,q),\qquad m_s=\mathbb E_s U,\qquad
       U_s=U+b_s^\top q,\qquad g_s=\operatorname{Cov}_s(q,U_s),\\
      b_0=0,\qquad b_s'=\Lambda_s g_s,\qquad
       H_s=\kappa_s(U_s,q,q),\qquad J_s=\kappa_s(U_s,q,q,q).
 \end{gathered}
$$
给定报告，$b$ 满足有界系数线性微分方程，因为 $g_s=\operatorname{Cov}_s(q,U)+C_s b_s$。设 $W$ 是报告创新。下式省略时间下标，有
$$
   \boxed{\begin{aligned}
          dg &=H\sqrt\Lambda\,dW,\\
          dH &=J(\sqrt\Lambda\,dW)
                          -(C\Lambda H+H\Lambda C)\,ds,\\
    \mathbb E\left[m_\sigma^2+b_\sigma^\top C_\sigma b_\sigma\right]
            &=\mathbb E\int_0^\sigma g^\top\Lambda g\,ds
                                  \qquad(\sigma\le t\text{ 为停时}).
   \end{aligned}}                                                   \tag{1}
$$
这里 $J$ 在最后一枚坐标上收缩。写 $w_i(\sigma)=\int_0^\sigma\lambda_i(s)\,ds$，$\lambda_i$ 为相应对角元，则逐份报告还有
$$
             \sum_i\frac{|b_{\sigma,i}|^2}{w_i(\sigma)}
                         \le\int_0^\sigma g^\top\Lambda g\,ds ,
                  \qquad 0/0=0 .                                   \tag{2}
$$
在同点颜色同速时可用各点的向量模。

确实，固定外腿时按[后验累积量漂移](filter.md#三阶漂移中的抵消)，$dg$ 另有 $-C\Lambda g\,ds$，$dH$ 另有 $-\kappa_s(q,q,q)(\Lambda g)\,ds$，都与外腿微分相消。对原来的 $U$ 则
$$
          dm=(g-Cb)^\top\sqrt\Lambda\,dW,\qquad
          \operatorname{drift}(C)=-C\Lambda C\,ds .
$$
所以 $b^\top C b$ 的漂移率为 $2b^\top C\Lambda g-b^\top C\Lambda C b$，加上 $m$ 的二次变差率正好得到 (1)。固定维数和 $t$ 时，$b$ 及各式的系数有确定上界，停下取期望没有额外条件。(2) 由每个坐标的时间 Cauchy 即得。

## 四阶检验

取[最小割报告](cheap.md#试验和结论)的三维最近邻、固定整数 $N\ge3$、偶周期磁化率端点的周期极限态、W 及宽二荷纪录的多质量分支。用同一对预定带外窗、$U=(U^-+U^+)/2$、时段 $[0,t]$ 及带 $S$。沿用该文的标记表 $\mathcal P$、约束 $\mathcal A$、每条桥的最低剂量率 $m=L/t$ 和 $\zeta=R^{-4}$。符号 $m_s$ 仍为原窗预测。下标 $i,j,k$ 均指位置，范数取各自颜色的有序平方和。$\Lambda$ 由 $\lambda$ 按全色重复构成。

给定一个固定的充分大 $A$，令 $u(s)=At-s$，置
$$
 \begin{aligned}
    \mathcal H_\lambda(s)&=\sum_{i,j}\lambda_i\lambda_j\|H_{s,ij}\|^2,\qquad
    \mathcal J_\lambda(s)=\sum_{i,j,k}
                      \lambda_i\lambda_j\lambda_k\|J_{s,ijk}\|^2,\\
    G_\lambda(s)&=\sum_i\lambda_i(|g_{s,i}|^2+\zeta)
                                    +u(s)\mathcal H_\lambda(s),\\
    F_s&=\min_{\lambda\in\mathcal A} G_\lambda(s).
 \end{aligned}                                                      \tag{3}
$$
每个网格段用左端的极小解作下一段速率，$b$ 在各段内连续按 (1) 前的方程变化。给定当前资料时，$G_\lambda$ 中的 $g,H$ 固定，极小化只改变显式出现的 $\lambda$。极小解可测，例如在所有极小解中按坐标顺序逐个取最小，固定维数时关于目标系数的关系是实半代数的。

存在固定 $a_*,c>0$ 及 $C<\infty$，使任意固定 $0<a\le a_*$，在充分大 $R$ 和足够细网格的试验中，以至少 $c$ 的概率在某网格时刻 $s$ 有
$$
 \boxed{\begin{aligned}
       &a/t\le F_s\le3a/t,\qquad
          \lambda\in\arg\min_{\mathcal A}G_\lambda(s),\qquad
                    \mathcal J_\lambda(s)\ge c a/t^3,\\
       &\max_i|h_i(s)|\le1,\qquad
          b_s^\top C_s b_s+\sum_i|b_{s,i}|^2/w_i(s)
                            +|\mathbb E_s U|^2\le C a .
 \end{aligned}}                                                      \tag{4}
$$
$h_i$ 为后验实场。特别 $\sum_i|b_{s,i}|^2\le Cat$，且可先选 $a$ 再送格距。此时还存在一份路径概率 $\nu$，$p_i=\nu\{i\in I^\gamma\}$，满足
$$
 \boxed{\begin{gathered}
   p_i\le \frac C a\left[
          |g_{s,i}|^2+t\sum_j\lambda_j\|H_{s,ij}\|^2\right]+e_i,
                    \qquad e_i\ge0,\quad\sum_i e_i\le C/t,\\
      \sum_{i\in I^\gamma}\lambda_i=m\quad(\nu\text{ 几乎处处}),
                  \qquad \lambda_i>0\ \Longrightarrow\ p_i>0.
 \end{gathered}}                                                     \tag{5}
$$
用同一份 $\lambda$ 读 (4) 和 (5)。同样可在试验前独立选表族，使成功条件下的平均路径测度由初始普通桥的固定倍数控制。若用首次入层的标记，则在该流上均匀层的首达位置 $i$ 有
$$
      |g_{s,i}|^2+t\sum_j\lambda_j\|H_{s,ij}\|^2
                                        \ge c' a/R^2
$$
的概率至少为 $1-Cc'-C/(td)$，对任意 $c'>0$。

### 漂移与括号

在一段中保持 $\lambda$，置
$$
  x=\sqrt\Lambda g,\qquad D=\sqrt\Lambda H\sqrt\Lambda,\qquad
        K=\sqrt\Lambda C\sqrt\Lambda,\qquad
              E=(\sqrt\Lambda)^{\otimes3}J .
$$
由 (1)，
$$
 \begin{aligned}
     dx&=D\,dW,\qquad
     dD=E(dW)-(KD+DK)\,ds,\\
     dG_\lambda&=2(D x+u E:D)\cdot dW
                  +u\big(\mathcal J_\lambda
                              -4\operatorname{tr}(K D^2)\big)\,ds .
 \end{aligned}                                                       \tag{6}
$$
$E:D$ 收缩前两个指标。因 $u'=-1$，$dx$ 的二次项恰好抵消。$K$ 半正定，故漂移率至多 $u\mathcal J_\lambda$。还有
$$
          d[G_\lambda]\le
             8\left(G_\lambda^2/u+
                                u G_\lambda\mathcal J_\lambda\right)ds .
                                                                    \tag{7}
$$

### 必须出现的一份割

取首次网格左端满足 $F\ge3a/t$ 或终点的时刻 $\sigma$。先算到这里。由 (1)，
$$
 \mathbb E\left[m_\sigma^2+b_\sigma^\top C_\sigma b_\sigma\right]
       =\mathbb E\int_0^\sigma\sum_i\lambda_i|g_i|^2\,ds
                         \le3a+o(1).
$$
网格误差如[最小费用增长](cheap.md#最小费用必须增长)，只需注意在固定 $R$、时段及 $A$ 下，$b$ 和它的导数有确定上界。于是仍有
$$
                   \Pr\{F_\sigma\ge3a/t\}\ge c_1>0 .
$$
具体说，原窗的预测上界给两端的后验协方差均值正底；没到门槛时，每条保留桥都累计了至少 $L$ 的报告剂量，由实场比较不可能提供这份协方差。这里 $c_1$ 可先由原窗确定，再选 $A$，并对所有小 $a$ 有效。

用该文的非减截断 $\chi(tF/a)$，$\chi$ 在 $[0,1]$ 上为零，$[3,\infty)$ 上为一。$F_0 t/a\to0$，因为反号对称给 $H_0=0$，而原窗有[小初值](cheap.md#试验和结论)。在每段的左端 $F=G_\lambda$，右端 $F\le G_\lambda$。按 (6)–(7)，在 $\chi$ 的两个导数不全为零处，相关漂移上界为
$$
        C_\chi\left(\frac{1}{(A-1)t}
                    +\frac{A t^2}{a}\mathcal J_\lambda\right).
$$
取 $\sigma'$ 为 $\sigma$ 与首次网格时刻同时出现
$$
             a/t\le F\le3a/t,\qquad
                        \mathcal J_\lambda\ge c_2 a/t^3
$$
二者的较早时刻。仍先把光滑截断的漂移在每段左端计算，付任意小的总网格误差，再加上支撑限制，得到
$$
         \mathbb E\chi(t F_{\sigma'}/a)
            \le C_\chi[(A-1)^{-1}+A c_2]+o(1).
$$
依次取 $A$ 充分大、$c_2$ 充分小，使右边小于 $c_1/2$。所以四阶累积量 $J$ 的这份检验出现的概率至少为 $c_1/2$。由 (1)–(2) 在 $\sigma'$ 的期望估计和实场最大值估计，可再要求 (4) 第二行。

### 同一份流

在极小解处，向 $\mathcal A$ 内任一元素的单侧方向导数非负。故 $\lambda$ 同时极小化如下线性费用，尽管 (3) 未必为凸规划。
$$
               d_i=|g_{s,i}|^2+\zeta
                              +2u\sum_j\lambda_j\|H_{s,ij}\|^2 .
$$
它的目标值介于 $F_s$ 与 $2F_s$ 之间。按[取流](cheap.md#取流)的对偶及互补松弛，最优流总质量至少 $F_s/m\ge a/L$。归一化便得 (5)，同样用试验前随机化表族可得初始普通桥的测度上界。对首达标记按位置求和即得所述概率界。

这里只在同一时刻取得四阶下界。第三个带内下标仍是按割选的，并未指定三枚标记在同一条路径上。外腿的带内部分虽然只有线性且满足 (4)，会随试验而变化。还需要控制这种外腿的后验四阶。
