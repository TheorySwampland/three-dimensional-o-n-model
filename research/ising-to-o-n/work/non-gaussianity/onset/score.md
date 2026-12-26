# 共同报告的秩与一个积和式矩阵

**研究推导，待复核。** 本页把[同时删步](mode.md)中去掉报告秩限制的一个充分条件，化为单个 $\alpha$ 积和式的一阶导数矩阵。这个条件在报告秩小于分量数时成立。无秩限制时仍是问题。

## 单个矩阵

设 $W$ 为任意 $l$ 行 $k$ 列实阵，$A=WW^\top$ 逐项非负，$c_i>0$。取 $N\ge3$，$\alpha=N/2$。用[槽路径和](slot.md#两种开路权)
$$
     G=A+\operatorname{diag}(c_i/\alpha),\qquad
     H=H(G),\qquad D=\operatorname{diag}(H_{ii}) .
$$
矩阵仅要求所列 Gram 表示，$G^{-1}$ 的符号不限。记问题为
$$
          \boxed{\qquad H^{-1}+A\succeq D^{-1}. \qquad}              \tag{1}
$$
按[禁槽稿中的 Gram 等式](ban.md#只含一套边权的矩阵问题)，$H$ 正定。这里也可直接用下文的 Gram 等式。给定 $G$ 时若可把 $A$ 减至同样非对角元的另一份半正定阵，只需对减小后的 $A$ 证明。因为 $H,D$ 不变，(1) 左边关于该项单调。

## 实高斯的回归

取 $k$ 行 $N$ 列标准实高斯阵 $Y$，把其律乘以下式再归一化，
$$
              \prod_{i=1}^l(c_i+x_i),\qquad
            x_i=\tfrac12 |w_i^\top Y|^2,\qquad w_i^\top=W_{i\cdot}.
$$
在新律中记 $y=Y^1$ 为第一列，$F_i=w_i^\top y/(c_i+x_i)$。则
$$
 \begin{aligned}
    H_{ii}&=\mathbb E(c_i+x_i)^{-1},&
       H_{ij}&=\mathbb E F_i F_j\quad (i\ne j),\\
    \mathbb E F y^\top&=H W,&
    \mathbb E y y^\top&=I+W^\top H W .
 \end{aligned}                                                       \tag{2}
$$
第一行给各高斯行 $w_i^\top Y/\sqrt2$ 加相互独立的各向同性噪声，每色新增方差 $c_i/(2\alpha)$，再把平方长度和两根平移腿对噪声积分即可。两个不同槽各余一条实腿时，复平移两色相加正好给所列系数。第二行对 $y$ 用标准正态分部积分，第一次先把 $F_i$ 的分母和第 $i$ 处因子消去。由第一行及 $\mathbb E F_i^2=(1/\alpha)\mathbb E x_i/(c_i+x_i)^2$ 亦见正定性。

于是 (1) 等价于对每个实列 $t$ 有
$$
       \boxed{\quad
       \min_b \mathbb E(t^\top F-b^\top y)^2
                       \ \le\ \sum_i t_i^2 \mathbb E F_i^2 .
                \quad}                                              \tag{3}
$$
确实左减右的矩阵是
$$
        H-D-HW(I+W^\top HW)^{-1}W^\top H=(H^{-1}+A)^{-1}-D .
$$
给定 $Q=YY^\top/2$ 后 $\mathbb E[yy^\top\mid Q]=2Q/N$，故 (3) 即[共同报告 (4)](mode.md#共同报告)所需的方差界，取
$$
     P_i(x,h)=c_i+x+t_i h,\qquad
     r_i=t_i/(c_i+x_i),\quad d_i=r_i^2,\quad a_i=(c_i+x_i)^{-2}.
$$
该处矩阵方差的证明只用这些导数不等式及两阶可积性，故 $k<N$ 时 (3) 和 (1) 成立。

另有不含 $F$ 的等价形式。若 $W$ 方阵可逆，令 $\Sigma=\mathbb E yy^\top$，则
$$
           \boxed{\qquad \Sigma^{-1}\succeq I-W^\top D W .\qquad}     \tag{4}
$$
这是对 (1) 取逆再用 $W$ 合同，因为
$W^\top (H^{-1}+A)^{-1}W=I-\Sigma^{-1}$。奇异 $A$ 的 (1) 可用 $A+\epsilon I$ 再取极限，故若要解决一般问题，只需证明方阵可逆版 (4)。特别当 $W$ 的行向量正交时 $H=D$，(1) 对任意 $k$ 成立。

## 还原全部块

假设固定 $k,N$ 的 (1) 在任意槽数下成立。则[同时删步 (1)](mode.md#有限图)对这对 $k,N$ 成立。只须按该文 (4) 验证矩阵加权方差。与[秩一切口的有号方向](../continuation/ising/rank.md#带符号的内部方向)一样，先令 $u_j$ 在块内严格正，取 $\lambda$ 使 $|f_j|\le\lambda u_j$。将块配分
$$
           P_j(x,h)=\mathbb E_j^0\exp(x z_{u_j}+\bar z_{u_j}+h z_{f_j})
$$
用同一[平面荷稳定逼近](../../continuity/cone-source.md)作多项式逼近。具体地，先以 $f_j+\lambda u_j$ 作为 $h$ 方向，所得二元实稳定多项式有非负系数，再把 $x$ 换成 $x-\lambda h$。用所引有号方向的行列式表示，每个逼近 $P$ 有下列形式，公式均在 $h=0$ 使用，
$$
     P(x,0)=P(0,0)\prod_a(1+x/c_a),\quad
     \partial_h\log P=C+\sum_a\frac{t_a}{c_a+x},\quad
    -\partial_h^2\log P\ge\sum_a\frac{t_a^2}{(c_a+x)^2}.
$$
这里 $c_a>0$，$t_a$ 可带号。把该块的 $v_j^\top$ 重复为每个 $a$ 的 $w_a^\top$，拼合所有块。第一式复原 (2) 的真实改权，第二式的常数向量收入 (3) 的 $b$。第三式使 (3) 的右端正好可由各块所需的费用支付。

为在无界 $x$ 上去掉逼近，以下记录支配。取各逼近 $P(0,0)=1$。由于原多变量逼近的非负系数和方向比较，$|\partial_h^a P(x,0)|\le\lambda^a\partial_x^a P(x,0)$ 对 $a=1,2$ 成立。对 $x\ge0$，
$$
      \partial_x^a P(x,0)/P(x,0)\le(\partial_x P(0,0))^a\le C_a .
$$
又对任意 $\epsilon>0$ 有统一 $P(x,0)\le C_\epsilon e^{\epsilon x}$。事实上 $(\log P)'$ 关于 $x$ 不增。极限函数在 $h=0$ 的对数由 $C\sqrt x$ 上控，因为是模长 $2\sqrt x$ 的实场。先取充分大的固定 $x_0$，再用 $[0,x_0]$ 上的一致收敛和割线斜率即可。故对固定有限个块取足够小的 $\epsilon$，各项连同一份 $\|Q\|$ 均可在原高斯下支配。最优列用正定的 $\mathbb E Q$ 表出，得所需的极限不等式。最后令 $u_j$ 中填入的小正值趋零，有限图的配分及实际时间积分均连续。
