# 多个窗共用一笔局部互信息

**研究推导，待复核。** 对[带号窗的创新能量](signed.md)只保留任意给定的一部分时刻。改为在被积式内对一族窗取最大值。代价为窗数和隐藏坐标个数的任意小正幂，适用于只有两枚隐藏开关的情形。

## 结论

取[互信息近项](hidden.md#设定和结论)的 $m$ 个实隐藏坐标及同一报告时段 $[u,v]$，$E_{i,s}$ 固定前 $i$ 个隐藏值和当前报告，$x_{i,s}=E_{i,s}X_s$。用
$$
       c_{i,s}(U)=E_{i,s}(U X_s)-x_{i,s} E_{i,s}U,\qquad
       \Delta_B=\tfrac12\int_u^v\mathbb E
             [\lambda_s B_s |x_{m,s}-x_{0,s}|^2]\,ds ,
$$
其中 $0\le B_s\le1$ 只用已知报告历史，可以是当前活动位置落在某个区域的指标。只要求 $B_s$ 逐时 $\mathcal Y_s$ 可测并联合可测。投影和后验都仍用完整的报告，$\Delta_B$ 只限制创新能量的积分位置。

设 $U_1,\ldots,U_J$ 是带任意实系数的固定振幅线性组合，允许加常数。对任意 $0<\epsilon<1/2$，存在有限 $p=p(\epsilon)$ 使
$$
 \boxed{\quad
   \int_u^v\mathbb E\left[\lambda_s B_s
      \max_{1\le j\le J}|c_{m,s}(U_j)-c_{0,s}(U_j)|^2\right]ds
      \le C_\epsilon (mJ)^\epsilon
            (\Delta_B^{1-\epsilon}+\Delta_B)\max_j\|U_j\|_p^2 .
          \quad}                                                  \tag{1}
$$
以下假定 $m,J\ge1$。

## 单个隐藏坐标

归一 $\max_j\|U_j\|_p\le1$，以下记 $\int_B\mathbb E$ 为
$\int_u^v\mathbb E[\lambda_s B_s\,\cdot]ds$，并省略下标 $s$。固定整数 $k\ge2$ 及 $0<t\le1$，用[有界 Fourier 测试](hidden.md#无序对中的有界-fourier-测试)
$$
         A_j=T_t(U_j),\qquad V_{aj}=(e^{\mathrm i tU_j}-1)^a.
$$
给定 $(H_1,\ldots,H_{i-1})$ 和报告历史，独立抽两次 $H_i$，标作 $+,-$。记 $v_{bj,i}=E_i V_{bj}$。由该文 (10)–(12) 的逐对展开，
$$
 \begin{aligned}
  \max_j|c_i(A_j)^+-c_i(A_j)^-|^2
  &\le C_k t^{-2}\bigg[ |x_i^+-x_i^-|^2\\
  &\qquad+
    \sum_{j=1}^J\sum_{\substack{1\le a,b\le k\\a+b>k}}
       |c_i(V_{aj})^+v_{bj,i}^--c_i(V_{aj})^-v_{bj,i}^+|^2
                         \bigg].                                  \tag{2}
 \end{aligned}
$$
关键是 $|x_i^+-x_i^-|^2$ 与窗无关，未按 $j$ 求和。取 $\mathbb E_\pm$ 后，该项沿 $i$ 求和再作 $\int_B\mathbb E$ 至多 $4\Delta_B$，因为 $B_s$ 对隐藏序列是初始可测的。

对第二项只在给定的 $i,j$ 上估计，允许再按坐标数求和。独立性给
$$
  \mathbb E_\pm |c_i(V_{aj})^+v_{bj,i}^-|^2
       \le (E_{i-1}|c_i(V_{aj})|^2)(E_{i-1}|V_{bj}|^2).
$$
在 $\int_B\mathbb E$ 中可删去 $B$，且第一括号的 $E_{i-1}$ 可以撤掉。因为给定前 $i$ 个隐藏值后的报告创新系数就是 $\sqrt{\lambda_s}c_{i,s}(V_{aj})$，由 Burkholder–Davis–Gundy 和 Doob，
$$
 \begin{aligned}
    \left\|\int_u^v\lambda_s |c_{i,s}(V_{aj})|^2 ds\right\|_2
       &\le C\|V_{aj}\|_4^2,\\
   \left\|\sup_s E_{i-1,s}|V_{bj}|^2\right\|_2
       &\le C\|V_{bj}\|_4^2 .
 \end{aligned}
$$
取 $p\ge4k$，Cauchy 给每项至多 $C t^{2a+2b}$。以
$d_{ij}=c_i(A_j)-E_{i-1}c_i(A_j)$ 表隐藏方向的鞅差，用一次条件 Jensen，(2) 给出
$$
      \int_B\mathbb E\sum_i\max_j |d_{ij}|^2
                    \le C_k\big[t^{-2}\Delta_B+mJ\,t^{2k}\big].
                                                                    \tag{3}
$$
没有用到整个时段的互信息去估计不在 $B$ 上的任何增量。

## 隐藏方向求和

取 $r=\max(2,\log J)$，在 $\mathbb R^J$ 上使用 $\ell^r$ 范数。若 $f(x)=\|x\|_r^2$，则
$$
      f(x+y)\le f(x)+Df(x)y+(r-1)\|y\|_r^2 .
$$
在非零点直接求二阶导，舍去非正项并用 Hölder 得
$D^2 f(x)[y,y]\le 2(r-1)\|y\|_r^2$。过原点时按两段积分，因 $Df$ 在零点连续，仍得上式。对 $i$ 的向量鞅逐次应用，线性项均值消失。因 $\|\cdot\|_\infty\le\|\cdot\|_r\le e\|\cdot\|_\infty$，有
$$
     \int_B\mathbb E\max_j\left|\sum_i d_{ij}\right|^2
       \le C\log(2J)\int_B\mathbb E\sum_i\max_j|d_{ij}|^2 .
$$

余下的可预测部分为
$$
  c_m(A_j)-c_0(A_j)-\sum_i d_{ij}
       =-\sum_i E_{i-1}
              [ (E_i A_j-E_{i-1}A_j)(x_i-x_{i-1})].
$$
为在此也取最大值，使用下述加权估计。若 $D_j\ge0$，$D=\sum_j D_j$，则
$$
     \left\|\sum_j\max_i E_i D_j\right\|_2
                         \le C\log(2J)\|D\|_2 .                    \tag{4}
$$
取 $q=1+1/(2\log(2J+2))$。对非负 $W$，以 $E_iD_j$ 首次越过门槛 $a$ 的时刻作停时，在越过时 $E_i[D_j\mathbf1_{D_j>a/2}]>a/2$。先用这一条件均值控制 $W$ 加权的越界概率，再对 $qa^{q-1}\,da$ 积分，有
$$
     \mathbb E W(\max_i E_iD_j)^q
                \le \frac C{q-1}\mathbb E(\max_i E_i W) D_j^q .
$$
沿 $j$ 求和，取 $W$ 的 $2/(2-q)$ 阶范数为一，Doob 常数一致有界。以 $L^{2/q}$ 对偶和 $\sum_j D_j^q\le D^q$，再用 $J^{1-1/q}\le C$，即得 (4)。

固定 $s$，写 $a_{ij}=E_i A_j$，$b_{ij}=E_i D_j$，$b_i=E_i D$。对非负 $D$，按每个样本上使 $\sum_i E_{i-1}|\partial a_{ij}\,\partial x_i|$ 最大的一个指标分成互斥的 $D_j$。用 Cauchy 两次，有
$$
 \begin{aligned}
    &\left(\mathbb E D \max_j\sum_i E_{i-1}
                         |\partial a_{ij}\,\partial x_i|\right)^2\\
    &\qquad\le\left(\mathbb E\sum_i|\partial x_i|^2\right)
               \mathbb E\sum_{i,j} b_{i-1} b_{i-1,j}
                                             |\partial a_{ij}|^2 .
 \end{aligned}
$$
最后一个期望中对每个 $j$ 用[式 (7) 的停时界](hidden.md#隐藏序列上的协方差增量)，至多为
$$
       C_k t^{-2}\mathbb E
                  \left[(\max_i b_i)\sum_j \max_i b_{ij}\right]
                   \le C_k t^{-2}\log(2J)\|D\|_2^2 ,
$$
由 (4) 和 Doob 即知。取二阶对偶，乘回 $\lambda_s B_s$ 并积分，故漂移和的最大值平方也只付 $C_k t^{-2}\log(2J)\Delta_B$。这里可在固定报告历史下做全部隐藏方向的二阶估计。

合并 (3)，再从 $A_j$ 换回 $U_j$，两个终端协方差各自用报告创新等距，每个 $j$ 只付 $C_k t^{2k}$。故 (1) 左侧至多为
$$
             C_k\log(2J)[t^{-2}\Delta_B+mJ\,t^{2k}].
$$

当 $0<\Delta_B\le mJ$ 时，取 $t=(\Delta_B/(mJ))^{1/(2k+2)}$，所得上界为
$C_k\log(2J)(mJ)^{1/(k+1)}\Delta_B^{1-1/(k+1)}$。先取 $1/(k+1)\le\epsilon/2$，再吸收对数因子。若 $\Delta_B>mJ$，直接分别使用每个 $U_j$ 的报告创新等距。若 $\Delta_B=0$，送 $t\downarrow0$。还原尺度后即得 (1)。
