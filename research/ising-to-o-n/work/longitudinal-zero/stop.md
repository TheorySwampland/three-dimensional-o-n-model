# 稀疏记录下横向核的停止估计

采用[有限窗指数矩](moment.md)的模型、态及子空间 $E$，特别 $e_X\in E$、$\dim E\le N-2$。选 $Z\perp E$。固定有限格窗 $D$ 及有限结果集 $\mathcal B$。在 $D$ 上给定一组 $E$ 投影实多项式 $P_b$，满足
$$
          P_b\ge\eta>0,\qquad\sum_{b\in\mathcal B}P_b=1 .
$$
每个 $P_b$ 必须可以写成关于 $\pi_E s$ 的正连续对数凹单点权的乘积。记 $a_b=\nu P_b$。下文常数允许依赖固定模型、读数和 $T>0$。

## 记录及停止

取 $R=2^n$，使用
$$
     C_R=[0,R)^3\cap\mathbb Z^3,\qquad
     \Lambda_R=[-R,2R)^3\cap\mathbb Z^3 .
$$
只取充分大的 $R$，保证 $C_R+D\subseteq\Lambda_R$。重复 $L=\lfloor TR\rfloor$ 次独立有放回抽样。每次均匀抽取 $x\in C_R$，同时记录位置和按 $P_{b,x}$ 选择的结果 $b$，给定自旋后各次独立。原自旋与记录的联合律称为真实律，以下 $\mathbb E$ 指真实期望。参考律 $\gamma$ 在相同位置分布下独立用 $a_b$ 选择结果。令
$$
 \begin{aligned}
   L_{s,k}&=\prod_{r=1}^k P_{b_r,x_r}(s)/a_{b_r},&
   D_k&=\int L_{s,k}\,d\nu(s),&
   d\mu_k(s)&=\frac{L_{s,k}}{D_k}\,d\nu(s).
 \end{aligned}
$$
故 $D_k$ 是前 $k$ 次记录的密度，$\mu_k$ 是后验。三式在有界停止时刻仍成立。后验恰有[两窗、三窗估计](moment.md#两个有限窗估计)所需的单点权。

在 $\Lambda_R$ 上用积分记号 $\int_i=R^{-3}\sum_{i\in\Lambda_R}$，其总质量为 $27$。在 $C_R$ 亦用同一归一，质量为一。对当前后验 $\mu=\mu_k$ 取
$$
        K_{ij}=\mu(Z_iZ_j),\qquad G_{ij}=R K_{ij},\qquad
        S_i=\int_j G_{ij}^2,\qquad J=\int_i S_i .
$$
$G$ 作算子时用上述积分，故相应的普通欧氏矩阵为 $\mathcal K=(K_{ij}/R^2)_{i,j\in\Lambda_R}$，$J=\|\mathcal K\|_{\rm HS}^2$。由[最大相关](../continuity/maximal.md)和三维分壳，原律下有固定 $C_0$ 使
$$
   \sup_i\int_j G_{ij}\le C_0,\quad \sup_i S_i\le C_0,\quad
             \int_{i,j} G_{ij}^{5/2}\le C_0 .                         \tag{1}
$$
因 $G$ 对称逐项非负，初始算子范数也不超过 $C_0$。

固定 $B>C_0$ 和 $M>1$。以 $\tau$ 为 $\|\mathcal K\|_{\rm op}>B$ 或 $D_k>M$ 的首次时刻，若均未发生则取 $L$，且总在 $L$ 截止。以下过程都在 $\tau$ 后冻结。另写欧氏范数下的信号及后验均值、协方差为
$$
       u_{x,b}=\frac{P_{b,x}-a_b}{R\sqrt{a_b}},\qquad
       m_k=\mu_k u,\qquad \Gamma_k=\operatorname{Cov}_{\mu_k}(u,u).
$$
这里 $x\in C_R$。结论是下列估计成立，其中常数不依赖 $R,M$。
$$
 \begin{aligned}
      \sup_{k\le L,i}\mathbb E S_i(k\wedge\tau)^3
       +\sup_{k\le L}\mathbb E\int_{i,j}G_{ij}(k\wedge\tau)^{5/2}
                                                              &\le C_{B,T},\\
      \sup_{k\le L}\mathbb E\big(\|m_{k\wedge\tau}\|^4+
                       \|\Gamma_{k\wedge\tau}\|_{\rm HS}^2\big)&\le C_{B,T},\\
       D_\tau\le M/\eta,\qquad
       \Pr(D_\tau>M)&\le C_{B,T}/\log M .
 \end{aligned}                                                        \tag{2}
$$
时刻在右侧变量中以括号表示。特别，给定停止时记录抽取两个条件独立的原自旋样本，记信号为 $u,u'$，则
$$
                     \mathbb E\langle u,u'\rangle^2\le C_{B,T}.         \tag{3}
$$
后面将用这些估计证明只要 $B>C_0$ 固定，停止时算子范数越过 $B$ 的概率趋零。

## 逐行的鞅估计

在尚未停止的记录历史下，令 $\mathbb E_*$ 对下一次记录取条件期望。若记录为 $x,b$，任意固定读数 $H$ 的后验均值增量为
$$
            \Delta\mu H=
               \frac{\operatorname{Cov}_\mu(H,P_{b,x})}{\mu P_{b,x}} .
$$
按真实律对 $x,b$ 平均该量为零。由[有限窗 (2)–(3)](moment.md#两个有限窗估计)，有 $0\le G_{ij}+\Delta G_{ij}\le\eta^{-1}G_{ij}$，以及
$$
       \mathbb E_*|\Delta G_{ij}|^2\le
          \frac C R G_{ij}\int_{x\in C_R} A_{ix} A_{jx},\qquad
                   A_{ix}=\sum_{r\in D}G_{i,x+r}.                       \tag{4}
$$
这里用 $R^2 K_{ij}K_{i,x+D}K_{j,x+D}
   =R^{-1}G_{ij}A_{ix}A_{jx}$。

记 $G_i$ 为第 $i$ 行在上述归一积分下的向量。引入从 $C_R$ 到 $\Lambda_R$ 的算子 $U$，将输入函数零延拓后分别平移 $r\in D$ 再求和。其范数至多 $|D|$，且 $A=GU$。于是
$$
 \begin{aligned}
       \mathbb E_*\|\Delta G_i\|_2^2
        &\le (C/R)\int_j G_{ij}\int_{x\in C_R} A_{ix} A_{jx}\\
        &= (C/R)\langle G_i,G U U^* G_i\rangle
               \le (C B/R) S_i .
 \end{aligned}                                                        \tag{5}
$$
这里用的是加入新记录**之前**的算子界。因此最后一步即使越过阈值，也有这一估计。由逐项比例界，$\|\Delta G_i\|_2\le C\sqrt{S_i}$。展开 $\|G_i+\Delta G_i\|_2^6$，一次增量项条件均值为零，余项之和的绝对值至多 $C S_i^2\|\Delta G_i\|_2^2$。故
$$
                   \mathbb E_* (S_i+\Delta S_i)^3
                          \le (1+C B/R) S_i^3 .
$$
停止后增量为零。迭代 $L$ 次给 (2) 的逐行界。

设 $q=5/2$。对 $G_{ij}^q$ 作同样的一阶展开，因比例有界，高阶余项至多 $C G_{ij}^{q-2}|\Delta G_{ij}|^2$，在 $G_{ij}=0$ 时两者都为零。由 (4)，
$$
 \mathbb E_*(G_{ij}+\Delta G_{ij})^q
       \le G_{ij}^q+(C/R)G_{ij}^{q-1}\sqrt{S_iS_j}
       \le (1+C/R)G_{ij}^q+(C/R)(S_iS_j)^{q/2}.
$$
倒数第二项用 $U$ 的范数，最后用 Young。由逐行三阶界，末项求期望后为 $O(R^{-1})$。积分、迭代和 (1) 给出 (2) 的核积分界。

## 信号及记录的密度

由[两窗估计](moment.md#两个有限窗估计)，
$$
 \begin{aligned}
     |(\Gamma_k)_{xb,yc}|
          &\le \frac C{R^3}\sum_{r,s\in D}G_{x+r,y+s},\\
     \|\Gamma_k\|_{\rm HS}^2&\le C J .
 \end{aligned}
$$
若下一记录为 $x,b$，同一估计给出
$$
       \|\Delta m\|^2\le \frac C R\sum_{r\in D} S_{x+r}.
$$
因为向量均值增量的第 $y,c$ 分量至多是
$C R^{-2}\sum_{r,s\in D} G_{x+r,y+s}$。所以
$$
         \mathbb E_*\|\Delta m\|^2\le C J/R,\qquad
         \mathbb E_*\|\Delta m\|^4\le (C/R^2)\int_i S_i^2 .
$$
展开 $\|m+\Delta m\|^4$，除去均值为零的一阶项，其余项至多
$C(\|m\|^2\|\Delta m\|^2+\|\Delta m\|^4)$。再用
$2\|m\|^2J\le\|m\|^4+J^2$ 及逐行界，得到
$$
          \mathbb E\|m_{(k+1)\wedge\tau}\|^4
               \le (1+C/R)\mathbb E\|m_{k\wedge\tau}\|^4+C_{B,T}/R .
$$
初始 $m_0=0$，即得 (2) 第二行。条件独立样本的重叠二阶矩为
$\|\Gamma_\tau+m_\tau m_\tau^{\mathsf T}\|_{\rm HS}^2$ 的期望，故有 (3)。

记录的密度每步乘 $\mu P_{b,x}/a_b\le1/\eta$，所以 $D_\tau\le M/\eta$。在停止前一次记录的条件相对熵由卡方散度控制，为至多
$$
        R^{-3}\sum_{x\in C_R,b}\frac{(\mu P_{b,x}-a_b)^2}{a_b}
                         =R^{-1}\|m_k\|^2 .
$$
逐步求和得 $\mathbb E\log D_\tau\le C_{B,T}$。这里取真实期望，亦即 $\int D_\tau\log D_\tau\,d\gamma$。负部的积分至多 $1/e$，故得 (2) 最后一式。
