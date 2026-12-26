# 用局部响应决定删路速率

**研究推导，待复核。** 在[带场时间衰减](damping.md)中，可以在每一步按当前振幅选择启用的点，消耗一笔指定的磁化，同时保留尚未触及所选区域的真实路径。极限图满足逐点约束。这里给出有限图的精确式及在三维弱磁化窗口的应用。

## 任意终止阈值

有限铁磁 XY 图，平方振幅 $q$，非负纵场 $h$。读数、边和场都带当前振幅。写
$$
 K^q(i,j)=\langle Y_iY_j\rangle_{q,h},\quad
 m_i^q=K^q(i,h),\quad
 M^q_{ij}=\langle z_i z_j\rangle_{q,h},\qquad z_i=X_i+\mathrm iY_i .
$$
对给定集合 $A$、非负权 $f$ 和 $\lambda>0$，存在同一随机振幅 $q'\le q$，使
$$
 \boxed{\begin{aligned}
    K^{q'}(i,f)&\le\lambda m_i^{q'}\qquad (i\in A),\\
    0\le K^q(h,h)-\mathbb E K^{q'}(h,h)
           &\le\frac{2}{\lambda}\big(m_f^q-\mathbb E m_f^{q'}\big).
 \end{aligned}}                                                     \tag{1}
$$
第一式逐份成立。写 $\mu^q_{ab}$ 为非负端 $a,b$ 间的实色横向路测度，$H_A$ 为访问 $A$，两端也计入。还有
$$
 \begin{split}
   &\mu^q_{ab}\ \ge\ \mathbb E\mu^{q'}_{ab},\\
   &K^q(a,b)-\mathbb E K^{q'}(a,b)
          =\mu^q_{ab}(H_A)-\mathbb E\mu^{q'}_{ab}(H_A).
 \end{split}                                                        \tag{2}
$$
第一行可只按步列理解。特别当 $h=u+v$ 时，$K^q(u,v)-\mathbb E K^{q'}(u,v)$ 至多为 (1) 右边的一半。

具体地，在当前图 $p$ 只启用 $i\in A$ 中满足
$K^p(i,f)>\lambda m_i^p$ 的点。每点速率为平方振幅 $p_i$，按[插入两个标签的删路](damping.md#有场的随机削弱)作更新。令 $\mathcal L$ 为生成元，$I(p)$ 为启用集合。给定当前图后，速率表已定，所以对任一步列事件 $E$ 有
$$
       -\mathcal L\mu^p_{ab}(E)
             =\sum_{i\in I(p)}\int_E T_i\,d\mu^p_{ab}.
$$
特别 $E=H_A^c$ 时为零。用[同点的两腿](pairing.md#一枚访问点)及[换腿 (1)](transfer.md#有限图的换腿)，在每个启用点有
$$
 B_i^p(f,h)\ge\frac{\lambda}{2}M^p_{ii},\qquad
     B_i^p(f,h)=\tfrac12\int T_i\,d\mu^p_{fh},\quad
     B_i^p(h,h)=M^p_{ii}.
$$
若 $m_i^p=0$，用 $0\le M^p_{ii}\le(m_i^p)^2$ 即足够。于是
$-\mathcal L K^p(h,h)\le (2/\lambda)(-\mathcal L m_f^p)$。积分至任意有限时间得到第二个界。全程只作这一次生成元比较，无需在适应速率下保留确定剂量的指数公式。

各坐标只减，有极限 $q'$。各有限步列的质量和全部质量都连续，包括振幅为零时。故积分后的不等式传到极限，对未访问 $A$ 的路径还可逐步列保留等号。若极限处有一点仍满足严格启用条件，其极限平方振幅必为正，由连续性该点最终一直启用。对任何固定下界 $p_i\ge\eta>0$，该点的一步更新以统一正概率选中零步根闭迹且扣去至少 $\eta/2$。事实上只取该点两标直接配对的零步项，用[绝对时间密度](../../os/vector/suffix.md#时间密度)，在长度至少 $\eta/4$ 的区间积分，真空配分比在这张固定有限图上有统一正下界。故上述最终一直启用事件概率为零。得到 (1)、(2)。

## 一枚弱磁化窗口

取自由 $\beta_\chi$ 三维 XY，假设[非零全格距极限](../normalization.md)。用[外部正场的裂腿比较 (2)](../amplitude/split.md#结论)的 $R,s,w$，取 $A$ 为该文内区边长 $s$ 的坐标方块或立方格块，维数 $d=2$ 或 $3$，$f$ 为均匀概率。设 $\alpha=D_2-2\Delta>0$，固定 $0<\sigma<\alpha$。不要求原图在该区未削弱。令 $\lambda=\eta w$，$0<\eta\le1$。当 $w>0$ 时，用 (1) 构造的极限图逐份满足
$$
       \boxed{\qquad
              m_f^{q'}\le C w
                 \left[\eta^{\sigma/(2d+\sigma)}+s^{-\sigma/2}\right],
           \qquad
             K^q(h,h)-\mathbb E K^{q'}(h,h)\le 2/\eta .
       \qquad}                                                      \tag{3}
$$
若 $w=0$，内区的所有磁化已是零。对任意外场图取 $m_i^q\le w$，这是补全原格后增加外场所得。第二项因此直接由 (1) 得到。

为证第一项，以下只读极限图，略去 $q'$。对 $1\le l\le s$，将 $A$ 分成 $O((s/l)^d)$ 座大小可比、直径至多 $l$ 的格块。写 $f_j$ 为子块均匀概率，$p_j$ 为其体积或面积比例。由于
$$
    m_i m_k\le K(i,k)+M_{ik},\qquad
        M_{ik}\le C w^2(l/s)^\sigma \quad(|i-k|_\infty\le l),
$$
有
$$
 m_f^2\le\sum_j p_j m_{f_j}^2
      \le C(s/l)^d K(f,f)+Cw^2(l/s)^\sigma
      \le C(s/l)^d\eta w\,m_f+Cw^2(l/s)^\sigma .
$$
第一项用横向核逐点非负，最后一步将终止阈值按 $f$ 平均。上面的同号读数界对任意剩余振幅仍成立，因为可以把振幅吸入非负普通耦合和外场，再放大读数；所用 $d_s/d_l\le C(l/s)^\sigma$ 见[二荷指数 (2)](../pole/exponent.md#结论)。取 $l=\lceil s\eta^{2/(2d+\sigma)}\rceil$ 即得 (3)。

特别在一个窗口内，即使实际两端角曲率可以很大，也能在平均曲率只减少 $O(\eta^{-1})$ 的代价下，把该窗的平均磁化强制降低到 (3) 给出的水平。对多窗可依次使用，较早的磁化界由 Ginibre 保留。这里每个窗均要付费，亦未证明终止图中的所有穿窗路径都已消失。
