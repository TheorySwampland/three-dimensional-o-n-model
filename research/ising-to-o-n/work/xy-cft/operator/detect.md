# 按两枚磁腿倾斜后的多壳判别

**条件原格定理，研究推导待复核。** 取[稀少位置](selection.md)的三维最近邻临界自由 XY、W、H。用[真壁的首荷投影](wall.md)，可将该文漏标的 $1/\log N$ 代价改为快于任意对数负幂。若另有[固定剂量正场检验 U](../winding/replace.md)，则得到严格幂。

## 结果

记 $V_N=N^3\sqrt{g_N},\ X_N=N^3 g_N$。定义
$$
 D_N=
 \begin{cases}
     1 &\text{在 W、U 下},\\
     \log\log(16+N) &\text{在 W、H 下}.
 \end{cases}
$$
第一种情形的 H 由[正场压强](../surface/warm.md)给出。可由 $|s_i^1|$ 在各点半径 $2\sqrt N$ 内选两个不交的平移协变位置表 $M_i^1,M_i^2$。存在 $c>0$ 使
$$
 \boxed{\quad
   E M_i^a\le C N^{-c},\qquad
   E\left|\frac1{V_N}\sum_i f(i/N)(1-M_i^a)s_i^a\right|^2
                     \le C_f \exp(-c\log N/D_N).
       \quad}                                                       \tag{1}
$$
权和支撑只须有界，允许依 $N$ 变化。若只在入选处使用[三类报告](divide.md#三种报告)之一，给定振幅后的磁窗均方误差上界为 (1) 的右端加 $C_f N^{-c}/(v X_N)$，$v$ 为相应强度或保留率。每种颜色仍只使用本色的报告。

## 截断的二荷壳

沿用[磁腿倾斜 (3)](selection.md#按一对磁腿倾斜)的 $T_s,P_y^a,\epsilon_a$，$|y|_\infty\ge N^{3/4}$，$N^{1/4}\le s\le N^{1/2}$。取奇截断函数 $\chi(t)=\max(-K,\min(t,K))$，$K$ 为充分大的固定数。令 $X_s^a=\epsilon_a\chi(T_s)$。对所有充分大的 $N$，
$$
 \begin{aligned}
         E_y^a X_s^a&\ge 7/16,\\
       |E[X_s^a\mid Q_{Ls}^c\text{ 的真角}]|&\le 1/8
 \end{aligned}                                                       \tag{2}
$$
第二行用未倾斜真律，$L$ 为足够大的固定整数。第一行由倾斜的一阶和同壳二阶界得到，第二行由[外角比较 (9)–(10)](selection.md#两种律下的同一判别)得到。两处截断偏差至多为相应二阶矩除以 $K$。以下写 $X_s=X_s^a$。

取充分大的固定二进倍率 $B>4L$，在上述区间取相邻比为 $B$ 的二进半径，个数 $m\asymp\log N$。在原点用
$$
                M_0^a=\mathbf1_{\{\sum_s X_s^a\ge m/4\}} .
$$
两色判别互不相交。未倾斜下用 (2) 第二行及有界性，对充分小固定 $\lambda>0$ 有
$$
      E[e^{\lambda X_s}\mid Q_{Ls}^c\text{ 的真角}]
                              \le e^{3\lambda/16}.
$$
由小壳起逐层积分得 $E M_0^a\le e^{-\lambda m/16}$。这一部分没有拉开随 $N$ 增长的倍率。

## 倾斜后的指数矩

先限于一列 $s_1<\dots<s_n$，各相邻比在 W、U 下至少为一固定大数，W、H 下至少为 $(\log N)^A$，$A$ 充分大。存在 $\lambda>0$ 及 $c_1>0$ 使
$$
              E_y^a\exp\left\{-\lambda\sum_{i=1}^n
                         (X_{s_i}-1/4)\right\}\le e^{-c_1 n}.
                                                                    \tag{3}
$$
固定一色，可按对称性取第一色。用 $r_i=\lfloor s_i/8\rfloor,\ t_i=32s_i$。检测支撑在 $S_{r_i},S_{t_i}$ 间。定义
$$
  W_i=e^{-\lambda(X_{s_i}-1/4)},\qquad
  A_i f=\frac{a_{r_i}}{a_{t_i}}
                     E[W_i f(S_{r_i})\mid S_{t_i}].
$$
因 $W_i$ 对两色各自反号均不变，$A_i$ 保持第一色奇、第二色偶的实空间。由[有界插入](wall.md#背向删边)，$\|A_i\|\le C_A$，常数与 $N,y,i$ 无关，所用倍率固定。给定 $\lambda$ 后 $W_i$ 一致有界，故不需要对壳上逐点振幅的似然作估计。

用[磁腿 (4)–(5)](wall.md#用实际的两枚磁腿作投影)同一对 $0,y$ 的 $m_r,\ell_r,V_{rt},B_{rt}$，第二色时同时换色。单个插入的收缩系数为
$$
        h_i=\ell_{t_i}(A_i m_{r_i})= E_y^a W_i\le 1-\delta         \tag{4}
$$
对某个固定 $0<\delta<1/2$ 成立。等式由两次真壁分隔及 $W_i$ 只读振幅。由 (2) 第一行和有界 Taylor 余项，充分小的固定 $\lambda>0$ 可保证末项。未把倾斜后的场当作零场 Markov 系统。

从 $z_1=m_{r_1}$ 开始，在 $i<n$ 时令
$$
                z_{i+1}=V_{t_i r_{i+1}} A_i z_i .
$$
(3) 左侧正是 $\alpha_{n+1}=\ell_{t_n} A_n z_n$，因为原场逐壁条件独立、各 $a$ 因子望远镜。写 $\alpha_i=\ell_{r_i} z_i,\ w_i=z_i-\alpha_i m_{r_i}$。则
$$
  \alpha_{i+1}=h_i\alpha_i+\ell_{t_i} A_i w_i,\qquad
              w_{i+1}=B_{t_i r_{i+1}} A_i z_i .
$$
第一式也适用于最后一步。取 $L_N\ge1$ 同时上盖所有 $\|\ell_{t_i}\|$，可用 $C(\log N)^C$，有 U 时用常数。由 (5) 的[余项界](wall.md#用实际的两枚磁腿作投影)，
$$
  |\alpha_{i+1}|\le (1-\delta)|\alpha_i|+C_2 L_N\|w_i\|,\qquad
  \|w_{i+1}\|\le \eta_N (|\alpha_i|+\|w_i\|).
$$
$C_2\ge1$ 固定。$\eta_N$ 可取 $C_3(\log N)^{C_3}\max_{i<n}(t_i/r_{i+1})^{c_0}$，有 U 时删对数。选倍率如段首，保证 $D\eta_N\le\delta/4$，$D=4 C_2 L_N$。则
$$
       |\alpha_{i+1}|+D\|w_{i+1}\|
             \le(1-\delta/2)(|\alpha_i|+D\|w_i\|).
$$
末步只保留左边第一项即可。初值 $\alpha_1=1,\ w_1=0$，故得 (3)。$n=1$ 直接用 (4)。

## 恢复全部半径

将前述 $m$ 个半径按下标模 $d$ 分组。有 U 可取 $d=1$，只需预先放大 $B$。W、H 下取最小正整数 $d$ 使 $B^d\ge(\log N)^A$，有 $d\asymp D_N$。对每组原样用 (3)。各组可在同一个倾斜概率下用 Hölder，得到
$$
       P_y^a(M_0^a=0)
        \le E_y^a\exp\left\{-\frac{\lambda}{d}
                           \sum_s(X_s^a-1/4)\right\}
        \le e^{-c_1m/d}.
$$
没有要求组间独立。再按[漏标与二点求和](selection.md#删位与报告)处理 $|i-j|_\infty\ge N^{3/4}$ 的项，近距合计仍为严格负幂。报告噪声只看原律下的入选密度。得 (1) 及读数后的上界。

这里按磁二点倾斜的是给定振幅后符号二点的非负密度。结论未对指定外角的后验给出倾斜矩，也未把逐点协方差的大特征值排除。
