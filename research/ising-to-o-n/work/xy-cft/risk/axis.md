# 只读外部一整色时的内磁矩

取任意有限自由零场铁磁 XY 图，任意内域 $V$，外部 $E$ 为其补。写
$$
 X_i=\cos\theta_i,\qquad Y_i=\sin\theta_i,\qquad z_i=X_i+\mathrm iY_i.
$$
只报告外部所有第一色的真值 $X_E=x$，横色绝对值随之确定而横色符号未读。以 $E_x$ 表实际条件均值。以 $+$ 表把全部外点强制成 $(1,0)$，记
$$
 m_i=E_+X_i,\quad G_{ij}=E_+s_i\cdot s_j,\quad
 M_{ij}=E_+z_i z_j,\quad K_{ij}=E_+Y_iY_j .
$$
外部自旋可以遍及整圆。在此实验中，以下不等式对**每份**第一色记录成立，不按其概率付代价。也可改读外部任意部分第一色、绝对值或由外部第一色产生的任意随机报告，对完整 $x$ 混合即可。

## 横向下界

对任意可重复的内部点表，
$$
 \boxed{\qquad
 E_x\prod_{\nu=1}^nY_{i_\nu}\ \ge\
 E_+\prod_{\nu=1}^nY_{i_\nu}\ \ge\ 0 .
 \qquad}                                                         \tag{1}
$$
条件化后外部的 $Y$ 符号仍按所有边的非负 Ising 耦合与内部相互作用。故与[闭半圆外角](half.md)不同，无需知道任意实现的外部角是否落在某一闭半圆。

具体地，给定内域振幅 $d_i=Y_i^2$，置 $a_i=\sqrt{1-d_i}$ 和 $b_i=\sqrt{d_i}$，外点置 $b_j=\sqrt{1-x_j^2}$。两套符号独立。记 $Z_X(a;v)$ 为内域上耦合 $J_{ij}a_i a_j$、场 $a_iv_i$ 的 Ising 配分，$Z_Y^D(b)$ 为图 $D$ 上耦合 $J_{ij}b_i b_j$ 的零场 Ising 配分，取独立公平符号作底。令 $v_i=\sum_{j\in E}J_{ij}x_j$ 和 $h_i=\sum_{j\in E}J_{ij}$。实际 $d$ 律相对于全对齐 $d$ 律的密度正比于
$$
             \frac{Z_X(a;v)}{Z_X(a;h)}
                \frac{Z_Y^{V\cup E}(b)}{Z_Y^V(b)} .               \tag{2}
$$
第一因子随各 $d_i$ 递增，由 $|v_i|\le h_i$ 和[符号矩的绝对值比较](half.md#一个投影的全部磁矩)。第二因子亦递增，对 $b_i$ 求对数导数，内边贡献非负由 Griffiths 增边，跨边贡献非负由符号矩非负。全对齐 $d$ 律满足 FKG 格条件，见同一推导。故实际 $d$ 律随机大于全对齐 $d$ 律。固定 $d$ 时横向磁词先删去全部跨边只会减小，而剩下的条件均值又逐个 $d_i$ 递增，得到 (1)。端点 $x_j=\pm1$ 也可用同一签名表示，零振幅处的符号积分为一。

## 磁词亏损

对任意内部点表和 $\epsilon\in\{\pm1\}^n$，记
$$
    C_\epsilon=E_+\prod_\nu z_{i_\nu}^{\epsilon_\nu},\qquad
    L_\epsilon=E_x\prod_\nu z_{i_\nu}^{\epsilon_\nu}.
$$
同时翻转全部横色符号给 $L_\epsilon=L_{-\epsilon}\in\mathbb R$。先补全外角再用[任意角度与全对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，得 $|L_\epsilon|\le C_\epsilon$。令 $D_\epsilon=C_\epsilon-L_\epsilon$。对偶数 $n$，(1) 展开恰给
$$
    \sum_{\sum\epsilon_\nu\equiv0\ (4)}D_\epsilon
        \ \le\ \sum_{\sum\epsilon_\nu\equiv2\ (4)}D_\epsilon
        \ \le\ 2\sum_{\sum\epsilon_\nu\equiv2\ (4)}C_\epsilon .
                                                                    \tag{3}
$$
特别每个中性磁词的绝对误差不超过最右端一半。对两点，记 $g_{ij}=E_xs_i\cdot s_j$，$l_{ij}=E_xz_i z_j$，有
$$
 \boxed{\begin{aligned}
      0\le G_{ij}-g_{ij}&\le M_{ij}-l_{ij}
                      \le 2M_{ij}\le2m_i m_j,\\
      K_{ij}&\le E_xY_iY_j\le K_{ij}+M_{ij},\\
      K_{ij}-M_{ij}&\le E_xX_iX_j\le K_{ij}+M_{ij}.
 \end{aligned}}                                                    \tag{4}
$$
这是由 $G_{ij}=2K_{ij}+M_{ij}$、(1)、$|l_{ij}|\le M_{ij}$ 和[同号二荷上界](half.md#只减一枚同号荷)直接得到。对正权实磁窗可逐项相加。比如外部第一色取任何数据后，横向正磁窗的二阶矩与未取数据时之差至多为同窗按 $M$ 计算的二次型。任意两个第一色记录对 $g_{ij}$ 的影响也至多为 $2M_{ij}$。

## 完整局部统计量

固定有限测试集 $D\subset V$，外邻 $B$ 全在 $V$。置
$$
    H=\sum_{i\in D,j\in B}J_{ij},\qquad
       u_1=\max_{j\in B} m_j,\qquad
       u_2=\max_{j,k\in B} M_{jk},
$$
空集取零。对任意 $|F(s_D)|\le1$ 及两份记录 $x,x'$，
$$
  \boxed{\quad
       |E_xF-E_{x'}F|\le C_H
       \begin{cases}
          u_2,&F(-s_D)=F(s_D),\\
          u_1,&\text{一般情形}.
       \end{cases}
       \quad}                                                       \tag{5}
$$
这里 $C_H$ 只依赖跨边总强度，不要求 $F$ 连续。删掉 $D$ 得图 $'$，令 $\mu_D$ 为 $D$ 上的自由律。定义
$$
   T_F(s_B)=\int F(s_D)
     \exp\Big(\sum_{i\in D,j\in B} J_{ij}s_i\cdot s_j\Big)d\mu_D .
$$
于是 $E_xF=E'_xT_F/E'_xT_1$，分母至少 $e^{-H}$。按复荷展开 $T_F$，第 $n$ 阶的系数绝对和不超过 $H^n/n!$，且 $F$ 偶时只有偶数阶。由 (3) 和[抽一至两条同号场路](even.md#留下两条同号场路)，任何偶阶 $n\ge2$ 的单项式在两份记录下的差至多 $C 2^n n^2 u_2$。奇阶直接由 $|L_\epsilon|\le C_\epsilon$ 得到 $C 2^n n u_1$。此处删点图上的对齐矩 $m_j',M_{jk}'$ 均不超过原图值，因合并幽灵点后用 Ginibre 增边。逐项求和再作比即可。与 $+$ 的比较同样成立。

若固定 $D$，把全图和内域分别沿格盒增大，则 (5) 可先在固定内域下取任意零场自由极限。直接将两份记录之一换成未读的原律，乘任意非负连续柱函数 $f(X_E)$ 后积分，得到
$$
   |\operatorname{Cov}(F,f)|\le C_H u_r\, E f .
$$
先对连续 $F$ 取极限，再由测度正规性扩到全部有界测试。故对任意外部第一色事件条件化，(5) 保持，且适用于几乎处处的外部第一色真实记录。若对齐一臂趋零，则这个方向的固定内窗一致混合。这里从有限自由图传到极限，未对一般非平稳 Gibbs 态预设剩余横色符号的有限图逼近。

## 双坐标高斯表

按[有噪磁表](even.md)的 $\lambda_i,d_1,d_2,p_+^{[A]},\gamma$，令 $p_x$ 是给定第一色记录后的完整双坐标报告密度。$\mathcal E$ 只把整张报告表作一次公共反号平均。对任意 $1\le p<\infty$，存在 $A,C$ 只依赖 $p$，使
$$
     \|\mathcal E(p_x-p_+)\|_{L^p(\gamma)}
          \le C d_2\|p_+^{[A]}\|_2,\qquad
     \|p_x-p_+\|_{L^p(\gamma)}
          \le C d_1\|p_+^{[A]}\|_2 .                               \tag{6}
$$
因 $L_\epsilon$ 为实，(3) 给偶阶 $\sum_\epsilon |C_\epsilon-L_\epsilon|\le4\sum_{|\sum\epsilon|\ge2}C_\epsilon$。故[张量估计 (4)](even.md#整个张量)的首行直接作用于整个偶数阶，其余次数及超收缩求和不变。小精度下可用该文 (6) 付右侧乘子。任意外部第一色报告均满足同一界。
