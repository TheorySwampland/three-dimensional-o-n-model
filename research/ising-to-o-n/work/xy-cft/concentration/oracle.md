# 自适应少量查询的精确首项

**研究推导，待复核。** 取[任意白噪声剂量](score.md)的三维自由 XY 非高斯伸缩协变子列，$1<q<3/2$，单位方块中取 $n=N^3$ 个格。每格 $i$ 用支在本格的实 $L^2$ 单位窗 $u_i$ 读两色
$$
               Y_i=\xi_i+\tau\Phi(f u_i),
$$
$\xi_i$ 为独立标准二维高斯，$|f|\le1$ 是固定掩膜。特殊共形运动只作用于磁场，$\tau>0$ 任意固定。沿用[稀疏读取](../separated/thin.md)的记法，$\mu=p\gamma$ 为全表律，$\gamma$ 为标准高斯，$S$ 为全表得分，$L_i=S-S_{-i}$ 为删掉根格 $i$ 的得分差。每个规则先读根格，再按已见数据及私有随机化自适应地读取其它格，总数至多 $1\le m\le n$，$\delta=m/n$。实际已读格为 $I_i$，最终资料为 $\mathcal A_i$。以下所有 $O_P$ 表示 $L^P(\mu)$ 误差，常数可取 $M_P=\exp(C_P(1+\tau)^A)$。

## 结论

记 $D_a$ 为一枚实坐标的导数，$U_a=pD_a S$。定义两个确定数组
$$
 \begin{aligned}
     C_{ab}&=E_\gamma[D_b U_a],\\
     B_{ab}&=C_{ab}+E_\gamma[(D_b S)(D_a p)] .
 \end{aligned}                                                     \tag{1}
$$
$a,b$ 含格号与颜色。由内部 $O(2)$ 对称性，每个两色块都是单位阵乘一标量。取 $i\ne j$，令 $c_{ij}$ 为 $C_{ij}$ 的标量，$b_i$ 为 $B_{ii}$ 的标量。均至多 $M_2/n$。则存在与 $P$ 无关的 $\rho>0$ 使
$$
 \boxed{\quad E_\mu[L_i\mid\mathcal A_i]
      =\frac{b_i}2\big(|Y_i|^2-2\big)
        +\sum_{j\in I_i\setminus i}c_{ij}\,Y_i\cdot Y_j
        +O_P\left(\frac{\sqrt m}n\delta^\rho\right).
 \quad}                                                            \tag{2}
$$
特别地，对所有这些规则取上确界的解释方差和为
$$
 \boxed{\quad
   A_N=\sum_i b_i^2+
       2\sum_i\max_{\substack{J\subset\{1,\ldots,n\}\setminus i\\ |J|\le m-1}}
                         \sum_{j\in J}c_{ij}^2
             +O\big(M_2\delta^{1+\rho}\big)
                 \ \le\ C M_2\delta .
 \quad}                                                            \tag{3}
$$
首项可由确定的选格规则达到。公式包括只读根格以及固定 $m$，也允许读远处。未要求固定方向的 Ward 恒等式成立。

## 根格的一次积分

下文范数先按 $\gamma$。用 $Q_i$ 积掉第 $i$ 格，其余保留。$S_{-i}=Q_i(pS)/Q_i p$，$Q_i(pL_i)=0$。由[单格估计 (5)](score.md#任意投影与固定格)、高斯 Poincaré、负矩及 Hölder，
$$
     \|L_i\|_P\le M_P n^{-1/2},\qquad
     \|D_b L_i\|_P\le M_P n^{-1}\quad (b\notin i).                  \tag{4}
$$
第一式把 $S$ 与 $Q_i S$ 比较即可。第二式中
$$
       D_b L_i=D_b S-
             \frac{Q_i(p D_b S)}{Q_i p}
                    -\frac{Q_i(L_i D_b p)}{Q_i p}.
$$
前两项之差在第 $i$ 格用 $D_aD_b S$ 的界，最后一项用第一式。对 $b\in i$ 有 $D_b L_i=D_b S$。

令 $P_r^i$ 为相关系数 $r$ 的根格 Ornstein–Uhlenbeck 平滑。对 $a\in i$ 置
$$
          V_a=D_a(pL_i)=U_a+L_iD_a p,\qquad
          T_a=\int_0^1 P_r^i V_a\,dr.
$$
有精确恒等式
$$
                     pL_i=\sum_{a\in i}(Y_a T_a-D_a T_a).          \tag{5}
$$
按根格 Hermite 阶验证即可。常数项为零，第 $k\ge1$ 阶在梯度后积分出 $1/k$，再作用高斯散度恢复。$T_a$ 整体反号为奇。

写 $H_{ab}=D_b U_a$，$R_{ab}=(D_b S)(D_a p)$。由 (4) 及[二阶真实密度估计](score.md#任意投影与固定格)，
$$
  D_b V_a=H_{ab}+\mathbf1_{\{b\in i\}}R_{ab}
                  +O_{L^P(\gamma)}(M_P n^{-1-\lambda}),
                    \qquad \lambda=1/2-q/3>0 .                   \tag{6}
$$
这里 $L_iD_bD_a p$ 的范数至多 $M_P n^{-3/2+q/3}$。特别要保留 $R_{ab}$ 在根格内的贡献。对 $D_b T_a$ 应将 (6) 平滑再积分，且 $b\in i$ 时额外乘 $r$。故确定首项为
$$
           t_{ab}= C_{ab}\quad(b\notin i),\qquad
           t_{ab}= B_{ab}/2\quad(b\in i).                           \tag{7}
$$

## 沿实际查询积分

用[下一格的条件二阶导数](select.md)的布朗揭露过滤 $\mathcal F_t$。设 $I$ 含 $I_i$ 的所有实坐标。对任意固定 $P\ge2$，
$$
  \left\|\left(\sum_{b\in I}\sup_t
       |E_\gamma[D_b T_a\mid\mathcal F_t]-t_{ab}|^2\right)^{1/2}
                                                        \right\|_P
        \le M_P \frac{\sqrt m}n \delta^\rho .                       \tag{8}
$$
$H_{ab}$ 部分即[选格式 (1)](select.md#结论)，积分 $r$ 用 Minkowski。$R_{ab}$ 只有两项，分别对 $P_r^i R_{ab}$ 用[自由梯度式 (3)](select.md#自适应路径的梯度估计)，右边的 $B\le M_P/n$。这是由一次和两次数据导数的[位置核 (1)、(4)](score.md)及 $\sup_x\|G(x,\cdot)\|_s<\infty$，对 $a,b$ 的窗各付一次 $n^{-1/2}$。最后对 (6) 的余量分别用 Doob，再用全部 $2n$ 项的最大值，取更高固定阶，代价可压到 $M_P n^{-1-\lambda/2}$。因 $n^{-1}\le\delta$，故 (8) 可取 $\rho=\min((1/2-1/s)/2,\lambda/2)$。若只取根格中的一项 $b$，同一证明给 (8) 右边去掉 $\sqrt m$。

由[布朗积分表示](select.md#自适应路径的梯度估计)，$E_\gamma[T_a\mid\mathcal A_i]$ 是各步揭露时以 $E_\gamma[D_b T_a\mid\mathcal F_t]$ 为系数的随机积分之和，初始均值为零。终点的额外布朗桥不提供数据的信息。将系数换成 $t_{ab}$，用 (8) 及 Burkholder–Davis–Gundy，不超过式 (8) 右端的常数倍。换后的值为 $\sum_{b\in I}t_{ab}Y_b$。同格的 $E_\gamma[D_aT_a\mid\mathcal A_i]$ 可直接换成 $t_{aa}$。因根格已读，(5) 得
$$
       E_\gamma[pL_i\mid\mathcal A_i]
             =\sum_{a\in i,b\in I} t_{ab}
                           (Y_aY_b-\delta_{ab})
                      +O_{L^P(\gamma)}
                           \left(M_P\frac{\sqrt m}n\delta^\rho\right).
                                                                    \tag{9}
$$
首项在所有固定 $L^P(\gamma)$ 中至多 $M_P\sqrt m/n$，对非根项用每步系数由过去确定的高斯和即可。

已读资料的密度 $p_I=E_\gamma[p\mid\mathcal A_i]$ 满足
$$
                     \|p_I-1\|_P\le M_P \delta^{1/2-1/s'}
$$
对任意预先固定的 $s'>2$，常数可依赖 $s'$。具体地，对 $D_b p$ 的未投影位置核用[单根界 (1)](score.md#任意固定阶的界)，在[自适应路径式 (3)](select.md#自适应路径的梯度估计)可任选有限 $s'>2$，给 $M_P\delta^{1/2-1/s'}$，已足够。$p_I^{-1}$ 用条件 Jensen。因此 (9) 除以 $p_I$ 并换到 $\mu$，由 Hölder 得 (2)。

## 确定规则给相同首项

对 (9) 右端二次式的平方期望，换回 $\gamma$ 只损 $C M_2(m/n^2)\delta^\rho$。在 $\gamma$ 下，首个根格项与后续各项正交，后续各步是鞅差，故平方期望为
$$
               b_i^2+E_\gamma\left[
                         |Y_i|^2\sum_{j\in I_i\setminus i}c_{ij}^2
                                \right] .
$$
沿每条路径，和式至多是 $m-1$ 个最大平方的和。这个值不依赖任何已见数据，按此选一个固定子集就有等号。$E_\gamma |Y_i|^2=2$。把 (2) 的误差按 Cauchy 不等式加回，再对 $i$ 求和，证明 (3)。
